import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""(T)=>{const W=__wt;const ids=W.RW_TEAMS.map(t=>t.id).filter(x=>x!=='urushima');const maps=Object.keys(W.RW_MAPS);let k=0,a=0,sv=0,n=0,endT=0;
 for(let i=0;i<60;i++){const sh=ids.slice().sort(()=>Math.random()-.5).slice(0,3+(i%2));
  const M=W.newRankMatch({teams:sh,map:maps[i%6],lvl:2,turns:T,seed:300+i});M.sim=1;
  for(let g=0;g<40;g++){for(const sd of M.sides)W.aiPlan(M,sd,2);while(M.tick<15&&W.anyAction(M))W.stepTick(M);if(W.endTurn(M))break;}
  n++;endT+=M.turn;k+=M.units.filter(u=>!u.alive).length;a+=M.units.filter(u=>u.alive).length;if(M.surv)sv++;}
 return {T,kills:(k/n).toFixed(1),alive:(a/n).toFixed(1),survRate:(sv/n).toFixed(2),avgEndTurn:(endT/n).toFixed(1)};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL); pg.wait_for_timeout(300)
    for T in [7,10,15]: print(pg.evaluate(JS,T))
    print('ERR',errs); b.close()
