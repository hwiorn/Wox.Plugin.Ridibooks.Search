import unittest
from unittest.mock import AsyncMock, MagicMock, patch

from wox_plugin import ActionContext, Context, PluginInitParams, Query

from src.main import RidibooksSearchPlugin


class TestRidibooksSearchPlugin(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        self.plugin = RidibooksSearchPlugin()
        self.api = MagicMock()
        self.api.notify = AsyncMock()
        self.api.log = AsyncMock()
        await self.plugin.init(Context.new(), PluginInitParams(api=self.api, plugin_directory="/tmp"))

    def _make_fake_response(self) -> MagicMock:
        fake_response = MagicMock()
        fake_response.raise_for_status = MagicMock()
        fake_response.json.return_value = {
            "book": {
                "books": [
                    {
                        "b_id": "123456",
                        "parent_tab": "도서",
                        "web_title_title": "클린 코드",
                        "age_limit": 0,
                        "authors_info": [{"name": "로버트 C. 마틴"}],
                        "publisher": "인사이트",
                        "prices_info": [{"type": "normal", "price": 29700}],
                        "cover": {"small": "https://img.ridicdn.net/cover/123456/small"},
                    }
                ]
            }
        }
        return fake_response

    async def test_query_returns_wox_0_0_97_compatible_results(self) -> None:
        self.plugin.http_client.get = AsyncMock(return_value=self._make_fake_response())

        query = MagicMock(spec=Query)
        query.search = "클린 코드"
        query.is_global_query.return_value = False

        results = await self.plugin.query(Context.new(), query)

        self.assertEqual(len(results), 1)
        result = results[0]
        self.assertIn("클린 코드", result.title)
        expected_url = "https://ridibooks.com/books/123456"
        self.assertEqual(result.actions[0].context_data, {"url": expected_url})
        self.assertEqual(result.actions[1].context_data, {"url": expected_url})

        ctx = Context.new()
        action_ctx = ActionContext(result_id="", result_action_id="", context_data=result.actions[0].context_data)
        with patch("src.main.webbrowser.open") as mock_open:
            await self.plugin.open_url_action(ctx, action_ctx)
            mock_open.assert_called_once_with(expected_url)

    async def test_global_query_handles_shared_book_prefix_only(self) -> None:
        mock_get = AsyncMock(return_value=self._make_fake_response())
        self.plugin.http_client.get = mock_get

        unrelated = MagicMock(spec=Query)
        unrelated.search = "클린 코드"
        unrelated.is_global_query.return_value = True
        self.assertEqual(await self.plugin.query(Context.new(), unrelated), [])
        mock_get.assert_not_awaited()

        shared = MagicMock(spec=Query)
        shared.search = "book 클린 코드"
        shared.is_global_query.return_value = True
        results = await self.plugin.query(Context.new(), shared)
        mock_get.assert_awaited_once()
        self.assertEqual(len(results), 1)
        self.assertIn("클린 코드", results[0].title)


if __name__ == "__main__":
    unittest.main()
