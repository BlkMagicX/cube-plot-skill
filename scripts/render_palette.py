"""Render the Mac-local skill's color reference from its canonical palette."""
from pathlib import Path

import matplotlib as mpl
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from cube_plot import COLOR_RAMPS, NEUTRAL, SCALAR_MAPS, darken, density_cmap, mcolors


def render(path):
    zh = "/System/Library/Fonts/STHeiti Medium.ttc"
    mono = "/System/Library/Fonts/Supplemental/Courier New.ttf"
    image = Image.new("RGB", (1430, 1565), NEUTRAL["paper"])
    d = ImageDraw.Draw(image)

    def label(x, y, text, size=24, face=zh):
        d.text((x, y), text, font=ImageFont.truetype(face, size), fill=NEUTRAL["frame"])

    def strip(x, y, w, h, cmap):
        pixels = cmap(np.linspace(0, 1, w), bytes=True)[:, :3]
        image.paste(Image.fromarray(np.repeat(pixels[None], h, axis=0)), (x, y))

    label(35, 16, "Cube Plot Style", 42)
    label(37, 80, "同色系细分    两分  1 · 3        三分  1 · 3 · 4        四分  1 · 2 · 3 · 4        散点按密度与用途选档")
    for j, head in enumerate(("第 1 档", "第 2 档 · 柱状", "第 3 档 · 统计折线", "第 4 档 · 过程与轨迹")):
        label(154 + 315*j, 145, head)
    for i, (name, row) in enumerate(zip(("红", "蓝", "绿", "黄", "粉", "浅紫"), COLOR_RAMPS.values())):
        y = 195 + 126*i
        label(34, y+12, name, 30)
        for j, color in enumerate(row):
            x = 154 + 315*j
            d.rectangle((x, y, x+294, y+53), fill=color)
            label(x, y+59, color, 23, mono)
            label(x, y+89, "RGB "+", ".join(map(str, bytes.fromhex(color[1:]))), 18, mono)
    label(35, 957, "中性色", 27)
    for i, (name, color) in enumerate(NEUTRAL.items()):
        x = 154 + i*156
        d.rectangle((x, 963, x+139, 995), fill=color, outline=NEUTRAL["grid"])
        label(x, 1000, name, 18, mono)
        label(x, 1026, color, 19, mono)
    label(35, 1093, "柱体描边与纹路 · 填充色各通道 × 0.75", 24)
    for i, row in enumerate(COLOR_RAMPS.values()):
        x = 36 + i*229
        edge = mcolors.to_hex(darken(row[1])).upper()
        d.rectangle((x, 1139, x+205, 1178), fill=row[1], outline=edge, width=4)
        label(x, 1184, edge, 22, mono)
    label(35, 1240, "数值色带 · 颜色由归一化数值查表", 26)
    for i, (name, cmap) in enumerate(SCALAR_MAPS.items()):
        x = 36 + i*459
        strip(x, 1285, 425, 29, mpl.colormaps[cmap])
        label(x, 1321, {"signed":"零中心有符号量", "magnitude":"单向强度", "ordered_blue":"有序层级"}[name]+"  "+cmap, 21)
    label(35, 1393, "密度与渐变 · 从纸白依次经过本色系 1–4 档，按 sRGB 插值", 25)
    for i, family in enumerate(COLOR_RAMPS):
        x = 36 + i*229
        strip(x, 1442, 205, 31, density_cmap(family))
        label(x, 1484, family, 22, mono)
    image.save(path)


if __name__ == "__main__":
    render(Path(__file__).resolve().parents[1] / "references" / "palette.png")
