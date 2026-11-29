import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""()=>{const W=__wt;let wires=0,spTurns=0,log=[];
 for(let i=0;i<10;i++){const M=W.newMatch(1,7,9,{lvl:2});
  for(let g=0;g<20;g++){W.aiPlan(M,'P',2);W.aiPlan(M,'E',2);
   for(const u of M.units)if(u.alive&&(u.main==='spider'||u.sub==='spider')){spTurns++;if(log.length<6)log.push([M.turn,u.uid,u.main,u.sub,u.path.length,u.cur,u.chase]);}
   while(M.tick<15&&W.anyAction(M)){for(const e of W.stepTick(M))if(e.k==='wire')wires++;}
   for(const u of M.units)if(u.alive&&(u.main==='spider'||u.sub==='spider')&&log.length<12)log.push(['end',M.turn,u.uid,u.path.length,u.cur,u.webT]);
   if(W.endTurn(M))break;}}
 return {wires,spTurns,log};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']);pg=b.new_page()
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    print(pg.evaluate(JS)); b.close()
