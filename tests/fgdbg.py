import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(N)=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS);const out=[];const op=planUnit;
 planUnit=function(M,u,side,lvl,known){const r=op.apply(this,arguments);if(out.length<8&&roleOf(u)==='A'&&r.main&&r.sub&&isGuardT(r.main)&&!isAtk(r.main)&&isGuardT(r.sub)&&!isAtk(r.sub))out.push({name:u.name,mode:r.mode,chase:!!r.chase,stage:r.stage,join:r.join,kite:!!r.kite,tgt:r.tgt,turn:M.turn,style:M.teams[side]});return r;};
 for(let g=0;g<N&&out.length<8;g++){const r0=mulberry32(88000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(3+g);const M=newRankMatch({teams:sh.slice(0,4),map:maps[g%maps.length],weather:'sunny',turns:15,lvl:1,seed:4+g});M.sim=1;
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);while(M.tick<TICKS&&anyAction(M))stepTick(M);if(endTurn(M))break;}}
 planUnit=op;rnd=Math.random;return out;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    for e in pg.evaluate(JS,60):print(json.dumps(e,ensure_ascii=False))
    b.close()
