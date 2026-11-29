import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""(n)=>{const W=__wt;W.AIX.stage=false;const res={newW:0,oldW:0,D:0};const atk={new:{n:0,k:0,d:0},old:{n:0,k:0,d:0}};
 for(let i=0;i<n;i++){const a=1+(i%11),b0=1+((i*7+3)%11),b=b0===a?((a%11)+1):b0;const sw=i%2;
  W.AIX.P=!sw;W.AIX.E=!!sw;const NEW=sw?'E':'P';
  const M=W.newMatch(1+(i%3),a,b,{lvl:2});
  const role=u=>{const ks=[...u.slots.M,...u.slots.S].filter(Boolean).map(t=>W.TRIG?0:0);return 0;};
  for(const u of M.units){const ks=[...u.slots.M,...u.slots.S].filter(Boolean);u._A=ks.some(t=>['kogetsu','scorpion','raygust'].includes(t))&&!ks.some(t=>/^(asteroid|hound|viper|meteora|egret|ibis|lightning|ar_|hg_|sg_|gl_)/.test(t));
    if(u._A)atk[u.side===NEW?'new':'old'].n++;}
  for(let g=0;g<6;g++){W.aiPlan(M,'P',2);W.aiPlan(M,'E',2);
   while(M.tick<15&&W.anyAction(M)){const ev=W.stepTick(M);const last={};
     for(const e of ev){if(e.k==='atk')last[e.e]=e.a;if(e.k==='bail'){const v=M.units.find(u=>u.uid===e.uid);if(v._A)atk[v.side===NEW?'new':'old'].d++;
       const k=last[e.uid];if(k){const a=M.units.find(u=>u.uid===k);if(a._A)atk[a.side===NEW?'new':'old'].k++;}}}}
   if(W.endTurn(M))break;}
  const pn=M.units.filter(u=>u.alive&&u.side===NEW).length,po=M.units.filter(u=>u.alive&&u.side!==NEW).length;
  if(pn>po)res.newW++;else if(pn<po)res.oldW++;else res.D++;}
 W.AIX.P=true;W.AIX.E=true;
 const f=o=>({kills:(o.k/o.n).toFixed(2),deaths:(o.d/o.n).toFixed(2)});
 return {res,atkNew:f(atk.new),atkOld:f(atk.old)};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL); pg.wait_for_timeout(300)
    print(pg.evaluate(JS,240)); print('ERR',errs); b.close()
