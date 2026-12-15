import sys,json,numpy as np
from PIL import Image
from sklearn.cluster import KMeans
from scipy.ndimage import uniform_filter
def srgb2lin(c):
    c=c/255.0; return np.where(c<=0.04045,c/12.92,((c+0.055)/1.055)**2.4)
def oklab(rgb):
    l=srgb2lin(rgb); r,g,b=l[...,0],l[...,1],l[...,2]
    L=0.4122214708*r+0.5363325363*g+0.0514459929*b; M=0.2119034982*r+0.6806995451*g+0.1073969566*b; S=0.0883024619*r+0.2817188376*g+0.6299787005*b
    L,M,S=np.cbrt(L),np.cbrt(M),np.cbrt(S)
    return np.stack([0.2104542553*L+0.7936177850*M-0.0040720468*S,1.9779984951*L-2.4285922050*M+0.4505937099*S,0.0259040371*L+0.7827717662*M-0.8086757660*S],-1)
def measure(path, crop=None):
    im=Image.open(path).convert('RGB')
    if crop: im=im.crop(crop)
    im=im.resize((im.width//2,im.height//2),Image.BILINEAR)
    a=np.asarray(im).astype(float); lab=oklab(a); H,W=lab.shape[:2]; X=lab.reshape(-1,3)
    rng=np.random.default_rng(0); idx=rng.choice(len(X),min(40000,len(X)),replace=False)
    km=KMeans(8,n_init=3,random_state=0).fit(X[idx]); lbl=km.predict(X); cen=km.cluster_centers_
    # merge
    groups=list(range(8))
    def find(i):
        while groups[i]!=i: i=groups[i]
        return i
    for i in range(8):
        for j in range(i+1,8):
            if np.linalg.norm(cen[i]-cen[j])<0.045: groups[find(j)]=find(i)
    g=np.array([find(i) for i in range(8)])[lbl]
    pal=[]
    for k in np.unique(g):
        m=g==k; c=X[m].mean(0); rgbm=a.reshape(-1,3)[m].mean(0)
        C=float(np.hypot(c[1],c[2])); h=float(np.degrees(np.arctan2(c[2],c[1]))%360)
        pal.append(dict(k=int(k),hex='#%02X%02X%02X'%tuple(int(round(v)) for v in rgbm),share=round(100*m.mean(),1),L=round(float(c[0]),3),C=round(C,3),h=round(h),Lsd=round(float(X[m,0].std()),3)))
    pal.sort(key=lambda p:-p['share'])
    ratios=[round(pal[i+1]['share']/pal[i]['share'],2) for i in range(len(pal)-1)]
    Lc=lab[...,0]; Cc=np.hypot(lab[...,1],lab[...,2])
    ground=pal[0]; second=pal[1] if len(pal)>1 else None
    big=[p for p in pal if p['share']>=1]
    textc=max(big,key=lambda p:abs(p['L']-ground['L']))
    acc=[p for p in pal if p['share']>=0.3]; strong=max(acc,key=lambda p:p['C'])
    chrom=sorted([p for p in pal if p['C']>0.04],key=lambda p:p['h']); fams=[]
    for p in chrom:
        if fams and min(abs(p['h']-q['h']) for q in fams[-1])<=35: fams[-1].append(p)
        else: fams.append([p])
    if len(fams)>1 and (fams[0][0]['h']+360-fams[-1][-1]['h'])<=35: fams[0]+=fams.pop()
    neut=[p['h'] for p in pal if 0.005<p['C']<=0.04 and p['share']>=1]
    # local variation of L inside ground field
    gm=(g==ground['k']).reshape(H,W)
    mu=uniform_filter(Lc,7); sd=np.sqrt(np.maximum(uniform_filter(Lc**2,7)-mu**2,0))
    var_ground=float(np.median(sd[gm])) if gm.any() else None
    return dict(palette=pal,ratios=ratios,n_above_half=int(sum(p['share']>=0.5 for p in pal)),
      ground=dict(hex=ground['hex'],share=ground['share'],L=ground['L'],C=ground['C'],h=ground['h']),
      dL_top2=round(abs(ground['L']-second['L']),3) if second else None,
      dL_text_ground=round(abs(textc['L']-ground['L']),3),
      strongest=dict(hex=strong['hex'],C=strong['C'],share=strong['share'],h=strong['h']),
      hue_families=len(fams),neutral_hues=neut,
      mean_C=round(float(Cc.mean()),3),share_C012=round(100*float((Cc>=0.12).mean()),1),
      Lp5=round(float(np.percentile(Lc,5)),2),Lp95=round(float(np.percentile(Lc,95)),2),
      pure_white=round(100*float((Lc>0.995).mean()),1),pure_black=round(100*float((Lc<0.06).mean()),1),
      ground_local_Lsd=round(var_ground,4) if var_ground is not None else None)
if __name__=='__main__':
    out={}
    for p in sys.argv[1:]:
        try: out[p]=measure(p)
        except Exception as e: out[p]=str(e)
    print(json.dumps(out,default=float))
