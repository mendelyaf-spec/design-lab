"""Find the picture boxes on each rendered page. Writes boxes.json and a numbered overview per page set.
Usage: python3 detect.py b4   (reads b4/p-*.png)"""
import sys, json, glob, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

def lin(c):
    c = c / 255.0
    return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)

def oklab(rgb_lin):
    r, g, b = rgb_lin[..., 0], rgb_lin[..., 1], rgb_lin[..., 2]
    l = np.cbrt(.4122214708 * r + .5363325363 * g + .0514459929 * b)
    m = np.cbrt(.2119034982 * r + .6806995451 * g + .1073969566 * b)
    s = np.cbrt(.0883024619 * r + .2817188376 * g + .6299787005 * b)
    return np.stack([.2104542553 * l + .793617785 * m - .0040720468 * s,
                     1.9779984951 * l - 2.428592205 * m + .4505937099 * s,
                     .0259040371 * l + .7827717662 * m - .808675766 * s], -1)

def paper_of(a):
    """Paper colour: median of the bright, low-colour pixels of the page."""
    lab = oklab(lin(a.astype(np.float64)))
    L, C = lab[..., 0], np.hypot(lab[..., 1], lab[..., 2])
    m = (L >= np.percentile(L, 60)) & (C < .03)
    if m.sum() < 1000: m = L >= np.percentile(L, 80)
    return np.median(a[m], axis=0)

def boxes_of(a, paper):
    lab = oklab(lin(a.astype(np.float64))); pl = oklab(lin(paper.astype(np.float64)))
    d = np.sqrt(((lab - pl) ** 2).sum(-1))
    L = lab[..., 0]; C = np.hypot(lab[..., 1], lab[..., 2])
    # picture pixels: clearly coloured, or mid-tone (text is thin and near black, pictures are broad)
    m = (d > .05)
    # remove thin things (text): opening with a box about 9 px
    m2 = ndi.binary_opening(m, structure=np.ones((9, 9)))
    m2 = ndi.binary_closing(m2, structure=np.ones((25, 25)))
    m2 = ndi.binary_fill_holes(m2)
    lab_im, n = ndi.label(m2)
    out = []
    H, W = m.shape
    for i, sl in enumerate(ndi.find_objects(lab_im), 1):
        if sl is None: continue
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        area = (lab_im[sl] == i).sum()
        if area < .012 * H * W: continue
        fill = area / ((y1 - y0) * (x1 - x0))
        out.append(dict(x0=int(x0), y0=int(y0), x1=int(x1), y1=int(y1), fill=round(float(fill), 2), share=round(float(area / (H * W)), 3)))
    out.sort(key=lambda b: (b['y0'], b['x0']))
    return out

if __name__ == '__main__':
    book = sys.argv[1]
    res = {}
    files = sorted(glob.glob(f'{book}/p-*.png'))
    thumbs = []
    for f in files:
        n = int(os.path.basename(f)[2:5])
        a = np.asarray(Image.open(f).convert('RGB'))
        paper = paper_of(a)
        bx = boxes_of(a, paper)
        res[n] = dict(paper=[int(v) for v in paper], size=[a.shape[1], a.shape[0]], boxes=bx)
        if bx:
            im = Image.fromarray(a).copy(); d = ImageDraw.Draw(im)
            for j, b in enumerate(bx):
                d.rectangle([b['x0'], b['y0'], b['x1'], b['y1']], outline=(255, 0, 255), width=5)
                d.text((b['x0'] + 8, b['y0'] + 8), f"{n}.{j}", fill=(255, 0, 255))
            thumbs.append((n, im))
    json.dump(res, open(f'{book}-boxes.json', 'w'), indent=0)
    print(book, 'pages with pictures:', len(thumbs), 'boxes:', sum(len(v['boxes']) for v in res.values()))
    for n, v in res.items():
        if v['boxes']:
            print(n, v['paper'], ' '.join(f"[{j}: {b['x0']},{b['y0']},{b['x1']},{b['y1']} fill {b['fill']}]" for j, b in enumerate(v['boxes'])))
