"""Clean strips for the lab page: each plate's colours gathered into a few named groups, with the share of each.
Groups are sorted by a rule on lightness L, strength C and hue H of each pixel (first rule that fits wins)."""
import json, numpy as np
from measure import load, hexof
from plates_def import PLATES
PD = {p['id']: p for p in PLATES}

def hue(H, a, b):
    return ((H >= a) & (H < b)) if a < b else ((H >= a) | (H < b))

RULES = {
 'kimono': [('black', lambda L, C, H: (L < .36) & (C < .1)), ('off-white and pink', lambda L, C, H: (L >= .66) | ((C < .1) & (L >= .5))), ('red', lambda L, C, H: C >= 0)],
 'inca': [('yellow', lambda L, C, H: hue(H, 36, 115) & (C > .08) & (L > .62)), ('red', lambda L, C, H: hue(H, 350, 48) & (C > .09)), ('blue', lambda L, C, H: C >= 0)],
 'matisse-cafe': [('black', lambda L, C, H: L < .47), ('ochre', lambda L, C, H: hue(H, 40, 112) & (C > .055)), ('white', lambda L, C, H: (L > .8) & (C < .055)), ('green', lambda L, C, H: C >= 0)],
 'timur': [('bright blue', lambda L, C, H: hue(H, 215, 290) & (C > .08)), ('red', lambda L, C, H: hue(H, 10, 48) & (C > .1) & (L > .45)), ('yellow orange', lambda L, C, H: hue(H, 48, 100) & (C > .09)),
           ('dark', lambda L, C, H: L < .5), ('grey of the horse', lambda L, C, H: (C < .05) & (L < .74)), ('pale yellow-brown', lambda L, C, H: C >= 0)],
 'stgall': [('bare parchment', lambda L, C, H: (L > .86) & (C < .03)), ('dark', lambda L, C, H: (L < .45) & (C < .08)), ('red', lambda L, C, H: (C > .08) & hue(H, 5, 50)), ('pale', lambda L, C, H: C >= 0)],
 'mountains': [('blue', lambda L, C, H: hue(H, 215, 300) & (C > .06)), ('dark', lambda L, C, H: L < .42), ('orange', lambda L, C, H: hue(H, 30, 95) & (C > .085) & (L > .55)), ('brown', lambda L, C, H: L < .74), ('cream', lambda L, C, H: C >= 0)],
 'shahnama': [('dark', lambda L, C, H: L < .5), ('pale blue', lambda L, C, H: hue(H, 200, 300) & (C > .022)), ('tan', lambda L, C, H: L < .78), ('cream', lambda L, C, H: C >= 0)],
 'isfahan-tile': [('turquoise', lambda L, C, H: hue(H, 185, 260) & (C > .06) & (L > .5)), ('black', lambda L, C, H: (L < .36) & (C < .06)), ('dark green', lambda L, C, H: hue(H, 110, 215) & (L < .62)), ('orange', lambda L, C, H: hue(H, 25, 100) & (C > .1) & (L > .6)), ('brown and buff', lambda L, C, H: C >= 0)],
 'konya-tile': [('black', lambda L, C, H: (L < .3) & (C < .05)), ('pale joints', lambda L, C, H: (L > .62) & hue(H, 20, 140)), ('dark blue', lambda L, C, H: hue(H, 230, 330) & (L < .5)), ('pale blue', lambda L, C, H: hue(H, 230, 330)), ('brown', lambda L, C, H: C >= 0)],
 'ushak': [('dark', lambda L, C, H: L < .42), ('cream and apricot', lambda L, C, H: L > .77), ('red', lambda L, C, H: C >= 0)],
 'lady': [('dark', lambda L, C, H: L < .42), ('red', lambda L, C, H: hue(H, 10, 46) & (C > .1) & (L < .68)), ('violet grey and white', lambda L, C, H: (C < .06) & (L > .6)), ('gold', lambda L, C, H: C >= 0)],
 'keyhole': [('dark', lambda L, C, H: (L < .45)), ('blue grey', lambda L, C, H: (C < .045) | hue(H, 180, 340)), ('pale', lambda L, C, H: L > .76), ('red', lambda L, C, H: C >= 0)],
 'meshed-tile': [('black', lambda L, C, H: (L < .31) & (C < .05)), ('white', lambda L, C, H: (L > .8) & (C < .06)), ('yellow and orange', lambda L, C, H: hue(H, 25, 110) & (C > .07) & (L > .5)), ('deep purple and blue', lambda L, C, H: hue(H, 240, 335)), ('rest', lambda L, C, H: C >= 0)],
}
CROP = {'matisse-cafe': [.055, .065, .945, .935]}   # inside Matisse's painted frame
out = {}
for pid, rules in RULES.items():
    p = PD[pid]
    px, lab, keep = load(p['book'], p['page'], p['box'], p.get('mode', 'rect'), crop=CROP.get(pid, p.get('crop')))
    X = lab[keep]; L = X[:, 0]; C = np.hypot(X[:, 1], X[:, 2]); H = (np.degrees(np.arctan2(X[:, 2], X[:, 1])) + 360) % 360
    left = np.ones(len(X), bool); groups = []
    for nm, f in rules:
        m = left & f(L, C, H); left &= ~m
        if m.sum():
            c = X[m].mean(0); groups.append(dict(name=nm, share=round(float(m.mean() * 100), 1), hex=hexof(c), L=round(float(c[0]), 2), C=round(float(np.hypot(c[1], c[2])), 3)))
    groups.sort(key=lambda g: -g['share'])
    out[pid] = dict(title=p['title'], where=p['where'], said=p.get('said'), groups=groups)
    print(f"{pid:13s}", '  '.join(f"{g['name']} {g['share']:.0f} {g['hex']}" for g in groups))
json.dump(out, open('strips.json', 'w'), indent=1)
