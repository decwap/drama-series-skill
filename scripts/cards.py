#!/usr/bin/env python3
"""Draw a drama series' cards in the house style (1080x1920, Montserrat, gold rule, dark red glow).

Run it in the Higgsfield sandbox (the fonts ship there) or anywhere Montserrat TTFs are available.

  python3 cards.py --title "MY HUSBAND'S" "FUNERAL" --episode 3 --out finish/
  python3 cards.py --title "MY HUSBAND'S" "FUNERAL" --episode 3 --out finish/ --thumb-raw thumb_raw.png
  python3 cards.py --title "MY HUSBAND'S" "FUNERAL" --episode 10 --out finish/ --last   # "THE END" instead

Writes into --out:
  title.png        the episode title card ("EPISODE N" under the series title)
  previously.png   the recap card ("PREVIOUSLY ON / <SERIES>")
  end_text.png     the ending text layer (transparent): "TO BE / CONTINUED…" or "THE END"
  with --thumb-raw (an action frame, any size):
  thumb_clean.png  the frame cropped to 1080x1920
  thumbnail.jpg    the frame with the title and a red "EPISODE N" badge
  end_bg.png       the darkened frame at twice size (for the slow push-in under end_text.png)
"""
import argparse, math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
GOLD = (232, 196, 120)
WHITE = (255, 255, 255)


def find_fonts(arg):
    cands = [arg] if arg else []
    cands += [os.path.expandvars('$HF_WORKFLOWS/short-drama/scripts/editor/fonts/'),
              '/home/user/.higgsfield/workflows/short-drama/scripts/editor/fonts/',
              os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts/')]
    for c in cands:
        if c and os.path.exists(os.path.join(c, 'gf-Montserrat-700.ttf')):
            return c
    raise SystemExit('Montserrat fonts not found: pass --fonts DIR holding gf-Montserrat-500.ttf and gf-Montserrat-700.ttf')


def spaced(d, xy, text, f, fill, track, stroke=0, sfill=(0, 0, 0)):
    widths = [d.textlength(ch, font=f) for ch in text]
    x = xy[0] - (sum(widths) + track * (len(text) - 1)) / 2
    for ch, w in zip(text, widths):
        d.text((x, xy[1]), ch, font=f, fill=fill, anchor='lm', stroke_width=stroke, stroke_fill=sfill)
        x += w + track


def glow_bg():
    small = Image.new('RGB', (W // 4, H // 4))
    px = small.load()
    for y in range(H // 4):
        for x in range(W // 4):
            r = math.hypot((x * 4 - W / 2) / W, (y * 4 - H / 2) / (H * 0.75))
            v = max(0.0, 1 - r / 0.75) ** 1.6
            px[x, y] = (int(70 * v), int(8 * v), int(10 * v))
    return small.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--title', nargs='+', required=True, help='series title, one or two lines, e.g. "MY HUSBAND\'S" "FUNERAL"')
    ap.add_argument('--episode', type=int, required=True)
    ap.add_argument('--out', default='.')
    ap.add_argument('--fonts', default=None)
    ap.add_argument('--thumb-raw', default=None)
    ap.add_argument('--last', action='store_true', help='final episode: "THE END" instead of "TO BE CONTINUED…"')
    a = ap.parse_args()
    F = find_fonts(a.fonts)
    font = lambda w, s: ImageFont.truetype(os.path.join(F, f'gf-Montserrat-{w}.ttf'), s)
    lines = [t.replace("'", '’').upper() for t in a.title]
    series = ' '.join(lines)
    os.makedirs(a.out, exist_ok=True)
    out = lambda n: os.path.join(a.out, n)

    bg = glow_bg()
    # title card
    t = bg.copy(); d = ImageDraw.Draw(t)
    if len(lines) == 1:
        spaced(d, (W / 2, 940), lines[0], font(700, 92), WHITE, 5); rule = 1022
    else:
        spaced(d, (W / 2, 880), lines[0], font(700, 92), WHITE, 5)
        spaced(d, (W / 2, 995), lines[1], font(700, 92), WHITE, 5); rule = 1078
    d.rectangle([W / 2 - 60, rule, W / 2 + 60, rule + 4], fill=GOLD)
    spaced(d, (W / 2, rule + 72), f'EPISODE {a.episode}', font(500, 44), GOLD, 10)
    t.save(out('title.png'))
    # previously card
    p = bg.copy(); d = ImageDraw.Draw(p)
    spaced(d, (W / 2, 905), 'PREVIOUSLY ON', font(500, 50), GOLD, 12)
    d.rectangle([W / 2 - 60, 965, W / 2 + 60, 969], fill=GOLD)
    spaced(d, (W / 2, 1045), series, font(700, 62 if len(series) <= 22 else 50), WHITE, 5)
    p.save(out('previously.png'))
    # ending text layer
    tx = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(tx)
    if a.last:
        spaced(d, (W / 2, 1400), 'THE END', font(700, 104), WHITE + (255,), 12); rule = 1478
    else:
        spaced(d, (W / 2, 1330), 'TO BE', font(700, 96), WHITE + (255,), 10)
        spaced(d, (W / 2, 1445), 'CONTINUED…', font(700, 96), WHITE + (255,), 10); rule = 1528
    d.rectangle([W / 2 - 60, rule, W / 2 + 60, rule + 4], fill=GOLD + (255,))
    spaced(d, (W / 2, rule + 67), series, font(500, 40), GOLD + (255,), 9)
    tx.save(out('end_text.png'))

    if a.thumb_raw:
        raw = Image.open(a.thumb_raw).convert('RGB')
        sc = max(W / raw.width, H / raw.height)
        r2 = raw.resize((round(raw.width * sc), round(raw.height * sc)), Image.LANCZOS)
        base = r2.crop(((r2.width - W) // 2, 0, (r2.width - W) // 2 + W, H))
        base.save(out('thumb_clean.png'))
        th = base.convert('RGBA')
        g = Image.new('L', (1, H))
        for y in range(H):
            g.putpixel((0, y), int(max(0, 215 * (1 - y / 620))) if y < 620 else 0)
        shade = Image.new('RGBA', (W, H), (0, 0, 0, 255)); shade.putalpha(g.resize((W, H)))
        th.alpha_composite(shade); d = ImageDraw.Draw(th)
        if len(lines) == 1:
            spaced(d, (W / 2, 200), lines[0], font(700, 120), (255, 214, 140), 8, stroke=3, sfill=(20, 8, 8))
        else:
            spaced(d, (W / 2, 140), lines[0], font(700, 104), WHITE, 5, stroke=3, sfill=(20, 8, 8))
            spaced(d, (W / 2, 262), lines[1], font(700, 138), (255, 214, 140), 10, stroke=3, sfill=(20, 8, 8))
        bw, bh = 300, 62; bx = (W - bw) // 2; by = 345
        d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=8, fill=(176, 22, 28))
        spaced(d, (W / 2, by + bh / 2 + 2), f'EPISODE {a.episode}', font(700, 40), WHITE, 8)
        th.convert('RGB').save(out('thumbnail.jpg'), quality=93)
        eb = base.convert('RGBA'); eb.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 95)))
        g2 = Image.new('L', (1, H))
        for y in range(H):
            g2.putpixel((0, y), int(min(225, max(0, (y - 820) / (H - 820) * 260))))
        sh2 = Image.new('RGBA', (W, H), (0, 0, 0, 255)); sh2.putalpha(g2.resize((W, H))); eb.alpha_composite(sh2)
        eb.convert('RGB').resize((2 * W, 2 * H), Image.LANCZOS).save(out('end_bg.png'))
    print('cards written to', os.path.abspath(a.out))


if __name__ == '__main__':
    main()
