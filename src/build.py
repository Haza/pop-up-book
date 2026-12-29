#!/usr/bin/env python3
"""Builds theme.css from theme.src.css.

The paper scenery is drawn here as SVG and placed inline in the CSS, so the theme
loads nothing from outside. Run it without arguments to update ../theme.css.
"""
import math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
INK = '#1b1140'
S = 'filter="url(#s)"'  # every piece of paper drops a shadow


def share(body):
    """A drawing used more than once in a picture is written once, then reused."""
    group = re.compile(r'<g filter="url\(#s\)" (transform="[^"]*")>((?:(?!</?g).)*)</g>')
    seen = [m[2] for m in group.finditer(body)]
    ids = {b: f'd{i}' for i, b in enumerate(b for b in dict.fromkeys(seen) if seen.count(b) > 1)}
    body = group.sub(lambda m: f'<use href="#{ids[m[2]]}" {S} {m[1]}/>' if m[2] in ids else m[0], body)
    return ''.join(f'<g id="{i}">{b}</g>' for b, i in ids.items()), body


def svg(w, h, body, dx=0, dy=-5, blur=5, op=.38, stretch=False):
    f = f'<filter id="s" x="-20%" y="-30%" width="140%" height="160%"><feDropShadow dx="{dx}" dy="{dy}" stdDeviation="{blur}" flood-color="#0b1c50" flood-opacity="{op}"/></filter>'
    extra = ' preserveAspectRatio="none"' if stretch else ''
    shared, body = share(body)
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"{extra}><defs>{f}{shared}</defs>{body}</svg>'
    # inside url("..."), only these characters need care
    return 'url("data:image/svg+xml,' + s.replace('"', "'").replace('%', '%25').replace('#', '%23') + '")'


def at(x, y, k, body):
    return f'<g {S} transform="translate({x} {y}) scale({k})">{body}</g>'


# Things that stand up ---------------------------------------------------------
def pine(c='#0c7a4b', d='#075c38', snow=None):
    b = f'<path fill="#7a3f1d" d="M-5 0h10v-18h-10z"/><path fill="{c}" d="M-34-14L0-62 34-14zM-28-42L0-86 28-42zM-20-68L0-108 20-68z"/><path fill="{d}" d="M0-62L34-14H0zM0-86L28-42H0zM0-108L20-68H0z"/>'
    return b + (f'<path fill="{snow}" d="M0-108L10-88l-6-4-4 6-5-6-5 4zM-17-59L0-86l17 27-8-4-9 7-9-7z"/>' if snow else '')


def maple(c, d):
    return f'<path fill="#6b3a1c" d="M-5 0h10l-2-46h-6z"/><path fill="{c}" d="M0-104c22 0 38 17 38 38S22-28 0-28s-38-17-38-38 16-38 38-38z"/><path fill="{d}" d="M0-104c22 0 38 17 38 38S22-28 0-28z"/>'


def house(r='#e0301c', w='#fff', win='#ffd93b', snow=None):
    b = f'<path fill="{w}" d="M-28 0V-44H28V0z"/><path fill="#0b1c50" fill-opacity=".13" d="M8 0V-44H28V0z"/><path fill="{r}" d="M-36-42L0-76 36-42z"/>'
    b += f'<path fill="{snow}" d="M-26-52L0-76 26-52l-9-3-8 6-9-6-9 6-8-6z"/>' if snow else ''
    return b + f'<path fill="{win}" d="M-18-32h13v13h-13zM8-32h13v13H8z"/><path fill="{INK}" d="M-6 0v-15a6 6 0 0 1 12 0V0z"/>'


def cactus(c='#2f8f5b', d='#1f6e43'):
    return f'<path fill="{c}" d="M-9 0v-84a9 9 0 0 1 18 0V0z"/><path fill="{c}" d="M-9-30h-14a8 8 0 0 1-8-8v-20a6 6 0 0 1 12 0v14h10zM9-42h12v-18a6 6 0 0 1 12 0v24a8 8 0 0 1-8 8H9z"/><path fill="{d}" d="M2 0v-92a9 9 0 0 1 7 8V0z"/><circle cx="0" cy="-94" r="6" fill="#ff5d8f"/>'


def adobe(w='#f6d3a3', d='#dba86c'):
    return f'<path fill="{w}" d="M-34 0v-40h40V0zM6 0v-58h28V0z"/><path fill="{d}" d="M-6 0v-40H6V0zM24 0v-58h10V0z"/><path fill="#7a3f1d" d="M-37-44h46v6h-46zM3-62h34v6H3z"/><path fill="{INK}" d="M-26 0v-18a6 6 0 0 1 12 0V0z"/><path fill="#2aa7a1" d="M12-44h9v12h-9z"/>'


def tower(c, d, h=110, w=40, win='#ffe27a', spire=False):
    a = w / 2
    b = f'<path fill="{c}" d="M{-a} 0V{-h}H{a}V0z"/><path fill="{d}" d="M{a*.4} 0V{-h}H{a}V0z"/>'
    b += f'<path fill="{d}" d="M-3 {-h}L0 {-h-26} 3 {-h}z"/>' if spire else ''
    lit = ''.join(f'M{x:g} {-y}h7v9h-7z' for i, y in enumerate(range(18, h - 8, 17)) for j, x in enumerate((-a + 6, -a + 18)) if (i * 2 + j) % 5)
    return b + f'<path fill="{win}" d="{lit}"/>'


def penguin():
    return f'<ellipse cx="0" cy="-20" rx="13" ry="20" fill="{INK}"/><ellipse cx="0" cy="-17" rx="8.5" ry="15" fill="#fff"/><circle cx="0" cy="-38" r="9" fill="{INK}"/><path fill="#ff8a1f" d="M-3-37h6l-3 6zM-9 0h8l-4-4zM1 0h8L5-4z"/><circle cx="-3.5" cy="-40" r="1.6" fill="#fff"/><circle cx="3.5" cy="-40" r="1.6" fill="#fff"/>'


def boat(hull, sail, jib, shade='#e6e9f7'):
    return f'<path fill="{hull}" d="M-52-14h104L30 18h-60z"/><path fill="{sail}" d="M0-62L34-14H0z"/><path fill="{jib}" d="M-4-56V-14h-28z"/>'


# Shared pieces ------------------------------------------------------------------
def star(x, y, r):
    pts = 'L'.join(f'{(r if i % 2 == 0 else r*.42)*math.sin(i*math.pi/5):.1f} {-(r if i % 2 == 0 else r*.42)*math.cos(i*math.pi/5):.1f}' for i in range(10))
    return f'<path {S} transform="translate({x} {y}) rotate(12)" fill="#fff3b0" d="M{pts}z"/>'


def wheel():
    ray = lambda n, off, d, c: f'<g fill="{c}">' + ''.join(f'<path transform="rotate({i*22.5+off})" d="{d}"/>' for i in range(n)) + '</g>'
    sun = f'<g transform="translate(500 120)" {S}>' + ray(16, 0, 'M-15-70L0-112 15-70z', '#ff8a1f') + ray(16, 11, 'M-13-66L0-92 13-66z', '#ffb31a') + '<circle r="74" fill="#ffd93b"/><circle r="56" fill="#ffe680"/></g>'
    moon = f'<g transform="translate(500 880) rotate(180)" {S}><path fill="#fff6d0" d="M20-78A80 80 0 1 0 74 34 64 64 0 1 1 20-78z"/></g>'
    return svg(1000, 1000, sun + moon + ''.join(star(*p) for p in [(330, 850, 20), (255, 770, 13), (640, 900, 15), (730, 800, 22), (420, 950, 12), (800, 700, 13), (180, 690, 17)]), 0, 7, 6)


def clouds():
    def one(x, l, k):
        return f'<path stroke="{INK}" stroke-opacity=".4" stroke-width="1.5" d="M{x} 0V{l}"/>' + at(x, l, k, '<path fill="#fff" d="M-92 44a26 26 0 0 1 4-52 38 38 0 0 1 66-22 46 46 0 0 1 82 16 30 30 0 0 1 28 58z"/><path fill="#cfe8fa" d="M-92 44a26 26 0 0 1-22-18c30 10 160 12 218-6a30 30 0 0 1-16 24z"/>')
    return svg(1600, 330, one(150, 215, .62) + one(505, 70, .7) + one(1010, 54, .55) + one(1300, 190, .8) + one(1505, 80, .5), 0, 9, 6, .3)


def balloon():
    gore = ''.join(f'<path fill="{c}" d="M100 8C{100+a} 8 {100+a} 140 100 176C{100+b} 140 {100+b} 8 100 8z"/>' for a, b, c in [(-122, -74, '#e0301c'), (-74, -26, '#ffd93b'), (-26, 26, '#fff'), (26, 74, '#ffd93b'), (74, 122, '#e0301c')])
    return svg(200, 270, f'<g {S}>{gore}</g><path stroke="{INK}" stroke-width="2" d="M78 160l8 52M122 160l-8 52"/><path {S} fill="#b5651d" d="M80 210h40l-5 32H85z"/><path fill="#ffc21a" d="M78 208h44v9H78z"/>', 0, 7, 5)


def garland(colors):
    return svg(360, 54, f'<path fill="none" stroke="{INK}" stroke-width="2" d="M0 4Q180 30 360 4"/>' + ''.join(f'<path {S} fill="{c}" d="M{12+i*58} {8+[4, 11, 14, 14, 11, 4][i]}h46l-23 32z"/>' for i, c in enumerate(colors)), 0, 3, 2, .35)


def peaks(back, front, cap=None):
    b = f'<path {S} fill="{back}" d="M0 230C190 60 330 90 520 210S900 40 1090 140s330 10 510 90v190H0z"/><path {S} fill="{front}" d="M0 300L190 130 330 250 520 90 720 290 900 150 1080 300 1260 140 1420 270 1600 170V420H0z"/>'
    return svg(1600, 420, b + (f'<path fill="{cap}" d="M520 90l-46 39 26-4 18 16 20-18 26 14zM1260 140l-41 37 24-4 17 14 18-16 22 12zM190 130l-37 33 22-3 15 12 17-14 19 10z"/>' if cap else ''), 0, -7, 7, .4, True)


def mesas(back, front, band):
    return svg(1600, 420, f'<path {S} fill="{back}" d="M0 250h90l26-120h210l30 120h190l20-70h170l24 70h200l34-150h230l30 150h346v170H0z"/><path {S} fill="{front}" d="M0 330h250l30-140h180l34 140h420l26-90h150l28 90h180l24-170h130l28 170h120v90H0z"/><path fill="{band}" d="M272 226h196l5 20H268zM934 262h162l6 18H928zM1316 196h142l4 20h-149z"/>', 0, -7, 7, .4, True)


def skyline(back, front):
    def row(c, hs, w):
        x, d = 0, 'M0 420'
        for h in hs:
            d += f'V{420-h}h{w}'
        return f'<path {S} fill="{c}" d="{d}V420z"/>'
    return svg(1600, 420, row(back, [220, 290, 250, 340, 270, 230, 310, 380, 290, 240, 330, 260, 300, 360, 250, 280], 100) + row(front, [130, 190, 160, 230, 150, 210, 250, 140, 180, 270, 200, 150, 240, 170, 220, 160, 190, 260, 140, 200], 80), 0, -7, 7, .4, True)


def ground(color, things):
    # things: (x, y, scale, drawing), back to front
    return svg(1600, 320, f'<path {S} fill="{color}" d="M0 150C210 20 420 180 700 110s470-50 900 30V320H0z"/>' + ''.join(at(*t) for t in things), 0, -4, 4, .36, True)


def waves(a, b, c, riders):
    w = lambda y, col: f'<path {S} fill="{col}" d="M0 {y}' + 'q50-46 100 0' * 16 + 'V200H0z"/>'
    return svg(1600, 200, w(70, a) + ''.join(at(*r) for r in riders[:1]) + w(104, b) + ''.join(at(*r) for r in riders[1:]) + w(140, c), 0, -4, 4, .4, True)


def row(w, h, things):
    return svg(w, h, ''.join(at(*t) for t in things), 0, -2, 2, .4)


# Scenes ---------------------------------------------------------------------------
# where things stand on the ground, and on the ribbons
SPOTS_A = [(60, 140, .8), (130, 122, 1), (196, 118, .72), (610, 136, .8), (1010, 96, .7), (1290, 108, 1), (1360, 116, .75), (1500, 130, 1.05)]
SPOTS_B = [(270, 112, .8), (335, 120, 1), (405, 130, .8), (1100, 98, .85), (1175, 100, 1.05), (1435, 122, .8)]
VILLAGE = [(26, 92, .62), (74, 92, .72), (124, 92, .94), (170, 92, .78), (214, 92, .66)]
GROVE = [(22, 70, .5), (56, 70, .62), (92, 70, .46)]
fill = lambda spots, things: [(*s, things[i % len(things)]) for i, s in enumerate(spots)]


def scene(far, soil, tall, homes, sea, riders, flags, village=None, grove=None, more=()):
    v = village or [tall[0], homes[0], homes[1], tall[1 % len(tall)], homes[2 % len(homes)]]
    g = grove or [tall[0], tall[1 % len(tall)], tall[0]]
    return {'far': far, 'mid': ground(soil, list(more) + fill(SPOTS_A, tall) + fill(SPOTS_B, homes)), 'waves': waves(*sea, riders),
            'village': row(250, 96, fill(VILLAGE, v)), 'grove': row(120, 72, fill(GROVE, g)), 'garland': garland(flags)}


green, green2 = pine(), pine('#18a566', '#0c7a4b')
m1, m2, m3 = maple('#e8590c', '#b83f06'), maple('#f2b01e', '#cf8b0a'), maple('#c92a2a', '#971c1c')
w1, w2 = pine('#1f6f78', '#14525a', '#fff'), pine('#2f8f8a', '#1f6f6b', '#fff')
t = [tower('#ff8fab', '#e0607f', 118, 40), tower('#7cc6fe', '#4a9bd6', 92, 44), tower('#ffd166', '#dca63a', 134, 38, '#7a3fb0', True), tower('#b79cff', '#8a6bdb', 104, 42)]
SCENES = {
    'seaside': scene(peaks('#ff9ec4', '#e0301c', '#fff'), '#18a566', [green], [house('#2447d6'), house('#e0301c'), house('#c2246e'), house('#ff8a1f'), house('#2447d6'), house('#c2246e')],
                     ('#2447d6', '#3d68f0', '#1a35ad'), [(330, 66, 1, boat('#fff', '#e6e9f7', '#ffd93b')), (1390, 96, 1, boat('#e0301c', '#fff', '#ff9ec4'))],
                     ['#e0301c', '#ffd93b', '#2447d6', '#ff9ec4', '#18a566', '#ff8a1f'],
                     [green, house('#e0301c'), house('#ff8a1f', '#fff3d6'), green2, house('#c2246e')], [green, green2, green]),
    'autumn': scene(peaks('#f0a63c', '#a63d1c'), '#c7702a', [m1, m2, m3, green], [house('#6b2d1a', '#ffe8c7'), house('#1f6f78', '#fff3dc'), house('#8f2f14', '#ffe8c7')],
                    ('#1f7a8c', '#2f97a8', '#155a68'), [(330, 66, 1, boat('#8f2f14', '#fff3dc', '#f2b01e')), (1390, 96, 1, boat('#ffe8c7', '#e8590c', '#fff3dc'))],
                    ['#c92a2a', '#f2b01e', '#1f7a8c', '#e8590c', '#6b7f2a', '#8f2f14']),
    'winter': scene(peaks('#b9cdf0', '#5f86c4', '#fff'), '#f4f9ff', [w1, w2], [house('#c5324a', '#ffe9d6', snow='#fff'), house('#2f5fa8', '#fff3e6', snow='#fff'), house('#7a3f8f', '#ffe9d6', snow='#fff')],
                    ('#8fd0ea', '#b9e4f5', '#66b5d9'), [(330, 56, 1, penguin()), (1370, 90, 1, penguin()), (1410, 92, .8, penguin())],
                    ['#c5324a', '#ffffff', '#2f5fa8', '#8fd0ea', '#1f6f78', '#f2c14e']),
    'desert': scene(mesas('#f28c5a', '#c9462a', '#f0a070'), '#f0b050', [cactus(), cactus('#3fa66b', '#2a8050')], [adobe(), adobe('#ffe3bd', '#e8b87e'), adobe('#f2b98a', '#cf8a58')],
                    ('#e89a3c', '#f7c873', '#d67f2a'), [(330, 60, .8, cactus()), (1400, 92, .7, cactus('#3fa66b', '#2a8050'))],
                    ['#c9462a', '#2aa7a1', '#ffd166', '#ff5d8f', '#2f8f5b', '#f28c5a']),
    'city': scene(skyline('#c3b1f5', '#8c74d9'), '#4a3a8f', t, t[1:] + t[:1],
                  ('#1fa2b8', '#3cc0d3', '#157a8c'), [(330, 66, 1, boat('#ff8fab', '#fff', '#ffd166')), (1390, 96, 1, boat('#ffd166', '#fff', '#7cc6fe'))],
                  ['#ff8fab', '#ffd166', '#7cc6fe', '#b79cff', '#3cc0d3', '#ff9f5a'], t + t[:1], [t[1], t[2], t[0]],
                  fill([(20, 134, 1.2), (98, 118, 1.35), (165, 104, 1.1), (238, 98, 1.3), (372, 110, 1.35), (470, 128, 1.1), (545, 126, 1.3), (690, 112, 1.2), (765, 100, 1.35), (850, 92, 1.1), (930, 90, 1.3), (1055, 88, 1.35), (1140, 90, 1.2), (1235, 96, 1.3), (1325, 104, 1.15), (1400, 110, 1.35), (1560, 132, 1.2)], [tower('#8a74dc', '#7059c4', h, 46, '#c9bcf8') for h in (118, 92, 134, 104, 146)])),
}


def main(targets):
    src = open(os.path.join(HERE, 'theme.src.css')).read()
    parts = {'wheel': wheel(), 'clouds': clouds(), 'balloon': balloon(),
             'check': svg(20, 20, '<path fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" d="M4.5 10.5l4 4 7-8.5"/>')}
    for name, s in SCENES.items():
        parts['scene-' + name] = '\n'.join(f'  --pb-{k}: {v};' for k, v in s.items())
    out = re.sub(r'@@([\w-]+)@@', lambda m: parts[m[1]], src)
    for path in targets or [os.path.join(HERE, '..', 'theme.css')]:
        with open(path, 'w') as f:
            f.write(out)
    print(f'{len(out) // 1024} KB')


main(sys.argv[1:])
