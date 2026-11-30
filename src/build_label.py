"""Generates the seamless can label (src/label.svg) — Red Edition.

2000 x 2000 tile wrapped around the can: x 0-1000 front, x 1000-2000 back.
Curves use whole periods over 2000 px so the tile repeats seamlessly.
Render: rsvg-convert -w 2000 src/label.svg -o label.png
"""
import math

W = H = 2000
RED, WHITE = "#E4002B", "#FFFFFF"
TAU = math.pi * 2


def wave(fn, step=10):
    return [(x, fn(x)) for x in range(0, W + step, step)]


def poly(points):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in points)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="{RED}"/>']

# white dynamic ribbon
top = lambda x: 1330 + 150 * math.sin(TAU * x / W + 0.9)
bot = lambda x: top(x) + 60 + 40 * math.sin(TAU * x / W * 2 + 1.3)
out.append(f'<polygon points="{poly(wave(top) + wave(bot)[::-1])}" fill="{WHITE}"/>')
thin = wave(lambda x: bot(x) + 36)
out.append(f'<polyline points="{poly(thin)}" fill="none" stroke="{WHITE}" stroke-width="8"/>')

# ---------- FRONT ----------
out.append(f'<g transform="rotate(-8 500 960)">'
           f'<text x="520" y="1010" text-anchor="middle" font-family="TeX Gyre Chorus" font-size="430" fill="{WHITE}">David</text>'
           f'<path d="M170 1062 C 350 1010, 560 1110, 850 1020 C 740 1088, 520 1140, 310 1090 Z" fill="{WHITE}"/>'
           f'</g>')
out.append(f'<text x="500" y="1205" text-anchor="middle" font-family="DM Sans" font-weight="700" font-size="58" letter-spacing="24" fill="{WHITE}">RED EDITION</text>')
out.append(f'<text x="500" y="1700" text-anchor="middle" font-family="DM Sans" font-weight="700" font-size="54" letter-spacing="10" fill="{WHITE}">330 ML</text>')

# ---------- BACK ----------
out.append(f'<text transform="translate(1500 1000) rotate(-90)" text-anchor="middle" font-family="Anton" '
           f'font-size="240" letter-spacing="10" fill="none" stroke="{WHITE}" stroke-width="6" dy="85">KEEP IT SIMPLE</text>')
out.append(f'<text x="1800" y="1700" text-anchor="middle" font-family="DM Sans" font-weight="700" font-size="44" letter-spacing="10" fill="{WHITE}">Nº 01</text>')

out.append('</svg>')
open("label.svg", "w").write("\n".join(out))
print("label.svg written")
