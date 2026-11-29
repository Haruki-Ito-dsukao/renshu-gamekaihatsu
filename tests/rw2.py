import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""()=>{const W=__wt;const ids=W.RW_TEAMS.map(t=>t.id);let units=0,bails=0,noBy=0,alive=0,pts=0,surv=0;const ex=[];
 for(let i=0;i<30;i++){const sh=ids.slice().sort(()=>Math.random()-.5).slice(0,4);const M=W.newRankMatch({teams:sh,map:'cityA',lvl:2,seed:50+i});M.sim=1;units+=M.units.length;
  for(let g=0;g<30;g++){for(const sd of M.sides)W.aiPlan(M,sd,2);while(M.tick<15&&W.anyAction(M)){const ev=W.stepTick(M);for(const e of ev)if(e.k==='bail'){bails++;if(!e.by){noBy++;if(ex.length<3)ex.push(JSON.stringify(e)+' lastHit='+M.units.find(u=>u.uid===e.uid).lastHit);}}}if(W.endTurn(M))break;}
  alive+=M.units.filter(u=>u.alive).length;pts+=Object.values(M.pts).reduce((a,b)=>a+b,0);if(M.surv)surv++;}
 return {units,bails,noBy,alive,pts,surv,ex};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(); pg.goto(GAME_URL); pg.wait_for_timeout(300)
    print(pg.evaluate(JS)); b.close()
