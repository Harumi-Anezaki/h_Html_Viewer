# 機能・仕様書（SPEC）

本ドキュメントは `index.html` の現行コードから抽出した実装済み仕様の正本である。

---

## 1. アプリ概要
- **名称**：結合･拡大（SVG Viewer & HTML Merger）
- **動作形態**：ブラウザ上でローカル動作する単一 HTML アプリケーション（サーバー通信なし、レイアウト・フォント用に Tailwind CSS CDN と Google Fonts `Noto Sans JP` を読み込み）。
- **主な役割**：
  1. 単一の `.svg` / `.html` ファイルを読み込み、自由なズーム・パン操作で閲覧・単一 HTML 保存する。
  2. 複数の `.html` / `.htm` ファイルをグリッド（表形式）または縦連結で1ファイルに結合し、任意で拡大ビューア機能ごと単一 HTML として出力する。

---

## 2. 画面構成とUIコンポーネント

### 2.1 メインビューア画面
- **表示領域（`#container` > `#contentWrapper`）**：
  - 初期状態では案内テキスト（「SVG/HTMLビューア / 下のファイルアイコンからファイルを選択して表示します。」）を表示。
  - `transform-origin: 0 0` と `user-select: text` を持ち、拡大・平行移動中もテキスト選択が可能。
- **右下フローティングボタン群（`#zoomControls`、上から順）**：
  1. **HTMLファイルを結合（`#openMergerBtn`）**：プライマリ丸ボタン（シアン〜ブルー）。結合モーダルを開く。
  2. **ビューアで開く（`#fileLabel` / `#fileInput`）**：プライマリ丸ボタン（シアン〜ブルー）。`.html, .svg` の単一ファイル選択ダイアログを開く。
  3. **このページをダウンロード（`#downloadBtn`）**：セカンダリ丸ボタン（グレー）。現在の表示内容を含んだページ全体を `Download.html` としてダウンロードする。
  4. **リセット（`#resetBtn`）**：セカンダリ丸ボタン（グレー）。表示倍率と位置を初期状態に戻す。
  5. **縮小（`#zoomOutBtn`）**：セカンダリ丸ボタン（グレー）。画面中央基準で縮小する。
  6. **拡大（`#zoomInBtn`）**：セカンダリ丸ボタン（グレー）。画面中央基準で拡大する。

### 2.2 HTML File Merger モーダル（`#merger-modal`）
- **開閉操作**：
  - `#openMergerBtn` クリックまたはドラッグ＆ドロップ結合実行時に開く。
  - 右上の閉じるボタン（`#close-modal-button`）、モーダル外側の背景クリック、または `Escape` キー押下で閉じる。
- **入力・設定要素**：
  - **ファイルを選択 (複数可)（`#file-upload`）**：`accept=".html, .htm"`、`multiple` 対応。選択された HTML ファイル名一覧を `#file-list`（最大高さ制限・スクロールバー付き）に表示する。HTML 以外のファイルが混在していた場合は「HTML以外のファイルは無視されます。」と通知する。
  - **トグルオプション（すべて初期状態 ON）**：
    - `スクリプトを削除する`（`#remove-scripts-checkbox`）
    - `グリッド状に結合する`（`#grid-merge-checkbox`）
    - `拡大機能付加`（`#add-viewer-checkbox`）
  - **結合してダウンロード（`#merge-button`）**：条件を満たすファイル数が選択されている時のみ有効化される（グリッド結合 ON 時は 1 個以上、OFF 時は 2 個以上）。
  - **メッセージ表示欄（`#message-box`）**：`info`（水色）・`success`（緑）・`error`（赤）の3種別で処理結果を表示する。

### 2.3 ドラッグ＆ドロップ全面オーバーレイ（`#drag-overlay`）
- ウィンドウ内へファイルをドラッグ中（`dragenter` 〜 `dragleave` / `drop`、`dragCounter` でネスト要素の出入りを管理）に全画面オーバーレイ（「ここにHTMLファイルをドロップ / オプション全ONで自動的に結合します」）を表示する。

---

## 3. 機能詳細仕様

### 3.1 ビューア機能（SVG Zoom App）
- **単一ファイル読み込み**：
  - `FileReader.readAsText(file)` で選択ファイルを読み込み、`#contentWrapper.innerHTML` に挿入する。
  - 先頭の子要素（`contentWrapper.firstElementChild`）が存在する場合は `style.width = '100%'` を設定し、`resetView()` で倍率・位置を初期化する。
- **ズーム・パン操作**：
  - **ボタン拡大／縮小**：コンテナ中央座標（`clientWidth / 2`, `clientHeight / 2`）を基準に、拡大は `1.4` 倍、縮小は `1 / 1.4` 倍。
  - **ホイール操作（`#container` 上、`passive: false` で既定スクロール抑止）**：
    - `Ctrl + ホイール`：マウスカーソル位置（`e.clientX`, `e.clientY`）を基準に `1.4` 倍（上回転）または `1 / 1.4` 倍（下回転）ズーム。
    - `通常ホイール`：`translateX -= e.deltaX`、`translateY -= e.deltaY` で上下左右にスクロール移動。
  - **ポインタドラッグ移動**：プライマリポインタの左ボタン（`e.isPrimary && e.button === 0`）押下中、カーソルを `grabbing` に変えてドラッグ量に応じて `translateX` / `translateY` を更新する。
  - **リセット**：`scale = 1`, `translateX = 0`, `translateY = 0` に戻す。
- **自己ダウンロード（`#downloadBtn`）**：
  - `"<!DOCTYPE html>" + document.documentElement.outerHTML` から HTML 文字列を生成する。
  - 読み込まれた SVG/HTML コンテンツ内の表示崩れ原因となる以下の3種の `<script>` を正規表現で除去する：
    1. `// svg-pan-zoom` で始まるスクリプトブロック
    2. `http://code.jquery.com/jquery-1.11.1.min.js` を読み込むスクリプトタグ
    3. `window.onload = function() { var panZoom` で始まる初期化スクリプトブロック
  - Blob（`text/html`）を生成し、固定ファイル名 `Download.html` でダウンロードさせる。

### 3.2 HTML ファイル結合機能（HTML File Merger）
- **対象ファイル抽出**：
  - モーダルのファイル選択時：`file.type.match('text/html')` に一致するファイルを対象とする。
  - ドラッグ＆ドロップ時：`file.type.match('text/html')` またはファイル名末尾が `.html` / `.htm` のファイルを対象とする。
- **読み込み**：対象ファイルをすべて `FileReader.readAsText(file, 'UTF-8')` で並列（`Promise.all`）に読み込む。
- **結合モードと変換処理**：
  1. **スクリプト削除（`shouldRemoveScripts: true` の場合）**：
     - `/<script\b[^>]*>[\s\S]*?<\/script>/gi` に一致する全スクリプトタグを除去する。
  2. **グリッド結合（`shouldUseGrid: true` の場合、最小 1 ファイル）**：
     - ファイル数 $k$ に対して $n = \lceil \sqrt{k} \rceil$ を算出し、$n$ 行 $\times$ $n$ 列の `<table border="0" cellspacing="0" cellpadding="0">` を構築する。
     - 各ファイルに `<body>...</body>` があればその内側のみを抽出し、無ければ全文を使用する。また `<div style="height:5px"></div>`（セミコロン有無両対応）を除去して `<td style="vertical-align: top;">` に格納する（端数セルは空 `<td>`）。
     - 余白ゼロ・SVG ブロック表示の最小スタイル付き HTML（`<title>Merged Grid Content</title>`）として組み立てる。
  3. **通常連結（`shouldUseGrid: false` の場合、最小 2 ファイル）**：
     - 各ファイルの内容を `\n\n<!-- File Separator -->\n\n` で区切って単純連結する。
  4. **拡大機能付加（`shouldAddViewer: true` の場合）**：
     - 起動時に保持した `initialAppTemplate` の `#merger-modal` を非表示（`hidden`）にし、`#contentWrapper` 内に結合結果 HTML を差し込んだ単一 HTML を生成する。
- **ドラッグ＆ドロップ即時結合**：
  - ドロップされた対象 HTML ファイルに対し、`shouldRemoveScripts: true` / `shouldUseGrid: true` / `shouldAddViewer: true`（全オプション ON）で結合処理を自動実行する。モーダルを開いて対象ファイル一覧と結果メッセージを表示し、成功時は 2 秒後（エラー時は 2〜3 秒後）にモーダルを自動で閉じる。
- **ファイル保存方式（`downloadFile`）**：
  - 既定ファイル名：拡大機能付加 ON 時は `merged_with_viewer.html`、OFF 時は `merged.html`。
  - `window.showSaveFilePicker` 対応ブラウザでは保存先選択ダイアログを表示して書き込む（ユーザーキャンセル `AbortError` 時はメッセージを出さず中断）。
  - 非対応ブラウザでは `<a download>` による通常ダウンロードへフォールバックする。
