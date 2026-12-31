# AGENTS.md — SVG Viewer & HTML Merger (結合･拡大) Project Rules & Conventions

このファイルはプロジェクトの構造・絶対制約・実装規約をまとめたAIエージェント共通の正本ルールである。編集前に必ず本ファイルと `docs/SPEC.md`・`docs/DECISIONS.md` を確認すること。

---

## Part 1: Project Core（地図と絶対制約）

### 1. 概要・種別
- **SVG Viewer & HTML Merger（結合･拡大）**：ローカルの SVG / HTML ファイルを拡大・縮小・パン操作で閲覧できるビューア機能と、複数の HTML ファイルをグリッド状（または連結）に結合してビューア機能付き単一 HTML として保存できるツールを1つに統合した Web アプリ。
- **種別**：`standard`（単一 HTML 完結型スタンドアロン Web アプリ／ビルド工程なし・外部 API 通信なし）。

### 2. ディレクトリ構成
- `index.html`：スタイル・UI（ビューア／結合モーダル／D&Dオーバーレイ）・JSロジックをすべて内包する単一アプリ本体
- `.gitignore`：環境変数・OS／エディタ一時ファイル等の除外設定
- `AGENTS.md`：本ファイル（AIエージェント向けプロジェクト地図・実装規約）
- `docs/SPEC.md`：実装済み機能・画面・入出力仕様の正本
- `docs/DECISIONS.md`：設計判断・Non-Goals（意図的に実装しない機能）・技術的負債バックログ
- `docs/VERIFY.md`：変更後の動作確認・スモークテスト手順
- `docs/demo/`：README のデモ GIF を録画する操作手順（`demo.py`）
- `docs/images/`：README に載せるデモ GIF
- `README.md` / `README.ja.md` / `README.zh-CN.md`：英・日・中の3言語同期 README

### 3. 絶対禁止事項・最重要制約
- **単一 HTML 自己複製構造の維持**：「このページをダウンロード（`#downloadBtn`）」および結合時の「拡大機能付加（`#add-viewer-checkbox`）」が `document.documentElement.outerHTML` を丸ごと単一 `.html` として出力するため、承認なく外部 `.js` / `.css` ファイルへ物理分割して単体動作を壊さないこと。
- **シークレット・個人パス直書き禁止**：APIキー・トークン・認証情報・ローカルPC固有のユーザー名入り絶対パスをコードやドキュメントに含めないこと。
- **Non-Goals の勝手な実装禁止**：`docs/DECISIONS.md` で非実装と定められた機能を承認なく追加しないこと。
- **ドキュメント同期**：機能・UI・操作方法などユーザー可視の変更を行った場合は、完了前に `docs/SPEC.md` および `README.md` / `README.ja.md` / `README.zh-CN.md` を同期更新すること。

---

## Part 2: Coding & UI Conventions（既存多数派パターンの凍結規約）

### 1. ファイル構成と論理セクション分割
- `index.html` 単一ファイル構成を維持し、物理分割の代わりに以下の論理セクション区切りを厳守する：
  1. `<head>`：CDN 読み込み（Tailwind CSS CDN、Google Fonts `Noto Sans JP`）およびカスタム `<style>`（レイアウト・スクロールバー等）
  2. `<body>` HTML：
     - `<!-- === SVG Zoom App UI === -->`（`#fileInput`, `#container` > `#contentWrapper`）
     - `<!-- === 右下のボタン群 (デザイン統一版) === -->`（`#zoomControls` 内のフローティング丸ボタン群）
     - `<!-- === HTML File Merger Modal === -->`（`#merger-modal`）
     - `<!-- === Drag & Drop Overlay === -->`（`#drag-overlay`）
  3. `<script>`（`DOMContentLoaded` 内を3ブロックに分離）：
     - モーダル開閉の共通制御（`openModal`, `closeModal`）
     - `// --- SVG Zoom App ロジック ---`（即時実行関数 IIFE）
     - `// --- HTML File Merger ロジック ---`（即時実行関数 IIFE）

### 2. 命名規則
- **JavaScript 変数・関数**：`camelCase` で統一（例：`updateTransform`, `resetView`, `performMerge`, `updateMergeButtonState`, `downloadFile`）。
- **HTML `id` 属性**：
  - 現行コードは統合元の経緯により後述の2系統が混在しているため、既存要素の `id` は安易に改名しない（自己複製時の文字列置換 `#contentWrapper` / `#merger-modal` との整合を壊さないため）。
  - 新規要素を追加する場合は、追加先セクションの既存命名（ビューア側は `camelCase`、結合モーダル・D&D側は `kebab-case`）に合わせる。

### 3. 状態管理の正本と更新フロー
- **ブラウザ永続ストレージ不使用**：`localStorage` / `sessionStorage` / `IndexedDB` は使用せず、すべてメモリ上のクロージャ変数と DOM 状態で完結させる。
- **スコープ分離**：
  - ビューア状態（`scale`, `translateX`, `translateY`, `isPanning`, `startX`, `startY`）はビューア用 IIFE 内に閉じ込め、座標・倍率変更時は必ず `updateTransform()` を通じて `#contentWrapper.style.transform` に反映する。
  - 結合状態（`initialAppTemplate`, `selectedFiles`, `dragCounter`）は結合用 IIFE 内に閉じ込め、`initialAppTemplate` は初期 DOM 汚染前に取得する。
- **自己複製テンプレートへの配慮**：`#contentWrapper` や `#merger-modal` のタグ構造・属性順を変更する場合は、自己ダウンロードおよび `shouldAddViewer` 時の文字列置換処理が破綻しないことを必ず検証する。

### 4. UIトーン・インタラクション基準
- **配色・テーマ**：
  - メインビューア領域：ウォームホワイト背景（`#fffaf6`）、フォント `'Noto Sans JP', sans-serif`
  - 右下フローティング操作ボタン：円形・ホバー拡大（`rounded-full shadow-lg hover:scale-110`）。主要アクション（結合・ファイルを開く）はシアン〜ブルーグラデーション（`w-14 h-14 bg-gradient-to-br from-cyan-500 to-blue-600`）、補助操作（自己保存・リセット・縮小・拡大）はグレーグラデーション（`w-12 h-12 bg-gradient-to-br from-gray-500 to-gray-600`）
  - モーダル・D&Dオーバーレイ：ダーク＋すりガラス調（`bg-gray-900/80 backdrop-blur-sm` / `bg-gray-800/70 backdrop-blur-xl`、アクセントは `cyan-500` / `cyan-600` / `sky-400`）
- **通知・ダイアログ**：`alert()` 等のネイティブダイアログは使わず、モーダル内の `#message-box`（`showMessage(message, type)`：`info` / `success` / `error`）で状態通知を行う。

### 5. 現行コードの外れ値メモ（既存挙動維持のため未変更）
- **HTML `id` の2系統混在**：ビューア側（`fileInput`, `contentWrapper`, `openMergerBtn` 等）は `camelCase`、結合モーダル側（`merger-modal`, `file-upload`, `grid-merge-checkbox` 等）は `kebab-case` となっている。
- **冒頭・末尾の二重 HTML ラッパー**：ファイル先頭（`<title>結合･拡大</title>`）と9行目以降（`<title>SVG Viewer & HTML Merger</title>`）で `<!DOCTYPE html><html><head><body>` が二重に入れ子になっている（詳細は `docs/DECISIONS.md` バックログ参照）。
- **インデントの一部混在**：4スペース主体だが、モーダル内のトグルスイッチ周辺などにタブ文字混在箇所がある。
