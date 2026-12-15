"""What the plates have in common. Reads the same crops as measure.py and plates.json, writes summary.json."""
import json, numpy as np
from measure import load, lch, hexof, HUES, hue_name, oklab, lin
from plates_def import PLATES

P = json.load(open('plates.json'))
FAM = [n for n, _, _ in HUES]
def fam_of(H):
    H = np.where(H < 5, H + 360, H)
    out = np.full(H.shape, len(FAM) - 1)
    for i, (n, a, b) in enumerate(HUES): out[(H >= a) & (H < b)] = i
    return out

rows = {}; hue_acc = {f: [] for f in FAM}
for p in PLATES:
    if p['book'] != 'b4': continue          # the counts on the colour page are from Book 4's chapter only
    px, lab, keep = load(p['book'], p['page'], p['box'], p.get('mode', 'rect'), crop=p.get('crop'))
    X = lab[keep]; L = X[:, 0]; C = np.hypot(X[:, 1], X[:, 2]); H = (np.degrees(np.arctan2(X[:, 2], X[:, 1])) + 360) % 360
    chrom = C > .07
    fi = fam_of(H)
    fam_share = {f: float(((fi == i) & chrom).mean() * 100) for i, f in enumerate(FAM)}
    fams = sorted([(v, f) for f, v in fam_share.items() if v >= 4], reverse=True)
    cols = P[p['id']]['colours']; sh = [c['share'] for c in cols]
    rest = sh[1:7]
    big = cols[0]
    small = [c for c in cols if c['share'] < 12]
    strongest = max(cols, key=lambda c: c['C'])
    r = dict(title=p['title'], where=p['where'], light=p.get('light', True),
             dark=float((L < .45).mean() * 100), lightsh=float((L > .8).mean() * 100), strong=float((C > .12).mean() * 100), quiet=float((C < .05).mean() * 100),
             L5=float(np.percentile(L, 5)), L95=float(np.percentile(L, 95)),
             top=sh[0], second=sh[1] if len(sh) > 1 else 0, third=sh[2] if len(sh) > 2 else 0,
             tie=(rest[0] / rest[-1]) if len(rest) > 1 and rest[-1] > 0 else None, n_rest=len(rest),
             fams=[f for v, f in fams], nfam=len(fams), chrom=float(chrom.mean() * 100),
             big_quiet=big['C'] < .06, big_strong=big['C'] > .12, strongest_share=strongest['share'], strongest_small=strongest['share'] < 15)
    rows[p['id']] = r
    if p.get('light', True):
        for i, f in enumerate(FAM):
            m = (fi == i) & chrom
            if m.mean() >= .03:
                hue_acc[f].append(dict(id=p['id'], share=float(m.mean() * 100), L=float(np.median(L[m])), C=float(np.median(C[m])), H=float(np.degrees(np.arctan2(np.sin(np.radians(H[m])).mean(), np.cos(np.radians(H[m])).mean())) % 360),
                                       L25=float(np.percentile(L[m], 25)), L75=float(np.percentile(L[m], 75)), C90=float(np.percentile(C[m], 90))))

good = [r for r in rows.values() if r['light']]
def q(key, f=lambda r: True):
    v = np.array([r[key] for r in good if f(r) and r[key] is not None], dtype=float)
    return [round(float(x), 1) for x in np.percentile(v, [10, 25, 50, 75, 90])] if len(v) else None
print('plates with inner light:', len(good))
for k in ('dark', 'lightsh', 'strong', 'quiet', 'top', 'second', 'third', 'tie', 'nfam', 'chrom'):
    print(f'{k:8s} p10 p25 p50 p75 p90 =', q(k))
print('L5 ', q('L5'), ' L95', q('L95'))
print('largest colour is quiet in', sum(r['big_quiet'] for r in good), 'of', len(good), '; strong in', sum(r['big_strong'] for r in good))
print('strongest colour takes under 15% in', sum(r['strongest_small'] for r in good), 'of', len(good))
print('min dark share:', sorted((round(r['dark'], 1), k) for k, r in rows.items() if r['light'])[:8])
print('tie (2nd..7th largest/smallest) smallest values:', sorted((round(r['tie'], 1), k) for k, r in rows.items() if r['light'] and r['tie'])[:8])
print('families per plate:', {n: sum(1 for r in good if r['nfam'] == n) for n in range(0, 8)})
print()
hues = {}
for f in FAM:
    a = hue_acc[f]
    if not a: continue
    Ls = np.array([x['L'] for x in a]); Cs = np.array([x['C'] for x in a]); Hs = np.array([x['H'] for x in a]); C9 = np.array([x['C90'] for x in a])
    Hm = float(np.degrees(np.arctan2(np.sin(np.radians(Hs)).mean(), np.cos(np.radians(Hs)).mean())) % 360)
    hues[f] = dict(n=len(a), L=[round(float(x), 3) for x in np.percentile(Ls, [25, 50, 75])], C=[round(float(x), 3) for x in np.percentile(Cs, [25, 50, 75])], C90=round(float(np.median(C9)), 3), H=round(Hm),
                   share=round(float(np.median([x['share'] for x in a])), 1))
    lab = np.array([hues[f]['L'][1], hues[f]['C'][1] * np.cos(np.radians(Hm)), hues[f]['C'][1] * np.sin(np.radians(Hm))])
    hues[f]['hex'] = hexof(lab)
    print(f"{f:7s} in {len(a):2d} plates  L {hues[f]['L']}  C {hues[f]['C']}  C90 {hues[f]['C90']}  H {hues[f]['H']:3d}  median share {hues[f]['share']}  {hues[f]['hex']}")
json.dump(dict(rows=rows, hues=hues, hue_acc=hue_acc), open('summary.json', 'w'), indent=1)
