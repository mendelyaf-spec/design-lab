import json,sys
sys.path.insert(0,'/tmp/claude-0/s/649138669794/scratchpad/web/colour')
from measure import measure
W='/tmp/claude-0/s/649138669794/scratchpad/web'; X=W+'/colour/shots/'; S=W+'/shots/'
J=[ # key, path, crop
('rijks/home',S+'rijks-home-desk-first.png',None),('rijks/object-info',X+'rijks-inner2.png',None),
('pentagram/archive',X+'pentagram-archive-first2.png',None),('pentagram/item',X+'pentagram-archive-inner2.png',None),
('imaginarium/app',X+'imaginarium-app.png',(0,0,1440,660)),('imaginarium/ng-page',X+'imaginarium-inner.png',None),
('oculi/home',X+'oculimundi-first.png',None),('oculi/people',X+'oculimundi-inner.png',None),('oculi/collections',X+'oculimundi-item.png',None),
('hov/home',X+'bookofhov-first.png',None),('hov/artifact',X+'bookofhov-inner.png',None),
('mouthful/title',X+'mouthful-first2.png',None),('mouthful/ack',X+'mouthful-inner.png',None),
('gfonts/home',X+'googlefonts-first.png',None),('gfonts/specimen',X+'googlefonts-inner.png',None),
('spotify/home',X+'spotify-first.png',None),('spotify/album',X+'spotify-inner.png',None),
('nordiska/home',X+'nordiska-first2.png',None),('nordiska/admission',X+'nordiska-inner.png',None),('nordiska/exhibitions',X+'nordiska-exh.png',None),
('lando/home',X+'lando-first.png',None),('lando/terms',X+'lando-inner.png',None),
('dropbox/home',X+'dropbox-first.png',None),
('police/home',X+'policescorecard-first.png',None),('police/dept',X+'policescorecard-inner.png',None),
('smk/home',X+'smk-first.png',None),('smk/artwork',X+'smk-inner.png',None),
('historias/intro',W+'/historias.png',None),
('inkswitch/home',S+'inkswitch-home-desk-first.png',None),('inkswitch/essay',S+'inkswitch-essay-desk-first.png',None),
('pdr/home',S+'pdr-home-desk-first.png',None),('pdr/essay',S+'pdr-essay-desk-first.png',None),
('stripe/home',S+'stripepress-home-desk-first.png',None),('stripe/book',S+'stripepress-book-desk-first.png',None),
('pudding/home',S+'pudding-home-desk-first.png',None),('pudding/story',S+'pudding-story-desk-first.png',None),
('lab-bound/first',X+'lab-bound-first.png',(0,36,1440,900)),('lab-bound/layers',X+'lab-bound-inner.png',(0,36,1440,900)),
('lab-tallit/first',X+'lab-tallit-first.png',(0,36,1440,900)),('lab-tallit/layers',X+'lab-tallit-inner.png',(0,36,1440,900)),
('lab-paper/first',X+'lab-paper-first.png',(0,36,1440,900)),('lab-paper/layers',X+'lab-paper-inner.png',(0,36,1440,900)),
]
out={}
for k,p,c in J:
    try: r=measure(p,c); r['shot']=p; r['crop']=c; out[k]=r
    except Exception as e: out[k]={'error':str(e),'shot':p}
json.dump(out,open(W+'/colour/measures.json','w'),indent=1,default=float)
for k,r in out.items():
    if 'error' in r: print(k,'ERR',r['error']); continue
    pal=' '.join(f"{p['hex']}:{p['share']}(L{p['L']:.2f},C{p['C']:.3f},h{p['h']})" for p in r['palette'][:6])
    print(f"{k:22s} dLtop2={r['dL_top2']} dLtext={r['dL_text_ground']} strong={r['strongest']['hex']} C{r['strongest']['C']} {r['strongest']['share']}% fam={r['hue_families']} meanC={r['mean_C']} C12={r['share_C012']} L5-95={r['Lp5']}-{r['Lp95']} white={r['pure_white']} black={r['pure_black']} gsd={r['ground_local_Lsd']} neut={r['neutral_hues']}\n   {pal}")
