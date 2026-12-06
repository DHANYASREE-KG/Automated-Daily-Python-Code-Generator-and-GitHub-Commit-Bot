"""
File Extension Categorizer.

Classifies a list of filenames into intuitive groups based on extension.
"""

from collections import defaultdict
import os

EXT_MAP = {
    "Code": {".py", ".js", ".ts", ".html", ".css", ".java", ".cpp"},
    "Document": {".pdf", ".docx", ".txt", ".md", ".xlsx"},
    "Image": {".png", ".jpg", ".jpeg", ".gif", ".svg"},
    "Archive": {".zip", ".tar", ".gz", ".7z"},
}


def categorize_files(filenames: list[str]) -> dict[str, list[str]]:
    """Group file names into high-level categories."""
    categories = defaultdict(list)
    for name in filenames:
        _, ext = os.path.splitext(name)
        matched = False
        for cat, ext_set in EXT_MAP.items():
            if ext.lower() in ext_set:
                categories[cat].append(name)
                matched = True
                break
        if not matched:
            categories["Other"].append(name)
    return dict(categories)


if __name__ == "__main__":
    print("=== File Categorizer ===")
    files = ["main.py", "styles.css", "report.pdf", "logo.png", "notes.txt", "archive.zip", "run.sh"]
    for group, items in categorize_files(files).items():
        print(f"{group:10s}: {items}")
