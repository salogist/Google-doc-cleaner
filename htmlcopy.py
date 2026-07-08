from bs4 import BeautifulSoup
import pyperclip
import os
import re
import sys


def clean_html(html_content):
    """Clean WordPress Gutenberg HTML by removing unnecessary styles and tags."""
    # 1. Replace &nbsp; with a space
    html_content = html_content.replace("&nbsp;", " ")

    # 2. Replace zero-width non-joiner with normal space
    html_content = html_content.replace("\u200c", " ")
    soup = BeautifulSoup(html_content, "html.parser")

    # 3. Remove <span style="font-weight: 400;">...</span>
    for span in soup.find_all("span"):
        style = span.get("style", "")
        if style.strip() == "font-weight: 400;":
            span.unwrap()
        else:
            if "font-weight: 400" in style:
                del span["style"]

    # 4. Remove style="font-weight:400;" and aria-level="1" from all tags
    for tag in soup.find_all(True):
        if "style" in tag.attrs and "font-weight: 400" in tag["style"]:
            del tag.attrs["style"]
        if "aria-level" in tag.attrs and tag["aria-level"] == "1":
            del tag.attrs["aria-level"]
        if "aria-label" in tag.attrs:
            del tag.attrs["aria-label"]

    # 5. Unwrap all remaining <span> tags
    for span in soup.find_all("span"):
        span.unwrap()

    # 6. Remove <b> inside heading tags
    for heading in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"]):
        for b_tag in heading.find_all("b"):
            b_tag.unwrap()

    # 7. Convert all other <b> tags to <strong>
    for b_tag in soup.find_all("b"):
        strong_tag = soup.new_tag("strong")
        strong_tag.string = b_tag.get_text(strip=True)
        b_tag.replace_with(strong_tag)

    # 8. Remove empty tags (tags without any content)
    for tag in soup.find_all(True):
        if not tag.get_text(strip=True) and not tag.find_all(True):
            tag.decompose()

    # 9. Clean extra spaces and double newlines
    cleaned_html = str(soup)
    cleaned_html = re.sub(r"\s+", " ", cleaned_html)
    cleaned_html = cleaned_html.strip()

    return cleaned_html


def get_clipboard_key():
    """Return the correct paste shortcut based on OS."""
    if sys.platform == "darwin":
        return "Cmd + V"
    return "Ctrl + V"


def main():
    file_path = os.path.join(os.path.dirname(__file__), "index.html")

    if not os.path.exists(file_path):
        print("Error: index.html not found in the same directory as this script.")
        sys.exit(1)

    with open(file_path, "r", encoding="utf-8") as f:
        html_input = f.read()

    cleaned = clean_html(html_input)
    pyperclip.copy(cleaned)

    paste_key = get_clipboard_key()
    print("HTML cleaned successfully!")
    print(f"Result copied to your clipboard. Paste with {paste_key}.")


if __name__ == "__main__":
    main()
