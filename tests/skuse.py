import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""()=>{const W=__wt;const c={pin:0,harass:0,esc:0,mixFA:0,compFA:0,quickFirst:0,sense:0,cling:0,chamNote1:0,apSample:{}};
 for(let i=0;i<60;i++){const a=1+(i%11),b0=1+((i*7+3)%11),b=b0===a?((a%11)+1):b0;const M=W.newMatch(1+(i%3),a,b,{lvl:2});
  for(const u of M.units)c.apSample[u.name]=u.ap+(u.apt?'('+u.apt.join(',')+')':'');
  for(let g=0;g<6;g++){W.aiPlan(M,'P',2);W.aiPlan(M,'E',2);
   while(M.tick<15&&W.anyAction(M)){const ev=W.stepTick(M);
     for(const e of ev){if(e.k==='atk'){const a=M.units.find(u=>u.uid===e.a);if(e.pin)c.pin++;if(e.harass)c.harass++;if(e.r==='esc')c.esc++;
       if(e.fa&&a.sk.includes('mixFA')&&/＋/.test(e.n))c.mixFA++;if(e.fa&&a.sk.includes('compFA'))c.compFA++;
       if(a.sk.includes('senseSnipe')&&e.t==='egret'&&e.r!=='miss')c.sense++;if(a.sk.includes('cling')&&e.kind==='snipe')c.cling++;}
      if(e.k==='note'&&/行動力-1/.test(e.txt))c.chamNote1++;}}
   if(W.endTurn(M))break;}}
 return c;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL); pg.wait_for_timeout(300)
    r=pg.evaluate(JS);ap=r.pop('apSample');print(r)
    print({k:v for k,v in ap.items() if k in ['香取 葉子','辻 新之助','歌川 遼','王子 一彰','弓場 拓磨','巴 虎太郎','木虎 藍','笹森 日佐人','太刀川 慶']})
    print('ERR',errs); b.close()
