# Wordpress-gut

A Python tool that cleans WordPress Gutenberg HTML by removing unnecessary styles, redundant tags, and formatting artifacts.

## What it does

Cleans HTML exported from WordPress Gutenberg editor:

- Removes `<span>` tags with `font-weight: 400` styles
- Strips `aria-level` and `aria-label` attributes
- Converts `<b>` tags to semantic `<strong>` tags
- Removes `<b>` tags inside headings
- Cleans zero-width characters (`\u200c`) and `&nbsp;`
- Removes empty tags
- Copies cleaned HTML to clipboard

## Requirements

- Python 3.7+
- `beautifulsoup4`
- `pyperclip`

## Installation

### Quick install (recommended)

**macOS / Linux:**
```bash
chmod +x install.sh
./install.sh
```

**Windows:**
```cmd
install.bat
```

### Manual install

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

1. Paste your WordPress HTML into `index.html`
2. Run the script:

```bash
python htmlcopy.py
```

3. The cleaned HTML is copied to your clipboard
4. Paste anywhere with `Cmd+V` (macOS) or `Ctrl+V` (Linux/Windows)

## License

MIT
