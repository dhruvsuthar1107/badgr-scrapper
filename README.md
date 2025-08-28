# 🎖️ Badgr Scraper

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PyPI version](https://badge.fury.io/py/badgr-scraper.svg)](https://badge.fury.io/py/badgr-scraper)

A comprehensive **Playwright-based web scraper** for extracting badge information from **any Badgr issuer**. This tool can scrape badges from any organization using the Badgr platform, making it perfect for researchers, educators, and developers working with digital credentials.

## ✨ Features

- 🎯 **Universal Badgr Support**: Works with any Badgr issuer (WGU, universities, organizations, etc.)
- 🚀 **Playwright-Powered**: Fast, reliable browser automation with modern web standards
- 🔄 **Smart Resume**: Automatically detects and skips already scraped badges
- 📊 **Progress Tracking**: Detailed logging and real-time progress reporting
- 🛡️ **Robust Error Handling**: Retry logic, timeout management, and graceful failures
- 📁 **Clean File Structure**: Organized output with unique badge IDs and metadata
- 🔍 **Comprehensive Data**: Extracts complete badge JSON with full metadata
- 🎨 **Professional CLI**: Beautiful command-line interface with helpful feedback

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git (for cloning the repository)

### Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/dhruvsuthar1107/badgr-scrapper.git
   cd badgr-scrapper
   ```

2. **Create a virtual environment:**

   ```bash
   python -m venv venv

   # On Windows:
   venv\Scripts\activate

   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers:**
   ```bash
   playwright install chromium
   ```

### Basic Usage

```bash
# Scrape badges from a Badgr issuer
python main.py https://wgu.badgr.com/public/issuers/UP3FmZ9nS0amwFynM_5yUA/badges

# With custom output directory
python main.py https://example.badgr.com/public/issuers/ISSUER_ID/badges ./my_badges

# Show browser window (for debugging)
python main.py https://badgr.com/public/issuers/ISSUER_ID/badges --show-browser

# Enable verbose logging
python main.py https://badgr.com/public/issuers/ISSUER_ID/badges --verbose
```

### Using the CLI

```bash
# Install as a package
pip install -e .

# Use the CLI command
badgr-scrapper https://wgu.badgr.com/public/issuers/UP3FmZ9nS0amwFynM_5yUA/badges
```

## 📖 Detailed Usage

### Command Line Options

| Option               | Description                                                    | Default            |
| -------------------- | -------------------------------------------------------------- | ------------------ |
| `<issuer_url>`       | **Required.** The URL of the Badgr issuer page                 | -                  |
| `[output_directory]` | Directory to save scraped data                                 | `./scraped_badges` |
| `--show-browser`     | Show the browser window during scraping (useful for debugging) | `false`            |
| `--verbose` or `-v`  | Enable verbose logging with detailed debug information         | `false`            |
| `-h, --help`         | Show help message                                              | -                  |

### Finding Issuer URLs

To find an issuer URL:

1. Navigate to the organization's badge page
2. Look for URLs in the format: `https://[domain]/public/issuers/[ISSUER_ID]/badges`
3. The issuer ID is typically a long alphanumeric string

**Example issuer URL patterns:**

- `https://wgu.badgr.com/public/issuers/UP3FmZ9nS0amwFynM_5yUA/badges`
- `https://university.badgr.com/public/issuers/ABC123DEF456/badges`
- `https://company.badgr.com/public/issuers/XYZ789/badges`

## 📁 Output Structure

The scraper creates a well-organized file structure:

```
scraped_badges/
└── [IssuerName]/
    ├── [IssuerName]-List_of_badges.json      # Complete badge list with IDs and URLs
    ├── BadgeName1_BadgeID1.json              # Individual badge data
    ├── BadgeName2_BadgeID2.json
    ├── BadgeName3_BadgeID3.json
    └── ...
```

### Badge List Format

The `[IssuerName]-List_of_badges.json` file contains:

```json
{
  "badge_id_1": {
    "badge_name": "Certificate: Example Badge",
    "badge_url": "https://example.badgr.com/public/badges/badge_id_1"
  },
  "badge_id_2": {
    "badge_name": "Competency: Another Badge",
    "badge_url": "https://example.badgr.com/public/badges/badge_id_2"
  }
}
```

### Individual Badge Files

Each badge file (`BadgeName_BadgeID.json`) contains:

- Complete badge metadata
- Skills and alignments
- Earning criteria
- Issuer information
- Image URLs
- Scraper metadata with timestamp

## 🔧 Advanced Features

### Smart Resume Capability

The scraper automatically:

1. **Loads existing badge lists** to avoid re-extraction
2. **Compares with existing files** to identify missing badges
3. **Only processes missing badges**, saving time and resources
4. **Provides detailed progress reporting** with counts and success rates

### Error Handling & Resilience

- **Timeout Management**: Configurable timeouts with intelligent retry logic
- **Network Resilience**: Handles temporary network issues gracefully
- **Graceful Failures**: Continues processing even if individual badges fail
- **Detailed Logging**: Comprehensive logs for troubleshooting and monitoring

### Supported Badgr Platforms

This scraper works with **any Badgr-powered platform**:

- ✅ WGU Badgr (`wgu.badgr.com`)
- ✅ Generic Badgr instances (`*.badgr.com`)
- ✅ Custom Badgr deployments
- ✅ Badgr.com hosted instances
- ✅ Self-hosted Badgr servers

## 🛠️ Development

### Project Structure

```
badgr-scraper/
├── src/
│   └── badgr_scraper/
│       ├── __init__.py          # Package initialization
│       ├── scraper.py           # Core scraping logic
│       └── cli.py               # Command-line interface
├── examples/
│   └── basic_usage.py           # Usage examples
├── scraped_badges/              # Scraped data output
├── logs/                        # Operation logs
├── main.py                      # Main entry point
├── setup.py                     # Package setup
├── pyproject.toml              # Project configuration
├── requirements.txt             # Dependencies
├── README.md                    # This file
├── INSTALL.md                   # Installation guide
└── .gitignore                   # Git ignore rules
```

### Installation for Development

```bash
# Clone the repository
git clone https://github.com/dhruvsuthar1107/badgr-scrapper.git
cd badgr-scrapper

# Create virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install in development mode
pip install -e ".[dev]"

# Install Playwright browsers
playwright install chromium
```

### Running Tests

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=src/badgr_scraper

# Run specific test file
pytest tests/test_scraper.py
```

### Code Quality

```bash
# Format code
black src/ tests/

# Lint code
flake8 src/ tests/

# Type checking
mypy src/
```

## 📚 Examples

### Basic Scraping

```python
import asyncio
from src.badgr_scraper.scraper import scrape_badgr_issuer_complete

async def main():
    issuer_url = "https://wgu.badgr.com/public/issuers/UP3FmZ9nS0amwFynM_5yUA/badges"
    output_dir = "./my_badges"

    successful, failed = await scrape_badgr_issuer_complete(
        issuer_url=issuer_url,
        output_dir=output_dir,
        show_browser=False,
        log_level=1
    )

    print(f"Scraped {successful} badges successfully")
    print(f"Failed to scrape {failed} badges")

if __name__ == "__main__":
    asyncio.run(main())
```

### Custom Configuration

```python
import asyncio
import logging
from src.badgr_scraper.scraper import scrape_badgr_issuer_complete

async def main():
    # Configure logging
    logging.basicConfig(level=logging.DEBUG)

    # Run scraper with custom settings
    successful, failed = await scrape_badgr_issuer_complete(
        issuer_url="https://example.badgr.com/public/issuers/ISSUER_ID/badges",
        output_dir="./custom_output",
        show_browser=True,  # Show browser for debugging
        log_level=logging.DEBUG
    )

    return successful, failed

if __name__ == "__main__":
    result = asyncio.run(main())
    print(f"Result: {result}")
```

## 🐛 Troubleshooting

### Common Issues

**No badges found:**

- Verify the issuer URL is correct and accessible
- Check if the issuer page is publicly accessible
- Try with `--show-browser` to see what the scraper sees

**Timeout errors:**

- Some badges may take longer to load
- The scraper will retry failed badges automatically
- Check your internet connection

**Permission errors:**

- Ensure you have write permissions to the output directory
- Try running with a different output directory

**Playwright installation issues:**

- Make sure you're in your virtual environment
- Run `playwright install chromium` after installing dependencies
- Check the [INSTALL.md](INSTALL.md) for detailed troubleshooting

### Getting Help

1. **Check the logs**: Detailed logs are saved in the `logs/` directory
2. **Run with verbose mode**: Use `--verbose` for detailed debugging information
3. **Check existing issues**: Search [GitHub issues](https://github.com/dhruvsuthar1107/badgr-scrapper/issues)
4. **Create a new issue**: Include your OS, Python version, and error details

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

### Development Guidelines

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Make your changes** and add tests if applicable
4. **Commit your changes**: `git commit -m 'Add amazing feature'`
5. **Push to the branch**: `git push origin feature/amazing-feature`
6. **Open a Pull Request**

### Code Style

- Follow PEP 8 guidelines
- Use type hints where appropriate
- Add docstrings to functions and classes
- Include tests for new functionality

## 📈 Changelog

### Version 2.0.0

- ✅ **Generalized for any Badgr issuer** (not just WGU)
- ✅ **Improved error handling and retry logic**
- ✅ **Smart resume capability**
- ✅ **Enhanced logging and progress tracking**
- ✅ **Simplified file structure**
- ✅ **Better timeout management**
- ✅ **Professional package structure**
- ✅ **Comprehensive documentation**

### Version 1.0.0

- 🎯 Initial release with WGU-specific functionality
- 🚀 Basic Playwright-based scraping
- 📁 Simple file output structure

## 🙏 Acknowledgments

- **Badgr Team** for the excellent digital credential platform
- **Playwright Team** for the powerful browser automation framework
- **Open Source Community** for inspiration and tools

## 📞 Support

- **Documentation**: [README.md](README.md) and [INSTALL.md](INSTALL.md)
- **Issues**: [GitHub Issues](https://github.com/dhruvsuthar1107/badgr-scrapper/issues)
- **Discussions**: [GitHub Discussions](https://github.com/dhruvsuthar1107/badgr-scrapper/discussions)

---

**Made with ❤️ by Dhruv Satish Suthar**

_Empowering digital credential research and development_
