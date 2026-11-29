import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""(n)=>{const W=__wt;let split=0,tot=0;const res={P:0,E:0,D:0};
 for(let i=0;i<n;i++){const a=1+(i%11),b0=1+((i*7+3)%11),b=b0===a?((a%11)+1):b0;
  const sw=i%2;const M=W.newMatch(1+(i%3),sw?b:a,sw?a:b,{lvl:2});const NOS=sw?'P':'E';
  for(let g=0;g<6;g++){W.aiPlan(M,'P',2);W.aiPlan(M,'E',2);
   for(const u of M.units){if(!u.alive)continue;tot++;if(u.f2!==u.f){split++;if(u.side===NOS)u.f2=u.f;}}
   while(M.tick<15&&W.anyAction(M))W.stepTick(M); if(W.endTurn(M))break;}
  const r=W.evalResult(M);const w=r.winner||r.w||null;
  const aliveS=M.units.filter(u=>u.alive&&u.side!==NOS).length,aliveN=M.units.filter(u=>u.alive&&u.side===NOS).length;
  if(aliveS>aliveN)res.P++;else if(aliveS<aliveN)res.E++;else res.D++;}
 return {splitRate:(split/tot).toFixed(3),splitSideMoreAlive:res.P,noSplitMoreAlive:res.E,even:res.D};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL); pg.wait_for_timeout(300)
    print(pg.evaluate(JS,120)); print('ERR',errs); b.close()
