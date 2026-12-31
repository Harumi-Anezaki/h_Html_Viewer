[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md)

# SVG Viewer & HTML Merger

A standalone single-file HTML web application that combines a smooth zoom-and-pan viewer for local SVG / HTML files with a smart multi-file HTML merger.

<!-- readme-demo:demo:start -->

![Opening an SVG diagram, zooming in, dragging to pan and resetting the view](docs/images/demo.gif)

<!-- readme-demo:demo:end -->

---

## 1. Features

- **SVG / HTML Zoom & Pan Viewer**: Open a local `.svg` or `.html` file and freely zoom, pan, and reset the view using floating buttons, `Ctrl + Mouse Wheel`, or pointer drag (while preserving text selection).
- **Smart Multi-HTML Merging**: Merge multiple `.html` / `.htm` files into a single HTML document either in an `n × n` (`n = ceil(√count)`) table grid layout or by sequential concatenation.
- **Standalone Output with Built-in Viewer**: Optionally embed this application's zoom-and-pan viewer directly into the merged output as a self-contained single file (`merged_with_viewer.html`).
- **One-Step Drag & Drop Merge**: Drop HTML files anywhere onto the window to immediately merge and save them with all three merge options enabled.
- **Self-Download of Current View**: Save the currently loaded viewer page as a single standalone HTML file (`Download.html`), automatically stripping conflicting embedded scripts such as `svg-pan-zoom`.

---

## 2. Requirements

- **Browser**: A modern web browser (Chromium-based browsers such as Google Chrome or Microsoft Edge are recommended for native `showSaveFilePicker` save dialogs; other browsers automatically fall back to standard file downloads).
- **Network**: An internet connection is used to load UI styling and typography from Tailwind CSS CDN and Google Fonts (`Noto Sans JP`). All file reading and merging run strictly locally inside the browser.
- **No Build or Server Needed**: Runs directly from the single `index.html` file without Node.js, bundlers, or a local web server.

---

## 3. Installation & Usage

### Launching the App
- Open `index.html` directly in your web browser.

### Viewing SVG / HTML Files
- Click the **folder icon** at the bottom right to select and load a local `.svg` or `.html` file.
- **Zoom In / Out**: Use the `+` / `-` buttons at the bottom right, or hold `Ctrl` and scroll the mouse wheel to zoom around the cursor.
- **Pan & Reset**: Scroll with the mouse wheel or left-drag to pan across the canvas, and click the return-arrow icon to reset zoom and position.
- **Save Current Page**: Click the download icon at the bottom right to download the current page along with its loaded content as `Download.html`.

### Merging HTML Files
- **Custom Merge via Modal**: Click the top expand icon at the bottom right to open the **HTML File Merger** modal, select `.html` / `.htm` files, configure the toggle switches, and click the merge-and-download button.
- **Instant Merge via Drag & Drop**: Drag and drop `.html` / `.htm` files anywhere onto the browser window to automatically merge and save them with all options enabled (remove scripts, grid merge, and built-in viewer).

---

## 4. Configuration & Merge Options

No environment variables or API keys are required. In the HTML File Merger modal, the following three toggle options (all enabled by default) can be configured:

| Option | Default | Description |
| :--- | :---: | :--- |
| **Remove Scripts (`スクリプトを削除する`)** | ON | Strips all `<script>...</script>` tags from each input HTML file before merging. |
| **Grid Merge (`グリッド状に結合する`)** | ON | When ON, arranges each file's `<body>` content into an `n × n` grid table (requires 1+ files). When OFF, concatenates files vertically with an HTML comment separator (requires 2+ files). |
| **Add Zoom Viewer (`拡大機能付加`)** | ON | When ON, wraps the merged output in the zoom/pan viewer UI (`merged_with_viewer.html`). When OFF, outputs only the merged HTML content (`merged.html`). |

---

## 5. Notes & Limitations

- **100% Local Processing**: Selected or dropped files are processed entirely in browser memory and are never uploaded to any external server.
- **Keep Single-File Structure**: Because self-download and viewer-enabled exports clone `index.html`'s own DOM into a standalone file, do not split CSS or JavaScript into external files.
- **Impact of Script Removal**: If your input HTML files rely on JavaScript for dynamic rendering, keeping script removal ON will strip those scripts. Use the modal (instead of drag & drop) and turn script removal OFF when scripts must be preserved.
- **Offline Appearance**: Core viewing and merging logic work offline, but UI styling requires loading Tailwind CSS from its CDN.
