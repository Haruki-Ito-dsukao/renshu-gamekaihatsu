import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(N)=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS);const out=[];const cnt={};
 const orig=doAttack;let atkd=new Set();doAttack=function(M,a){atkd.add(a.uid);return orig.apply(this,arguments);};
 for(let g=0;g<N;g++){const r0=mulberry32(88000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(3+g);const M=newRankMatch({teams:sh.slice(0,4),map:maps[g%maps.length],weather:'sunny',turns:15,lvl:1,seed:4+g});M.sim=1;
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
   const pre=new Map();const vv=visAll(M);
   for(const u of M.units){if(!u.alive||!u.chase)continue;const e=byId(M,u.chase);if(!e||!e.alive||dist(u,e)>3.2)continue;const v=vv[u.side];
     const ps=profiles(u).filter(p=>!p.esc);
     const why=ps.map(p=>p.t+':'+(dist(u,e)>p.r+1e-6?'range':!inFanSd(u,e.x,e.y,p.arc,p.sd)?'fan':!(v.vis.has(e.uid)||(p.homing&&v.radar.has(e.uid)))?'vis':(!p.homing&&!p.arcShot&&!los(M.map,u.x,u.y,e.x,e.y))?'los':u.cur<pCost(u,p)?'ap':'OK'));
     pre.set(u.uid,{x:u.x,y:u.y,e:e.name,d:+dist(u,e).toFixed(2),uh:hU(M,u),eh:hU(M,e),cham:isCham(e),evis:v.vis.has(e.uid),why,cur:u.cur});}
   atkd=new Set();while(M.tick<TICKS&&anyAction(M))stepTick(M);
   for(const u of M.units){const p=pre.get(u.uid);if(!p||!u.alive)continue;if(u.x===p.x&&u.y===p.y&&!atkd.has(u.uid)){const k=p.cham?'cham':!p.evis?'notvis':p.why.join(',').includes('los')?'los':p.why.join(',').includes('fan')?'fan':'other';cnt[k]=(cnt[k]||0)+1;if(out.length<10)out.push({g,turn:M.turn,name:u.name,...p});}}
   if(endTurn(M))break;}}
 doAttack=orig;rnd=Math.random;return {cnt,out};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    r=pg.evaluate(JS,60);print(r['cnt'])
    for e in r['out']:print(json.dumps(e,ensure_ascii=False))
    print('ERR',errs[:3]);b.close()
