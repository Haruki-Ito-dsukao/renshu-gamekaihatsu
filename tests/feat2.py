import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""()=>{const W=__wt;const st={pt:0,ptHit:0,ptCham:0,cover:0,coverBlock:0,decoyOn:0,chamUnits:0,chamDied:0,chamKills:0,wire1:0};
 for(let i=0;i<45;i++){const a=1+(i%11),b0=1+((i+4)%11),b=b0===a?((a%11)+1):b0;const M=W.newMatch(1+(i%3),a,b,{lvl:2});
  for(let g=0;g<20;g++){W.aiPlan(M,'P',2);W.aiPlan(M,'E',2);
   // 試しに一部ユニットに護衛を付ける
   for(const s of ['P','E']){const us=M.units.filter(u=>u.alive&&u.side===s);if(us.length>=2&&g%2===0){us[0].escort=us[1].uid;us[0].path=[];us[0].chase=null;}}
   while(M.tick<15&&W.anyAction(M)){const ch=new Set(M.units.filter(u=>u.alive&&(u.main==='cham'||u.sub==='cham')&&!u.chamOff).map(u=>u.uid));
     const ev=W.stepTick(M);
     for(const e of ev){if(e.k==='atk'&&!e.splash){if(e.n.includes('（地点）')){st.pt++;if(e.r!=='miss')st.ptHit++;if(ch.has(e.e))st.ptCham++;}
       if(e.cover){st.cover++;if(e.r==='block')st.coverBlock++;}
       if(ch.has(e.a))st.chamKills+=0;}
      if(e.k==='bail'&&ch.has(e.uid))st.chamDied++;}
     for(const u of M.units)if(u.decoyOn)st.decoyOn++;}
   if(W.endTurn(M))break;}}
 return st;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL); pg.wait_for_timeout(300)
    print(pg.evaluate(JS)); print('ERR',errs); b.close()
