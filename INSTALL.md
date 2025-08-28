# Installation Guide

This guide will help you install and set up the Badgr Scraper on your system.

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git (for cloning the repository)

## Installation Methods

### Method 1: Install from Source (Recommended)

1. **Clone the repository:**

   ```bash
   https://github.com/dhruvsuthar1107/badgr-scrapper.git
   cd badgr-scraper
   ```

2. **Create a virtual environment (recommended):**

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

5. **Verify installation:**
   ```bash
   python -c "import playwright; print('Playwright installed successfully!')"
   ```

### Method 2: Install as a Package

1. **Install directly from the repository:**

   ```bash
   pip install git+https://github.com/dhruvsuthar1107/badgr-scrapper.git
   ```

2. **Install Playwright browsers:**
   ```bash
   playwright install chromium
   ```

### Method 3: Development Installation

1. **Clone and install in development mode:**

   ```bash
   git clone https://github.com/dhruvsuthar1107/badgr-scrapper.git
   cd badgr-scrapper
   pip install -e .
   ```

2. **Install development dependencies:**

   ```bash
   pip install -e ".[dev]"
   ```

3. **Install Playwright browsers:**
   ```bash
   playwright install chromium
   ```

## Troubleshooting

### Common Issues

#### 1. Playwright Installation Fails

**Error:** `playwright: command not found`

**Solution:**

```bash
# Make sure you're in your virtual environment
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install playwright
pip install playwright

# Install browsers
python -m playwright install chromium
```

#### 2. Permission Errors on Linux/macOS

**Error:** `Permission denied` when installing browsers

**Solution:**

```bash
# Use sudo for system-wide installation
sudo playwright install chromium

# Or install for current user only
playwright install chromium --with-deps
```

#### 3. Python Version Issues

**Error:** `Python 3.8+ required`

**Solution:**

```bash
# Check your Python version
python --version

# If using Python 3, you might need to use python3
python3 --version
python3 -m pip install -r requirements.txt
```

#### 4. Network/Proxy Issues

**Error:** `Connection timeout` or `SSL errors`

**Solution:**

```bash
# Use a different package index if needed
pip install -r requirements.txt -i https://pypi.org/simple/

# Or configure pip to use your proxy
pip install --proxy http://user:password@proxyserver:port -r requirements.txt
```

### System-Specific Instructions

#### Windows

1. **Install Python:**

   - Download from [python.org](https://python.org)
   - Make sure to check "Add Python to PATH" during installation

2. **Install Git:**

   - Download from [git-scm.com](https://git-scm.com)

3. **Use Command Prompt or PowerShell:**
   ```cmd
   git clone https://github.com/dhruvsuthar1107/badgr-scrapper.git
   cd badgr-scrapper
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   playwright install chromium
   ```

#### macOS

1. **Using Homebrew (recommended):**

   ```bash
   brew install python git
   ```

2. **Or download from official sources:**

   - Python: [python.org](https://python.org)
   - Git: [git-scm.com](https://git-scm.com)

3. **Installation:**
   ```bash
   git clone https://github.com/dhruvsuthar1107/badgr-scrapper.git
   cd badgr-scrapper
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   playwright install chromium
   ```

#### Linux (Ubuntu/Debian)

1. **Install system dependencies:**

   ```bash
   sudo apt update
   sudo apt install python3 python3-pip python3-venv git
   ```

2. **Installation:**
   ```bash
   git clone https://github.com/dhruvsuthar1107/badgr-scrapper.git
   cd badgr-scrapper
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   playwright install chromium
   ```

#### Linux (CentOS/RHEL/Fedora)

1. **Install system dependencies:**

   ```bash
   # CentOS/RHEL 8+
   sudo dnf install python3 python3-pip python3-venv git

   # CentOS/RHEL 7
   sudo yum install python3 python3-pip git
   python3 -m pip install --user virtualenv
   ```

2. **Installation:**
   ```bash
   git clone https://github.com/dhruvsuthar1107/badgr-scrapper.git
   cd badgr-scrapper
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   playwright install chromium
   ```

## Verification

After installation, verify everything works:

```bash
# Check Python version
python --version

# Check Playwright installation
python -c "import playwright; print('Playwright version:', playwright.__version__)"

# Check if browsers are installed
playwright --version

# Test the scraper (this will show help)
python main.py --help
```

## Next Steps

Once installation is complete, you can:

1. **Read the README.md** for usage instructions
2. **Try a simple scrape** with a test URL
3. **Check the examples** in the documentation

## Getting Help

If you encounter issues:

1. Check the [troubleshooting section](#troubleshooting) above
2. Search existing [GitHub issues](https://github.com/dhruvsuthar1107/badgr-scrapper/issues)
3. Create a new issue with:
   - Your operating system and version
   - Python version (`python --version`)
   - Full error message
   - Steps to reproduce the issue
