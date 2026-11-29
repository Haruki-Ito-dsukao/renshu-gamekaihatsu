import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(N)=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS);const out=[];
 for(let g=0;g<N&&out.length<8;g++){const r0=mulberry32(88000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(3+g);const M=newRankMatch({teams:sh.slice(0,4),map:maps[g%maps.length],weather:'sunny',turns:15,lvl:1,seed:4+g});M.sim=1;
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
   const pre=new Map();const vv=visAll(M);
   for(const u of M.units){if(!u.alive||!u.chase)continue;const e=byId(M,u.chase);if(!e||!e.alive)continue;const v=vv[u.side];
     const st=chaseStep(M,u,v);pre.set(u.uid,{x:u.x,y:u.y,e:e.name,ex:e.x,ey:e.y,eh:hAt(M.map,e.x,e.y),uh:hU(M,u),d:+dist(u,e).toFixed(2),vis:v.vis.has(e.uid),rad:v.radar.has(e.uid),stop:chaseStop(u),st,cur:u.cur,path:u.path.length,mode:u.aiMode,main:u.main,sub:u.sub});}
   while(M.tick<TICKS&&anyAction(M))stepTick(M);
   for(const u of M.units){const p=pre.get(u.uid);if(!p||!u.alive)continue;if(u.x===p.x&&u.y===p.y&&p.d>2.5&&out.length<8){out.push({g,turn:M.turn,name:u.name,...p});}}
   if(endTurn(M))break;}}
 rnd=Math.random;return out;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    for e in pg.evaluate(JS,40):print(json.dumps(e,ensure_ascii=False))
    print('ERR',errs[:3]);b.close()
