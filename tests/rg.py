import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""()=>{const W=__wt;const c={};let dr=0,drT=0;
 for(let i=0;i<40;i++){const a=1+(i%11),b0=1+((i+4)%11),b=b0===a?((a%11)+1):b0;const M=W.newMatch(1+(i%3),a,b,{lvl:2});
  for(let g=0;g<6;g++){W.aiPlan(M,'P',2);W.aiPlan(M,'E',2);
   for(const u of M.units){if(u.slots.M.includes('raygust')||u.slots.S.includes('raygust')){const k=u.id+':'+u.main+'/'+u.sub;c[k]=(c[k]||0)+1;}}
   while(M.tick<15&&W.anyAction(M))W.stepTick(M); if(W.endTurn(M))break;}}
 return c;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL); pg.wait_for_timeout(300)
    r=pg.evaluate(JS); 
    for k,v in sorted(r.items()): print(k,v)
    print('ERR',errs); b.close()
