"""README のデモ GIF を録画する時の操作手順（AI エージェントの録画スキルが読む）"""
URL = "index.html"
SIZE = (960, 600)
ALT = {
    "README.md": "Opening an SVG diagram, zooming in, dragging to pan and resetting the view",
    "README.ja.md": "SVG の図を開き、拡大してドラッグで移動し、元の表示に戻す操作",
    "README.zh-CN.md": "打开 SVG 图，放大、拖动平移后复位",
}


def box(x, y, color, title, note):
    return (f'<rect x="{x}" y="{y}" width="190" height="96" rx="12" fill="{color}"/>'
            f'<text x="{x + 95}" y="{y + 38}" font-size="22" font-weight="bold" text-anchor="middle">{title}</text>'
            f'<text x="{x + 95}" y="{y + 70}" font-size="12" text-anchor="middle">{note}</text>')


# 見本の図（架空の作業の流れ）
SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 600" font-family="sans-serif" fill="#1f2937">'
       '<text x="480" y="60" font-size="30" font-weight="bold" text-anchor="middle">文化祭の準備の流れ（見本）</text>'
       '<path d="M250 188H385M575 188H710M805 236V370M710 418H575M385 418H250" stroke="#64748b" '
       'stroke-width="4" fill="none"/>'
       + box(60, 140, "#bfdbfe", "企画", "案を出して投票で決める")
       + box(385, 140, "#bbf7d0", "予算", "材料費を表にまとめる")
       + box(710, 140, "#fde68a", "買い出し", "材料を分担して買う")
       + box(710, 370, "#fbcfe8", "制作", "看板と衣装を放課後に作る")
       + box(385, 370, "#ddd6fe", "リハーサル", "受付の動きを通しで確認")
       + box(60, 370, "#fecaca", "本番", "当番表どおりに交代する")
       + '</svg>')


def run(demo):
    demo.wait(0.5)
    demo.move("#fileLabel")
    demo.wait(0.4)
    # ファイル選択の画面は録画に映らない
    demo.page.set_input_files("#fileInput", {"name": "flow.svg", "mimeType": "image/svg+xml",
                                             "buffer": SVG.encode("utf-8")})
    demo.wait(1.5)
    demo.click("#zoomInBtn", after=0.4)
    demo.click("#zoomInBtn", after=1.2)
    demo.drag((250, 300), (700, 300))
    demo.wait(1.2)
    demo.click("#resetBtn", after=1)
