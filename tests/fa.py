import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""()=>{const W=__wt;let fa=0,faHit=0,faDmg=0,fgBlock=0,atk=0,fgTurns=0;
 for(let i=0;i<30;i++){const M=W.newMatch(1,1+(i%11),1+((i+5)%11)||1,{lvl:2});
  for(let g=0;g<20;g++){W.aiPlan(M,'P',2);W.aiPlan(M,'E',2);
   for(const u of M.units)if(u.alive&&u.main==='shield'&&u.sub==='shield')fgTurns++;
   while(M.tick<15&&W.anyAction(M)){for(const e of W.stepTick(M)){if(e.k!=='atk'||e.splash)continue;atk++;if(e.t2){fa++;if(e.r==='hit'||e.r==='break'){faHit++;faDmg+=e.d;}}}}
   if(W.endTurn(M))break;}}
 return {atk,fa,faHit,avgFaDmg:faDmg/Math.max(1,faHit),fgTurns};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']);pg=b.new_page()
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    print(pg.evaluate(JS)); print('ERRS',errs); b.close()
