import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS="""()=>{const W=__wt;const c={};const inc=k=>c[k]=(c[k]||0)+1;
 for(let i=0;i<40;i++){const a=1+(i%11),b0=1+((i*3+5)%11),b=b0===a?(a%11)+1:b0;const M=W.newMatch(1+(i%2),a,b,{lvl:2});
  for(let g=0;g<20;g++){W.aiPlan(M,'P',2);W.aiPlan(M,'E',2);
   for(const u of M.units)if(u.alive){const k=(u.main||'-')+'|'+(u.sub||'-');if(u.main&&u.main===u.sub)inc('dual:'+u.main);if(u.main==='lead'||u.sub==='lead')inc('set:lead');if(u.main==='star'||u.sub==='star')inc('set:star');if(u.main==='cham'||u.sub==='cham')inc('set:cham');}
   while(M.tick<15&&W.anyAction(M)){for(const e of W.stepTick(M)){
     if(e.k==='gh')inc('gh-jump');if(e.k==='wire')inc('WIRE');if(e.k==='mv'&&M.units.find(x=>x.uid===e.uid).chase)inc('chase-move');if(e.k==='atk'&&e.stealth)inc('STEALTH');if(e.k==='atk'&&e.learn)inc('LEARN');if(e.k==='atk'&&e.vital)inc('VITAL');
     if(e.k==='note')inc('note');
     if(e.k==='atk'&&!e.splash){inc('atk:'+e.n);if(e.fa)inc('FA');if(e.r==='lead')inc('leadHit');if(e.star)inc('starMark');if(e.link)inc('link:'+e.link);}
   }}
   if(W.endTurn(M))break;}}
 return c;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']);pg=b.new_page()
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    r=pg.evaluate(JS)
    for k,v in sorted(r.items(),key=lambda kv:-kv[1]): print(f'{v:6d}  {k}')
    print('ERRS',errs); b.close()
