import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(N)=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS);let st=0,al=0,bagFoes=0,alN=0;
 for(let g=0;g<N;g++){const r0=mulberry32(55000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(700+g);const M=newRankMatch({teams:sh.slice(0,4),map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:900+g,size:31});M.sim=1;
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
   for(const sd of sidesOf(M)){if(opLevel(M,sd)<1||!aliveN(M,sd))continue;st++;const v=sideVision(M,sd);if(v.alert.length){al++;alN+=v.alert.length;}}
   while(M.tick<TICKS&&anyAction(M))stepTick(M);if(endTurn(M))break;}}
 rnd=Math.random;return {sideTurns:st,withAlert:Math.round(al/st*100)+'%',avgAlerts:+(alN/Math.max(1,al)).toFixed(2)};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    print(pg.evaluate(JS,40),'ERR',errs[:2]);b.close()
