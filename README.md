📧 EmailParser



![Tests](https://github.com/coderreynolds/emailparser/actions/workflows/tests.yml/badge.svg)







EmailParser is a lightweight Python library and CLI tool for extracting structured data from emails and exporting it in useful formats.
It’s designed for developers, researchers, and businesses who want quick access to parsed email content without heavy dependencies.---

## 🚀 Features
- Parse raw email files (`.eml`) into structured objects  
- Export results (CSV, JSON, etc.)  
- Simple CLI for one-line parsing  
- Extendable with custom exporters  
- Includes tests to build trust and ensure reliability  

---

## 📂 Project Structure

emailparser/  
├── emailparser/ 			# Core source code  
│   ├── cli.py 			# CLI entrypoint  
│   ├── parser.py 			# Email parsing logic  
│   ├── exporters.py 		# Export functionality  
│   ├── pro_features.py	# Premium / extra features  
│   └── __init__.py  
│  
├── tests/					# Unit tests  
│   ├── test_cli.py  
│   ├── test_parser.py  
│   └── __init__.py  
│  
├── dist/ 					# Build artifacts (wheel, tar.gz)  
├── release/				# Release-ready builds  
├── build_and_package.py	# Build helper script  
├── pyproject.toml 		# Modern build configuration  
├── setup.py 				# Legacy packaging script  
├── setup.cfg 				# Config for setuptools/pytest/etc.  
├── requirements.txt 		# Dev/test dependencies  
└── README.md 				# Documentation  

---

## 🔧 Installation

### From PyPI (recommended):

```bash
pip install emailparser
```

From source:

```bash
git clone https://github.com/yourusername/emailparser.git
cd emailparser
pip install -e .
```

💻 Usage

CLI

```bash
emailparser parse input.eml --export json
```

```python

from emailparser import parser

with open("sample.eml", "r", encoding="utf-8") as f:
    content = f.read()

parsed = parser.parse_email(content)
print(parsed["subject"], parsed["from"])
```

✅ Running Tests
We include tests to ensure stability and trust. Run them with:

```bash
pytest -v
```

📜 License
This project is licensed under the MIT License – see the LICENSE file for details.

🤝 Contributing
Contributions are welcome!
If you’d like to report a bug or request a feature, please open an issue.
Pull requests with improvements or new exporters are encouraged.

