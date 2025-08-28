# Repository Structure

This document provides a comprehensive overview of the Badgr Scraper repository structure and organization.

## 📁 Directory Structure

```
badgr-scraper/
├── 📁 src/                           # Source code package
│   └── 📁 badgr_scraper/            # Main package directory
│       ├── 📄 __init__.py           # Package initialization and exports
│       ├── 📄 scraper.py            # Core scraping logic (main implementation)
│       └── 📄 cli.py                # Command-line interface
│
├── 📁 examples/                      # Usage examples and demonstrations
│   └── 📄 basic_usage.py            # Basic programmatic usage example
│
├── 📁 tests/                         # Test suite (placeholder for future tests)
│   └── 📄 __init__.py               # Tests package initialization
│
├── 📁 scraped_badges/               # Output directory for scraped data
│   ├── 📁 WGU Academic Credentials/ # Example issuer data
│   ├── 📁 Purdue University Global/ # Example issuer data
│   └── ...                          # Other issuer directories
│
├── 📁 logs/                         # Operation logs and debugging information
│   └── *.log                        # Timestamped log files
│
├── 📄 main.py                       # Main entry point script
├── 📄 badgr_scraper.py             # Legacy scraper (kept for compatibility)
├── 📄 setup.py                      # Package setup and installation
├── 📄 pyproject.toml               # Modern Python project configuration
├── 📄 requirements.txt              # Python dependencies
├── 📄 README.md                     # Comprehensive project documentation
├── 📄 INSTALL.md                    # Detailed installation guide
├── 📄 .gitignore                    # Git ignore rules
└── 📄 REPOSITORY_STRUCTURE.md       # This file
```

## 🔧 Core Components

### 1. Source Package (`src/badgr_scraper/`)

The main package containing all the scraper functionality:

- **`__init__.py`**: Package initialization, version info, and exports
- **`scraper.py`**: Core scraping logic with all the main functions
- **`cli.py`**: Command-line interface with argument parsing and user feedback

### 2. Entry Points

Multiple ways to run the scraper:

- **`main.py`**: Main entry point with enhanced user experience
- **`badgr_scraper.py`**: Legacy entry point (maintained for compatibility)
- **CLI command**: `badgr-scraper` (after package installation)

### 3. Configuration Files

- **`pyproject.toml`**: Modern Python project configuration with metadata
- **`setup.py`**: Traditional setup script for package installation
- **`requirements.txt`**: Python dependencies with version specifications

## 📚 Documentation

### 1. User Documentation

- **`README.md`**: Comprehensive project overview, features, and usage
- **`INSTALL.md`**: Detailed installation instructions and troubleshooting
- **`REPOSITORY_STRUCTURE.md`**: This file - repository organization guide

### 2. Code Documentation

- **Docstrings**: Comprehensive function and class documentation
- **Type Hints**: Python type annotations for better code understanding
- **Comments**: Inline code explanations and examples

## 🚀 Usage Patterns

### 1. Command Line Usage

```bash
# Using main.py
python main.py <issuer_url> [options]

# Using the CLI package
badgr-scraper <issuer_url> [options]

# Using legacy script
python badgr_scraper.py <issuer_url> [options]
```

### 2. Programmatic Usage

```python
# Import from package
from src.badgr_scraper.scraper import scrape_badgr_issuer_complete

# Use the function
result = await scrape_badgr_issuer_complete(issuer_url, output_dir)
```

### 3. Development Usage

```bash
# Install in development mode
pip install -e .

# Install with development dependencies
pip install -e ".[dev]"

# Run tests (when implemented)
pytest

# Code formatting
black src/ tests/
```

## 🔄 Package Evolution

### Current State (v2.0.0)

- **Modern package structure** with `src/` layout
- **Professional CLI interface** with enhanced user experience
- **Comprehensive documentation** and installation guides
- **Legacy compatibility** maintained for existing users

### Future Plans

- **Complete migration** to `src/` package structure
- **Test suite implementation** with pytest
- **CI/CD pipeline** for automated testing and deployment
- **PyPI publication** for easy installation via pip

## 🛠️ Development Workflow

### 1. Code Organization

- **Core logic** in `src/badgr_scraper/scraper.py`
- **Interface layer** in `src/badgr_scraper/cli.py`
- **Entry points** in root directory for easy access
- **Examples** in dedicated directory for learning

### 2. Package Management

- **Dependencies** specified in `requirements.txt`
- **Development tools** configured in `pyproject.toml`
- **Build system** configured for both pip and modern tools
- **Entry points** defined for CLI access

### 3. Quality Assurance

- **Code formatting** with Black
- **Linting** with Flake8
- **Type checking** with MyPy
- **Testing** with pytest (planned)

## 📋 File Descriptions

### Core Files

| File                            | Purpose                      | Status        |
| ------------------------------- | ---------------------------- | ------------- |
| `src/badgr_scraper/scraper.py`  | Main scraping implementation | ✅ Complete   |
| `src/badgr_scraper/cli.py`      | Command-line interface       | ✅ Complete   |
| `src/badgr_scraper/__init__.py` | Package initialization       | ✅ Complete   |
| `main.py`                       | Enhanced main entry point    | ✅ Complete   |
| `badgr_scraper.py`              | Legacy entry point           | ✅ Maintained |

### Configuration Files

| File               | Purpose                      | Status      |
| ------------------ | ---------------------------- | ----------- |
| `pyproject.toml`   | Modern project configuration | ✅ Complete |
| `setup.py`         | Traditional package setup    | ✅ Complete |
| `requirements.txt` | Python dependencies          | ✅ Complete |
| `.gitignore`       | Git ignore rules             | ✅ Complete |

### Documentation

| File                      | Purpose                    | Status      |
| ------------------------- | -------------------------- | ----------- |
| `README.md`               | Project overview and usage | ✅ Complete |
| `INSTALL.md`              | Installation guide         | ✅ Complete |
| `REPOSITORY_STRUCTURE.md` | Repository organization    | ✅ Complete |

### Examples and Tests

| File                      | Purpose                     | Status      |
| ------------------------- | --------------------------- | ----------- |
| `examples/basic_usage.py` | Usage example               | ✅ Complete |
| `tests/__init__.py`       | Test package initialization | ✅ Complete |
| `tests/`                  | Test suite                  | 🔄 Planned  |

## 🔍 Key Design Principles

### 1. **Modularity**

- Clear separation of concerns
- Reusable components
- Easy to maintain and extend

### 2. **Compatibility**

- Legacy support maintained
- Multiple entry points
- Backward compatibility

### 3. **User Experience**

- Clear error messages
- Helpful feedback
- Multiple usage patterns

### 4. **Professional Standards**

- Modern Python packaging
- Comprehensive documentation
- Development tools integration

## 🎯 Getting Started

### For Users

1. **Read the README.md** for project overview
2. **Follow INSTALL.md** for installation instructions
3. **Use main.py** for the best user experience
4. **Check examples/** for usage patterns

### For Developers

1. **Understand the package structure** (this document)
2. **Review the source code** in `src/badgr_scraper/`
3. **Check configuration** in `pyproject.toml`
4. **Follow development guidelines** in README.md

### For Contributors

1. **Fork the repository**
2. **Create a feature branch**
3. **Follow the code style** (Black, Flake8)
4. **Add tests** for new functionality
5. **Update documentation** as needed

## 📞 Support and Resources

- **Documentation**: README.md, INSTALL.md, this file
- **Examples**: examples/ directory
- **Source Code**: src/badgr_scraper/ directory
- **Issues**: GitHub Issues (when repository is public)
- **Discussions**: GitHub Discussions (when repository is public)

---

This repository structure provides a solid foundation for a professional, maintainable, and user-friendly Python package. The organization follows modern Python packaging standards while maintaining compatibility with existing users.
