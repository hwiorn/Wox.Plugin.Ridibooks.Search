# Ridibooks Search Plugin for Wox 2

> [한국어](README.ko.md) | English

A Wox 2 plugin that enables you to search books on Ridibooks directly from the Wox launcher.

## 🚀 Features

- Search books on Ridibooks in real-time
- Support for multiple content types (웹툰/Webtoon, 도서/Books, 웹소설/Web Novel, 만화/Comics)
- Display comprehensive book information:
  - Title with category badge
  - Author (with alias name support)
  - Publisher
  - Price information (Purchase/Rental/Free)
  - Description (HTML converted to plain text)
- Preview book cover images
- Open book detail page in browser
- Copy book URL to clipboard
- Cross-platform support (Windows, Linux, macOS)

## 📦 Installation

1. Go to the Wox plugin directory:
   - **macOS**: `~/.wox/wox-user/plugins/`
   - **Windows**: `%APPDATA%\Wox\plugins\`
   - **Linux**: `~/.config/wox/plugins/`

2. Go to [release page](https://github.com/hwiorn/Wox.Plugin.Ridibooks.Search/releases) and download the latest version of the plugin

3. Extract the contents of the ZIP file into the Wox plugin directory

4. Restart Wox

## 🔧 Usage

1. Open Wox launcher (default: `Alt + Space`)
2. Type the trigger keyword: `book` followed by your search query
3. Example: `book 개인` or `book romance`
4. Use arrow keys to navigate through results
5. Press `Enter` to open the book page in your browser
6. Press `Ctrl + Enter` to copy the book URL to clipboard

## 📸 Screenshots

The plugin displays search results with:
- **Category badge**: [웹툰], [도서], [웹소설], [만화]
- **Age rating**: 🔞 emoji for 19+ content
- **Book title**: Full title from Ridibooks
- **Author**: Author name (with alias if available)
- **Publisher**: Publishing company
- **Price**: Purchase/Rental/Free viewing options
- **Description**: Clean text description without HTML tags
- **Cover preview**: Book cover image when available

## 🛠️ Development

### Prerequisites

- Python 3.10 or higher
- [uv](https://github.com/astral-sh/uv) package manager

### Setup

```bash
# Install dependencies
make install

# Run linting and type checking
make lint

# Format code
make format

# Build plugin
make build

# Create distributable package
make publish
```

### Project Structure

```
.
├── src/
│   └── main.py           # Main plugin code
├── image/
│   └── app.png           # Plugin icon
├── plugin.json           # Plugin metadata
├── pyproject.toml        # Python project configuration
└── README.md
```

## 📝 Configuration

The plugin uses the following constants that can be modified in `src/main.py`:

- `RIDIBOOKS_API_URL`: Ridibooks search API endpoint
- `SEARCH_RESULT_SIZE`: Number of results to display (default: 7)
- `ADULT_EXCLUDE`: Adult content filter ("n" to include, "y" to exclude, default: "n")

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Wox 2](https://github.com/Wox-launcher/Wox) - The amazing launcher
- [Ridibooks](https://ridibooks.com/) - Book content platform

## 📧 Contact

Tim Lee - hwiorn@gmail.com

Project Link: [https://github.com/hwiorn/Wox.Plugin.Ridibooks.Search](https://github.com/hwiorn/Wox.Plugin.Ridibooks.Search)
