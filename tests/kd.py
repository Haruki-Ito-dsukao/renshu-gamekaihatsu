import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""()=>{const W=__wt;const st={};
 for(let rep=0;rep<2;rep++)for(let a=1;a<=11;a++)for(let b=1;b<=11;b++){if(a===b)continue;const M=W.newMatch(1+((a+b+rep)%3),a,b,{lvl:2});
  for(const u of M.units){const s=st[u.name]=st[u.name]||{n:0,k:0,d:0,dmg:0};s.n++;}
  for(let g=0;g<6;g++){W.aiPlan(M,'P',2);W.aiPlan(M,'E',2);
   while(M.tick<15&&W.anyAction(M)){const ev=W.stepTick(M);const last={};
     for(const e of ev){if(e.k==='atk'){last[e.e]=e.a;const a=M.units.find(u=>u.uid===e.a);st[a.name].dmg+=Math.min(e.d||0,20);}
      if(e.k==='bail'){const v=M.units.find(u=>u.uid===e.uid);st[v.name].d++;const k=last[e.uid];if(k){const a=M.units.find(u=>u.uid===k);st[a.name].k++;}}}}
   if(W.endTurn(M))break;}}
 return Object.entries(st).map(([n,s])=>[n,(s.k/s.n).toFixed(2),(s.d/s.n).toFixed(2),(s.dmg/s.n).toFixed(1)]).sort((x,y)=>y[1]-x[1]);}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300)
    for r in pg.evaluate(JS):print(*r)
    b.close()
