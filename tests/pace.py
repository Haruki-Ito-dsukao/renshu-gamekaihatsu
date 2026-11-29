import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""([size,turns,join])=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS);Object.assign(AIX,{join,joinSd:null});
 let tot=0,surv=0,alive=0,N=200,snK=0,snL=0,snN=0,otK=0,otN=0;const kills={};
 for(let g=0;g<N;g++){const r0=mulberry32(9000+g);const teams=ids.slice().sort(()=>r0()-.5).slice(0,4);rnd=mulberry32(777+g);
  const M=newRankMatch({teams,map:maps[g%maps.length],weather:'sunny',turns,lvl:1,seed:1234+g});
  if(size!==M.map.W){M.map=rwMap(teams&&maps[g%maps.length],size);randomTransfer(M,1234+g);startTurn(M);}
  M.sim=1;M.maxT=turns;
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
    const al=new Set(M.units.filter(u=>u.alive).map(u=>u.uid));const hit={};
    while(M.tick<TICKS&&anyAction(M))stepTick(M);
    if(endTurn(M))break;}
  rwFinish&&rwFinish(M);
  tot+=sidesOf(M).reduce((s,sd)=>s+(M.pts[sd]||0),0);if(M.surv)surv++;alive+=M.units.filter(u=>u.alive).length;
  for(const u of M.units){const sn=roleOf(u)==='N';if(sn){snN++;if(!u.alive)snL++;}else{otN++;}}}
 rnd=Math.random;return {size,turns,join,ptsPerGame:+(tot/N).toFixed(2),survBonusGames:Math.round(surv/N*100)+'%',alivePerGame:+(alive/N).toFixed(1),sniperLossRate:Math.round(snL/snN*100)+'%'};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    for a in [[25,12,True]]:print(json.dumps(pg.evaluate(JS,a),ensure_ascii=False))
    b.close()
