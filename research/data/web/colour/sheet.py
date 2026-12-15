import sys
from PIL import Image, ImageDraw
out=sys.argv[1]; ps=sys.argv[2:]
S=Image.new('RGB',(1440,900),(128,128,128)); d=ImageDraw.Draw(S)
for i,p in enumerate(ps[:4]):
    im=Image.open(p).convert('RGB').resize((716,448)); x=(i%2)*722; y=(i//2)*452; S.paste(im,(x,y)); d.text((x+4,y+4),p.split('/')[-1],fill=(255,0,255))
S.save(out)
