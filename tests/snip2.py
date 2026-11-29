import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""()=>{const W=__wt;const res={},per={};let dmg=0,n=0;
 for(let a=1;a<=11;a++)for(let b=1;b<=11;b++){if(a===b)continue;const M=W.newMatch(1+((a+b)%3),a,b,{lvl:2});
  for(const u of M.units)if([...u.slots.M,...u.slots.S].some(t=>['egret','ibis','lightning'].includes(t))){const s=per[u.name]=per[u.name]||{n:0,k:0,d:0};s.n++;}
  for(let g=0;g<6;g++){W.aiPlan(M,'P',2);W.aiPlan(M,'E',2);
   while(M.tick<15&&W.anyAction(M)){const ev=W.stepTick(M);const last={};
     for(const e of ev){if(e.k==='atk'&&!e.splash){last[e.e]=e.a;if(e.kind==='snipe'){res[e.r]=(res[e.r]||0)+1;n++;dmg+=e.d||0;}}
      if(e.k==='bail'){const v=M.units.find(u=>u.uid===e.uid);if(per[v.name])per[v.name].d++;const k=last[e.uid];if(k){const a=M.units.find(u=>u.uid===k);if(per[a.name])per[a.name].k++;}}}}
   if(W.endTurn(M))break;}}
 return {outcomes:res,avgDmgPerShot:(dmg/n).toFixed(2),per:Object.entries(per).map(([k,s])=>k+' '+(s.k/s.n).toFixed(2)+'/'+(s.d/s.n).toFixed(2))};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300)
    print(pg.evaluate(JS));b.close()
