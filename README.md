# MergePDF

A lightweight desktop PDF merger — fully offline, drag to reorder.

![Screenshot](assets/Screenshot.png)

## Features

- **Offline by design.** Every PDF stays on your machine; nothing is uploaded.
- **Drag to reorder.** Reorder the merge sequence with a grab-and-drop, or remove items with one click.
- **Native save dialog.** Pick the output folder and filename via the standard Windows save dialog.
- **Bilingual UI.** Toggle between English and 中文 with one click (defaults to English).
- **Single-file executable.** ~16 MB, no installer, no Python required.

## Quick start

1. Download [`MergePDF.exe`](MergePDF.exe) (or grab the latest [Release](../../releases)).
2. Double-click to launch.
3. Drop or pick your PDFs, drag to reorder, then click **Merge & Save**.

> Windows 10 / 11 ship with the WebView2 runtime by default. On older systems, install it from [Microsoft](https://developer.microsoft.com/microsoft-edge/webview2/) first.

## Build from source

Requirements: Python 3.10+, Windows.

All source files live under [`scripts/`](scripts/). Run the commands from inside that folder:

```bash
cd scripts
pip install pywebview pyinstaller pillow
python generate_icon.py
python -m PyInstaller --onefile --windowed --name MergePDF --icon icon.ico ^
  --add-data "pdf_merger.html;." ^
  --add-data "pdf-lib.min.js;." ^
  --add-data "pdf.min.js;." ^
  --add-data "pdf.worker.min.js;." ^
  --distpath .. launcher.py
```

The built executable is written to `MergePDF.exe` at the repository root.

## Tech stack

| Layer | Choice |
| --- | --- |
| UI | HTML + CSS + vanilla JS |
| PDF engine | [pdf-lib](https://pdf-lib.js.org/) (bundled locally) |
| Window host | [pywebview](https://pywebview.flowrl.com/) over WebView2 |
| Packaging | [PyInstaller](https://pyinstaller.org/) |
