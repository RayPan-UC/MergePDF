"""Native window wrapper that hosts the PDF merger HTML via pywebview."""

import os
import sys

import webview


def resolve_resource_path(relative):
    # PyInstaller --onefile extracts bundled data to sys._MEIPASS at runtime.
    if getattr(sys, "frozen", False):
        base = sys._MEIPASS
    else:
        base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, relative)


def main():
    html_path = resolve_resource_path("pdf_merger.html")
    webview.create_window(
        "MergePDF",
        url=html_path,
        width=820,
        height=640,
        resizable=False,
    )
    webview.start()


if __name__ == "__main__":
    main()
