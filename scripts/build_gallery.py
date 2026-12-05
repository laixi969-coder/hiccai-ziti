#!/usr/bin/env python3
"""Build an editorial visual contact-sheet gallery (docs/gallery-overview.jpg) from manifest & assets."""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT_PATH = ROOT / 'docs' / 'gallery-overview.jpg'

FONT_BOLD_CANDIDATES = [
    '/System/Library/Fonts/Hiragino Sans GB.ttc',
    '/System/Library/Fonts/STHeiti Medium.ttc',
    '/System/Library/Fonts/PingFang.ttc',
    '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',
]
FONT_REG_CANDIDATES = [
    '/System/Library/Fonts/STHeiti Light.ttc',
    '/System/Library/Fonts/Hiragino Sans GB.ttc',
    '/System/Library/Fonts/STHeiti Medium.ttc',
    '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',
]

# Editorial specimen card styling for V0.6 cases whose reference images are still pending
SPECIMEN_META = {
    'C018': {
        'bg': '#F7F2E8', 'fg': '#3D2817', 'accent': '#8C5E35',
        'lines': ['把日子过成', '喜欢的样子'],
        'tag': '粗软头马克笔 · 小图极清晰',
    },
    'C019': {
        'bg': '#F5F6F8', 'fg': '#262A30', 'accent': '#687382',
        'lines': ['慢一点，', '好花不怕晚'],
        'tag': '0.7mm 盐系钢笔 · 克制书摘',
    },
    'C020': {
        'bg': '#F7F7F5', 'fg': '#FF4D2A', 'accent': '#FF4D2A',
        'lines': ['别内耗！', '去吹晚风'],
        'tag': '粗斜头荧光涂鸦 · 情绪钩子',
    },
    'C021': {
        'bg': '#F2EDE4', 'fg': '#141414', 'accent': '#5C4F3E',
        'lines': ['山河无恙', '人间皆安'],
        'tag': '魏碑金石行楷 · 苍劲枯笔',
    },
    'C022': {
        'bg': '#EFECE6', 'fg': '#121212', 'accent': '#4A4640',
        'lines': ['破浪', '乘风'],
        'tag': '大斗笔重墨 · 沉雄榜书大片',
    },
    'C023': {
        'bg': '#0E1924', 'fg': '#EDF4FA', 'accent': '#7BA6C9',
        'lines': ['剑指青云', '孤月照雪'],
        'tag': '瘦金冷锋剑意 · 清冷仙侠',
    },
    'C024': {
        'bg': '#F4F7FA', 'fg': '#2C7BE5', 'accent': '#2C7BE5',
        'lines': ['乘风入梦', '自在如云'],
        'tag': '长锋柔毫大草 · 流云游丝',
    },
}


def load_font(candidates, size):
    for p in candidates:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except OSError:
                continue
    return ImageFont.load_default()


def hex_to_rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def draw_specimen_card(width, height, case_id, style_name, font_bold, font_reg, font_small):
    meta = SPECIMEN_META.get(case_id, {
        'bg': '#F3F1EC', 'fg': '#222222', 'accent': '#666666',
        'lines': [case_id], 'tag': style_name,
    })
    bg = hex_to_rgb(meta['bg'])
    fg = hex_to_rgb(meta['fg'])
    accent = hex_to_rgb(meta['accent'])
    is_dark = (0.299 * bg[0] + 0.587 * bg[1] + 0.114 * bg[2]) < 128

    card = Image.new('RGB', (width, height), bg)
    d = ImageDraw.Draw(card)

    # Subtle inner hairline border
    border_col = (55, 72, 92) if is_dark else (218, 214, 206)
    d.rectangle([10, 10, width - 11, height - 11], outline=border_col, width=2)

    # Top pill badge: V0.6 纯提示词可用 · 参考图待补
    badge_bg = (30, 48, 66) if is_dark else (234, 230, 222)
    badge_fg = (180, 205, 228) if is_dark else (95, 90, 82)
    badge_text = 'V0.6 新增 · 纯提示词可用（样图待补）'
    bw = d.textlength(badge_text, font=font_small)
    bx0 = (width - bw) / 2 - 12
    by0 = 26
    d.rounded_rectangle([bx0, by0, bx0 + bw + 24, by0 + 28], radius=14, fill=badge_bg)
    d.text((bx0 + 12, by0 + 6), badge_text, fill=badge_fg, font=font_small)

    # Color swatch dot + hex label
    swatch_y = 74
    d.ellipse([26, swatch_y, 44, swatch_y + 18], fill=fg, outline=border_col, width=1)
    d.text((52, swatch_y + 1), f'示例色 {meta["fg"]}', fill=accent, font=font_small)

    # Sample copy preview (clean centered specimen typography)
    lines = meta['lines']
    copy_font = load_font(FONT_BOLD_CANDIDATES, 42 if len(lines[0]) <= 3 else 34)
    total_h = len(lines) * 52
    start_y = (height - total_h) // 2 - 4
    for idx, line in enumerate(lines):
        lw = d.textlength(line, font=copy_font)
        d.text(((width - lw) / 2, start_y + idx * 54), line, fill=fg, font=copy_font)

    # Bottom characteristic cue
    tag_text = meta['tag']
    tw = d.textlength(tag_text, font=font_reg)
    d.text(((width - tw) / 2, height - 56), tag_text, fill=accent, font=font_reg)
    return card


def main():
    manifest = json.loads((ROOT / 'manifest.json').read_text(encoding='utf-8'))
    styles_data = json.loads((ROOT / 'references' / 'styles.json').read_text(encoding='utf-8'))
    style_names = {s['id']: s['name'] for s in styles_data['styles']}

    cases = manifest['cases']
    cols = 4
    rows = (len(cases) + cols - 1) // cols

    thumb_w, thumb_h = 300, 400
    caption_h = 74
    card_w = thumb_w
    card_h = thumb_h + caption_h
    gap_x, gap_y = 26, 28
    pad_x, pad_top, pad_bottom = 48, 128, 48

    canvas_w = pad_x * 2 + cols * card_w + (cols - 1) * gap_x
    canvas_h = pad_top + rows * card_h + (rows - 1) * gap_y + pad_bottom

    canvas = Image.new('RGB', (canvas_w, canvas_h), (247, 246, 243))
    draw = ImageDraw.Draw(canvas)

    font_title = load_font(FONT_BOLD_CANDIDATES, 36)
    font_sub = load_font(FONT_REG_CANDIDATES, 19)
    font_id = load_font(FONT_BOLD_CANDIDATES, 18)
    font_style = load_font(FONT_BOLD_CANDIDATES, 17)
    font_copy = load_font(FONT_REG_CANDIDATES, 14)
    font_small = load_font(FONT_REG_CANDIDATES, 13)

    # Header
    draw.text((pad_x, 34), 'hiccai-ziti · V0.6 字体风格总览图鉴（23 案例 / 18 风格）',
              fill=(24, 24, 27), font=font_title)
    draw.text((pad_x, 84),
              '点选任意编号（如 C001、C018）或风格名直接告诉 Agent / 即梦迁词使用；C018–C024 为 V0.6 新增纯提示词风格，后续补图后可重跑脚本自动刷新。',
              fill=(102, 102, 110), font=font_sub)

    for idx, c in enumerate(cases):
        r, col = divmod(idx, cols)
        x = pad_x + col * (card_w + gap_x)
        y = pad_top + r * (card_h + gap_y)

        # Card container background + subtle shadow border
        draw.rounded_rectangle([x - 2, y - 2, x + card_w + 2, y + card_h + 2],
                               radius=10, fill=(255, 255, 255), outline=(224, 222, 216), width=1)

        if c.get('image') and (ROOT / c['image']).exists():
            with Image.open(ROOT / c['image']) as im:
                im = im.convert('RGB').resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
                canvas.paste(im, (x, y))
        else:
            spec = draw_specimen_card(
                thumb_w, thumb_h, c['id'], style_names[c['style']],
                font_style, font_copy, font_small,
            )
            canvas.paste(spec, (x, y))

        # Caption strip
        cy = y + thumb_h
        draw.rectangle([x, cy, x + card_w, cy + caption_h], fill=(255, 255, 255))
        draw.line([x, cy, x + card_w, cy], fill=(235, 233, 228), width=1)

        # Badge: Case ID + Style ID
        id_label = f"{c['id']} · {c['style']}"
        draw.text((x + 12, cy + 10), id_label, fill=(30, 30, 34), font=font_id)

        sname = style_names[c['style']]
        draw.text((x + 12, cy + 33), sname, fill=(72, 72, 82), font=font_style)

        title_short = c['title'] if len(c['title']) <= 16 else c['title'][:15] + '…'
        draw.text((x + 12, cy + 54), f'例：{title_short}', fill=(135, 135, 145), font=font_small)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(OUT_PATH, 'JPEG', quality=88, optimize=True)
    print(f'Saved gallery overview: {OUT_PATH} ({OUT_PATH.stat().st_size:,} bytes, {canvas_w}x{canvas_h})')


if __name__ == '__main__':
    main()
