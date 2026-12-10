import platform
import subprocess
import webbrowser
from typing import Any

import httpx
from bs4 import BeautifulSoup

from wox_plugin import (
    ActionContext,
    Context,
    LogLevel,
    Plugin,
    PluginInitParams,
    PublicAPI,
    Query,
    Result,
    ResultAction,
    WoxImage,
    WoxImageType,
    WoxPreview,
    WoxPreviewType,
)

# Ridibooks API endpoint
RIDIBOOKS_API_URL = "https://ridibooks.com/apps/search/search"

# Number of search results to display
SEARCH_RESULT_SIZE = 7

# Adult content filter (n: include adult content, y: exclude adult content)
ADULT_EXCLUDE = "n"


class RidibooksSearchPlugin(Plugin):
    api: PublicAPI
    http_client: httpx.AsyncClient

    async def init(self, ctx: Context, init_params: PluginInitParams) -> None:
        self.api = init_params.api
        self.http_client = httpx.AsyncClient(timeout=10.0)

    async def open_url_action(self, ctx: Context, action_context: ActionContext) -> None:
        """Open the book URL in browser"""
        url = action_context.context_data.get("url", "")
        if url:
            webbrowser.open(url)

    async def copy_url_action(self, ctx: Context, action_context: ActionContext) -> None:
        """Copy the book URL to clipboard"""
        url = action_context.context_data.get("url", "")
        if not url:
            return
        system = platform.system()

        try:
            if system == "Darwin":  # macOS
                subprocess.run(["pbcopy"], input=url.encode(), check=True)
            elif system == "Linux":
                # Try xclip first, then xsel
                try:
                    subprocess.run(["xclip", "-selection", "clipboard"], input=url.encode(), check=True)
                except FileNotFoundError:
                    subprocess.run(["xsel", "--clipboard", "--input"], input=url.encode(), check=True)
            elif system == "Windows":
                subprocess.run(["clip"], input=url.encode(), check=True)

            await self.api.notify(ctx, "URL이 클립보드에 복사되었습니다")
        except Exception as e:
            await self.api.log(ctx, LogLevel.ERROR, f"Failed to copy URL: {str(e)}")

    def _html_to_text(self, html: str) -> str:
        """Convert HTML to plain text and replace newlines with spaces"""
        if not html:
            return ""
        soup = BeautifulSoup(html, "html.parser")
        text = soup.get_text(strip=True)
        # Replace all newlines with spaces
        text = text.replace("\n", " ").replace("\r", " ")
        # Replace multiple spaces with single space
        while "  " in text:
            text = text.replace("  ", " ")
        return text

    def _format_authors(self, authors_info: list) -> str:
        """Format authors from authors_info list"""
        if not authors_info:
            return ""

        author_names = []
        for author in authors_info:
            # Use alias_name if available, otherwise use name
            name = author.get("alias_name") or author.get("name", "")
            if name:
                author_names.append(name)

        return ", ".join(author_names)

    def _format_prices(self, prices_info: list) -> str:
        """Format price information"""
        if not prices_info:
            return ""

        price_parts = []
        for price_item in prices_info:
            price = price_item.get("price", 0)
            price_type = price_item.get("type", "")

            if price_type == "normal":
                price_parts.append(f"구매: {price:,}원")
            elif price_type == "rent":
                if price == 0:
                    price_parts.append("무료보기")
                else:
                    price_parts.append(f"대여: {price:,}원")

        return " | ".join(price_parts)

    def _extract_search_term(self, query: Query) -> str:
        """Extract search term for both dedicated triggers and shared 'book ' global prefix."""
        raw_search = query.search.strip() if query.search else ""
        if not raw_search:
            return ""

        if query.is_global_query():
            parts = raw_search.split(maxsplit=1)
            if len(parts) == 2 and parts[0].lower() == "book":
                return parts[1].strip()
            return ""

        return raw_search

    async def query(self, ctx: Context, query: Query) -> list[Result]:
        results: list[Result] = []
        search_term = self._extract_search_term(query)

        # Return empty results if search term is empty
        if not search_term:
            return results

        try:
            # Make API request to Ridibooks
            params: dict[str, Any] = {
                "keyword": search_term,
                "adult_exclude": ADULT_EXCLUDE,
                "where": ["book", "author"],
                "what": "instant",
                "size": SEARCH_RESULT_SIZE,
                "site": "ridi-store",
            }
            response = await self.http_client.get(RIDIBOOKS_API_URL, params=params)
            response.raise_for_status()

            # Parse JSON response
            data = response.json()
            books = data.get("book", {}).get("books", [])

            # Convert each result to Wox Result
            for book in books:
                # Get book ID
                book_id = book.get("b_id", "")
                if not book_id:
                    continue

                # Get parent tab (웹툰, 도서, etc.)
                parent_tab = book.get("parent_tab", "")
                parent_tab_prefix = f"[{parent_tab}] " if parent_tab else ""

                # Get title
                title = book.get("web_title_title", "").strip()
                if not title:
                    title = book.get("title", "").strip()

                # Check age limit and add 19+ emoji if needed
                age_limit = book.get("age_limit", 0)
                age_emoji = "🔞 " if age_limit >= 19 else ""

                # Format full title with parent tab and age emoji
                full_title = f"{parent_tab_prefix}{age_emoji}{title}"

                # Get authors
                authors_info = book.get("authors_info", [])
                authors = self._format_authors(authors_info)

                # Get description (convert HTML to plain text)
                desc_html = book.get("desc", "")
                desc = self._html_to_text(desc_html)
                # Limit description length
                if len(desc) > 200:
                    desc = desc[:200] + "..."

                # Get price information
                prices_info = book.get("prices_info", [])
                price_text = self._format_prices(prices_info)

                # Get publisher
                publisher = book.get("publisher", "")

                # Build subtitle with author, publisher, price, and description
                subtitle_parts = []
                if authors:
                    subtitle_parts.append(f"저자: {authors}")
                if publisher:
                    subtitle_parts.append(f"출판: {publisher}")
                if price_text:
                    subtitle_parts.append(price_text)
                if desc:
                    subtitle_parts.append(desc)

                sub_title = " | ".join(subtitle_parts) if subtitle_parts else "리디북스 도서 검색 결과"

                # Get cover image
                cover = book.get("cover", {})
                image_url = cover.get("small", "")

                # Construct URL
                url = f"https://ridibooks.com/books/{book_id}"

                # Build actions
                action_context_data = {"url": url}
                actions = [
                    ResultAction(
                        name="Open URL",
                        action=self.open_url_action,
                        is_default=True,
                        context_data=action_context_data,
                    ),
                    ResultAction(
                        name="Copy URL",
                        action=self.copy_url_action,
                        context_data=action_context_data,
                    ),
                ]

                # Create Wox Result with or without preview
                if image_url and image_url.startswith("http"):
                    results.append(
                        Result(
                            title=full_title,
                            sub_title=sub_title,
                            icon=WoxImage(
                                image_type=WoxImageType.RELATIVE,
                                image_data="image/app.png",
                            ),
                            preview=WoxPreview(
                                preview_type=WoxPreviewType.IMAGE,
                                preview_data=image_url,
                            ),
                            actions=actions,
                        )
                    )
                else:
                    results.append(
                        Result(
                            title=full_title,
                            sub_title=sub_title,
                            icon=WoxImage(
                                image_type=WoxImageType.RELATIVE,
                                image_data="image/app.png",
                            ),
                            actions=actions,
                        )
                    )

        except httpx.TimeoutException:
            results.append(
                Result(
                    title="검색 시간 초과",
                    sub_title="리디북스 API 응답 시간이 초과되었습니다. 다시 시도해주세요.",
                    icon=WoxImage(
                        image_type=WoxImageType.RELATIVE,
                        image_data="image/app.png",
                    ),
                )
            )
        except httpx.HTTPError as e:
            results.append(
                Result(
                    title="검색 오류",
                    sub_title=f"리디북스 API 호출 중 오류가 발생했습니다: {str(e)}",
                    icon=WoxImage(
                        image_type=WoxImageType.RELATIVE,
                        image_data="image/app.png",
                    ),
                )
            )
        except Exception as e:
            results.append(
                Result(
                    title="알 수 없는 오류",
                    sub_title=f"오류가 발생했습니다: {str(e)}",
                    icon=WoxImage(
                        image_type=WoxImageType.RELATIVE,
                        image_data="image/app.png",
                    ),
                )
            )

        return results


plugin = RidibooksSearchPlugin()
