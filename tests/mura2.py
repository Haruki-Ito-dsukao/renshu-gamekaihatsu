import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS=r"""(N)=>{const ids=RW_TEAMS.map(t=>t.id).filter(t=>t!=='murakami'),maps=Object.keys(RW_MAPS);const C={};const C2={};
 for(let g=0;g<N;g++){const teams=['suzunari',...ids.slice(g%10,g%10+3)];rnd=mulberry32(500+g);
  const M=newRankMatch({teams,map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:300+g});M.sim=1;const K=M.units.find(u=>u.mid==='murakami');
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);if(K.alive){const k=K.main+'/'+K.sub;C[k]=(C[k]||0)+1;}
   let prev=K.main+'/'+K.sub;
   while(M.tick<TICKS&&anyAction(M)){stepTick(M);if(K.alive){const k=K.main+'/'+K.sub;if(k!==prev){C2[prev+'→'+k]=(C2[prev+'→'+k]||0)+1;prev=k;}}}
   if(endTurn(M))break;}}
 rnd=Math.random;return {plan:C,changesInTurn:C2};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    print(pg.evaluate(JS,60));b.close()
