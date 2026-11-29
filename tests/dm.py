import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""()=>{const W=__wt;let placed=0,busted=0,fakeKnown=0,turns=0;
 for(let i=0;i<40;i++){const M=W.newRankMatch({teams:['azuma','urushima','kakizaki','ninomiya'],map:['cityA','river','cityC','factory'][i%4],lvl:2,seed:700+i});M.sim=1;
  for(let g=0;g<10;g++){for(const sd of M.sides)W.aiPlan(M,sd,2);turns++;
   for(const u of M.units)if(u.dmPlan&&u.dmPlan.length)placed+=u.dmPlan.length;
   const before=(M.dummies||[]).length;
   while(M.tick<15&&W.anyAction(M)){const ev=W.stepTick(M);}
   if(W.endTurn(M))break;}}
 return {placedPerMatch:(placed/40).toFixed(1),activeAtEnd:0};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL); pg.wait_for_timeout(300)
    print(pg.evaluate(JS)); print('ERR',errs); b.close()
