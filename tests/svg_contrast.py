"""見本SVGの実描画でラベル色と直下の背景色を標本化する補助。"""
import io
import re
from PIL import Image


# 表示された色を標本化する。ピクセル内の文字と背景の差であり、色以外の手掛かりや
# 図形の輪郭コントラスト・支援技術の体験を自動的に保証するものではない。
def luminance(rgb):
    srgb = [v / 255 for v in rgb]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in srgb]
    return sum(v * w for v, w in zip(linear, (0.2126, 0.7152, 0.0722)))


def pixel_contrast(a, b):
    l1, l2 = sorted((luminance(a), luminance(b)))
    return (l2 + 0.05) / (l1 + 0.05)


def svg_label_contrast(page):
    result = {"lowest_ratio": None, "low": [], "unmeasured": [], "labels_measured": 0}
    for svg in page.locator("main figure svg").all():
        svg.scroll_into_view_if_needed()
        labels = svg.evaluate("""s=>{const r=s.getBoundingClientRect();
          return [...s.querySelectorAll('text')].map(t=>{const a=t.getBoundingClientRect(), style=getComputedStyle(t);
            return {page:s.closest('section').id,label:t.textContent.trim(),fill:style.fill,
              rect:[a.left-r.left,a.top-r.top,a.right-r.left,a.bottom-r.top]};});}""")
        normal = Image.open(io.BytesIO(svg.screenshot(animations="disabled"))).convert("RGB")
        hidden = page.add_style_tag(content="main figure svg text{visibility:hidden!important}")
        try:
            background = Image.open(io.BytesIO(svg.screenshot(animations="disabled"))).convert("RGB")
        finally:
            hidden.evaluate("e=>e.remove()")
        for row in labels:
            info = {"page": row["page"], "label": row["label"]}
            color = re.fullmatch(r"rgb\((\d+), (\d+), (\d+)\)", row["fill"])
            if not color or normal.size != background.size:
                result["unmeasured"].append(info)
                continue
            foreground = tuple(map(int, color.groups()))
            left, top, right, bottom = row["rect"]
            values = []
            # アンチエイリアス済みの縁ではなく、文字色と一致する画素の背後を比較する。
            for y in range(max(0, int(top)-1), min(normal.height, int(bottom)+2)):
                for x in range(max(0, int(left)-1), min(normal.width, int(right)+2)):
                    ink, ground = normal.getpixel((x,y)), background.getpixel((x,y))
                    if max(abs(a-b) for a,b in zip(ink,foreground)) <= 14 and max(abs(a-b) for a,b in zip(ink,ground)) > 14:
                        values.append(pixel_contrast(foreground,ground))
            if not values:
                result["unmeasured"].append(info)
                continue
            ratio = min(values)
            result["labels_measured"] += 1
            prior = result["lowest_ratio"]
            result["lowest_ratio"] = ratio if prior is None else min(prior, ratio)
            if ratio < 4.5:
                result["low"].append(dict(info, ratio=round(ratio,2)))
    return result

