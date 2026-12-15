"""Measure the colour plates: colours, how much of each, tone, strength.
Colours are read relative to the page's own paper (paper = white), in OKLab / OKLCH.
Writes plates.json and, for checking by eye, study/<id>.png (thumbnail + measured strip). The thumbnails are for checking only."""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from sklearn.cluster import KMeans

def lin(c):
    c = np.asarray(c, dtype=np.float64) / 255.0
    return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def gam(v):
    v = np.clip(v, 0, 1)
    return np.where(v <= .0031308, 12.92 * v, 1.055 * np.power(v, 1 / 2.4) - .055)
def oklab(rl):
    r, g, b = rl[..., 0], rl[..., 1], rl[..., 2]
    l = np.cbrt(.4122214708 * r + .5363325363 * g + .0514459929 * b)
    m = np.cbrt(.2119034982 * r + .6806995451 * g + .1073969566 * b)
    s = np.cbrt(.0883024619 * r + .2817188376 * g + .6299787005 * b)
    return np.stack([.2104542553 * l + .793617785 * m - .0040720468 * s,
                     1.9779984951 * l - 2.428592205 * m + .4505937099 * s,
                     .0259040371 * l + .7827717662 * m - .808675766 * s], -1)
def oklab_to_lin(lab):
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    l = (L + .3963377774 * a + .2158037573 * b) ** 3
    m = (L - .1055613458 * a - .0638541728 * b) ** 3
    s = (L - .0894841775 * a - 1.291485548 * b) ** 3
    return np.stack([4.0767416621 * l - 3.3077115913 * m + .2309699292 * s,
                     -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s,
                     -.0041960863 * l - .7034186147 * m + 1.707614701 * s], -1)
def hexof(lab):
    v = (gam(oklab_to_lin(np.asarray(lab))) * 255).round().astype(int)
    return '#%02x%02x%02x' % tuple(int(x) for x in v)
def lch(lab):
    return float(lab[0]), float(np.hypot(lab[1], lab[2])), float((np.degrees(np.arctan2(lab[2], lab[1])) + 360) % 360)

HUES = [('red', 5, 45), ('orange', 45, 72), ('yellow', 72, 112), ('green', 112, 170), ('teal', 170, 220), ('blue', 220, 280), ('purple', 280, 335), ('pink', 335, 365)]
def hue_name(h):
    if h < 5: h += 360
    for n, a, b in HUES:
        if a <= h < b: return n
    return 'pink'
def name(L, C, H):
    if C < .025:
        return 'white' if L > .9 else 'black' if L < .3 else 'pale grey' if L > .72 else 'dark grey' if L < .45 else 'grey'
    hn = hue_name(H)
    if C < .06:
        base = {'red': 'brown', 'orange': 'brown', 'yellow': 'buff', 'green': 'grey green', 'teal': 'grey teal', 'blue': 'grey blue', 'purple': 'grey violet', 'pink': 'grey rose'}[hn]
        if hn in ('red', 'orange') and L > .7: base = 'cream' if L > .85 else 'tan'
        if hn == 'yellow' and L > .85: base = 'cream'
        return ('pale ' if L > .8 and base not in ('cream',) else 'dark ' if L < .42 else '') + base
    if hn in ('orange', 'red') and L < .5 and C < .11: return 'dark brown' if L < .38 else 'brown'
    if hn == 'yellow' and L < .62: return 'olive' if C < .1 else 'ochre'
    if hn == 'yellow' and L < .8 and C < .12: return 'ochre'
    return ('pale ' if L > .82 else 'deep ' if L < .45 else '') + hn

def load(book, page, box, mode, inset=8, crop=None):
    a = np.asarray(Image.open(f'{book}/p-{page}.png').convert('RGB'))
    meta = BOXES[book][str(page)]
    paper = np.array(meta['paper'], dtype=np.float64)
    b = meta['boxes'][box]
    x0, y0, x1, y1 = b['x0'] + inset, b['y0'] + inset, b['x1'] - inset, b['y1'] - inset
    if crop:  # fractions of the box: left, top, right, bottom
        w, h = x1 - x0, y1 - y0
        x0, y0, x1, y1 = int(x0 + crop[0] * w), int(y0 + crop[1] * h), int(x0 + crop[2] * w), int(y0 + crop[3] * h)
    px = a[y0:y1, x0:x1].astype(np.float64)
    rl = np.clip(lin(px) / lin(paper), 0, 1)          # paper = white
    lab = oklab(rl)
    keep = np.ones(lab.shape[:2], bool)
    if mode == 'cut':                                 # an object photographed on the page: drop the page around it
        near = (lab[..., 0] > .93) & (np.hypot(lab[..., 1], lab[..., 2]) < .03)
        lbl, n = ndi.label(near)
        edge = set(np.unique(np.concatenate([lbl[0], lbl[-1], lbl[:, 0], lbl[:, -1]]))) - {0}
        keep = ~np.isin(lbl, list(edge))
        keep = ndi.binary_erosion(keep, iterations=2)
    return px, lab, keep

def dist(a, b):
    """How different two colours look for the purpose of naming them: hue counts fully, lightness a little less."""
    ca, cb = np.hypot(a[1], a[2]), np.hypot(b[1], b[2])
    dl = (a[0] - b[0]) * (.9 if max(ca, cb) < .04 else .62)
    return float(np.sqrt(dl * dl + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2))

def clusters(lab, keep, k=16, merge=.075, seed=3):
    P = lab[keep]
    rng = np.random.default_rng(seed)
    S = P[rng.choice(len(P), size=min(len(P), 60000), replace=False)]
    km = KMeans(n_clusters=k, n_init=4, random_state=seed).fit(S)
    lab_all = km.predict(P)
    cen = [km.cluster_centers_[i] for i in range(k)]
    cnt = [float((lab_all == i).sum()) for i in range(k)]
    cen = [c for c, n in zip(cen, cnt) if n > 0]; cnt = [n for n in cnt if n > 0]
    while len(cen) > 2:
        best = None
        for i in range(len(cen)):
            for j in range(i + 1, len(cen)):
                d = dist(cen[i], cen[j])
                if best is None or d < best[0]: best = (d, i, j)
        if best[0] > merge: break
        _, i, j = best
        cen[i] = (cen[i] * cnt[i] + cen[j] * cnt[j]) / (cnt[i] + cnt[j]); cnt[i] += cnt[j]; del cen[j]; del cnt[j]
    tot = sum(cnt)
    out = sorted(([n / tot * 100, c] for n, c in zip(cnt, cen)), key=lambda t: -t[0])
    return out

def stats(lab, keep):
    P = lab[keep]; L = P[:, 0]; C = np.hypot(P[:, 1], P[:, 2])
    return dict(L5=round(float(np.percentile(L, 5)), 3), L50=round(float(np.percentile(L, 50)), 3), L95=round(float(np.percentile(L, 95)), 3),
                Cmean=round(float(C.mean()), 3), C50=round(float(np.percentile(C, 50)), 3), C90=round(float(np.percentile(C, 90)), 3), C99=round(float(np.percentile(C, 99)), 3),
                strong=round(float((C > .12).mean() * 100), 1), quiet=round(float((C < .05).mean() * 100), 1), dark=round(float((L < .45).mean() * 100), 1), light=round(float((L > .8).mean() * 100), 1))

def overall(px, keep, paper):
    rl = np.clip(lin(px[keep]) / lin(paper), 0, 1).mean(0)
    v = (gam(rl) * 255).round().astype(int)
    return '#%02x%02x%02x' % tuple(int(x) for x in v)

def study(pid, px, keep, pal, title, out='study'):
    os.makedirs(out, exist_ok=True)
    h, w = px.shape[:2]; s = 420 / max(h, w)
    th = Image.fromarray(px.astype(np.uint8)).resize((max(1, int(w * s)), max(1, int(h * s))), Image.LANCZOS)
    W = 980; im = Image.new('RGB', (W, 470), (245, 243, 238)); im.paste(th, (10, 40)); d = ImageDraw.Draw(im)
    d.text((10, 10), title, fill=(0, 0, 0))
    x = 450; bw = W - x - 10; cur = x
    for sh, c in pal:
        ww = max(2, int(bw * sh / 100)); d.rectangle([cur, 40, cur + ww, 110], fill=hexof(c)); cur += ww
    y = 124
    for sh, c in pal[:16]:
        L, C, H = lch(c)
        d.rectangle([x, y, x + 34, y + 17], fill=hexof(c)); d.text((x + 42, y + 3), f"{sh:5.1f}%  {hexof(c)}  L{L:.2f} C{C:.3f} H{H:3.0f}  {name(L, C, H)}", fill=(0, 0, 0)); y += 21
    im.save(f'{out}/{pid}.png')

BOXES = {b: json.load(open(f'{b}-boxes.json')) for b in ('b4', 'b3') if os.path.exists(f'{b}-boxes.json')}

if __name__ == '__main__':
    from plates_def import PLATES
    only = set(sys.argv[1:])
    res = {}
    if os.path.exists('plates.json') and only: res = json.load(open('plates.json'))
    for p in PLATES:
        if only and p['id'] not in only: continue
        px, lab, keep = load(p['book'], p['page'], p['box'], p.get('mode', 'rect'), crop=p.get('crop'))
        pal = clusters(lab, keep, k=p.get('k', 16), merge=p.get('merge', .075))
        st = stats(lab, keep)
        paper = np.array(BOXES[p['book']][str(p['page'])]['paper'], dtype=np.float64)
        ov = overall(px, keep, paper)
        cols = []
        for sh, c in pal:
            L, C, H = lch(c); cols.append(dict(share=round(sh, 1), hex=hexof(c), L=round(L, 3), C=round(C, 3), H=round(H), name=name(L, C, H)))
        res[p['id']] = dict(title=p['title'], where=p['where'], light=p.get('light', True), said=p.get('said'), colours=cols, stats=st, overall=ov)
        study(p['id'], px, keep, pal, f"{p['id']}  {p['title']}  ({p['where']})")
        top = '  '.join(f"{c['share']:.0f} {c['name']}" for c in cols[:8])
        print(f"{p['id']:14s} L {st['L5']:.2f}-{st['L50']:.2f}-{st['L95']:.2f}  C mean {st['Cmean']:.3f} p90 {st['C90']:.3f}  strong {st['strong']:4.1f}%  quiet {st['quiet']:4.1f}%  | {top}")
    json.dump(res, open('plates.json', 'w'), indent=1)
