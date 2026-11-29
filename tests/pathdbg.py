import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(N)=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS);const out=[];
 const orig=doAttack;let atkd=new Set();doAttack=function(M,a){atkd.add(a.uid);return orig.apply(this,arguments);};
 for(let g=0;g<N&&out.length<10;g++){const r0=mulberry32(88000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(3+g);const M=newRankMatch({teams:sh.slice(0,4),map:maps[g%maps.length],weather:'sunny',turns:15,lvl:1,seed:4+g});M.sim=1;
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
   const pre=new Map();const vv=visAll(M);
   for(const u of M.units){if(!u.alive||!u.path.length||u.chase||u.escort)continue;const[nx,ny]=u.path[0];
     const occ=M.units.find(o=>o.alive&&o!==u&&o.x===nx&&o.y===ny);
     pre.set(u.uid,{x:u.x,y:u.y,p0:[nx,ny],plen:u.path.length,c:stepCost(M,u,u.x,u.y,nx,ny),cur:u.cur,occ:occ?occ.name+(occ.path.length?'(動く予定)':'(止まる)'):null,pp:!!pointPlan(M,u),ba:(()=>{const o=bestAttack(M,u,vv[u.side]);return o?(byId(M,o.e)||{}).name+':'+o.p.k+':'+o.cost:null;})(),kite:!!u.kite,mode:u.aiMode,main:u.main,sub:u.sub,web:u.webT,spider:SIDES.some(sd=>live(u,sd)==='spider')});}
   atkd=new Set();let ticks=0;while(M.tick<TICKS&&anyAction(M)){stepTick(M);ticks++;}
   for(const u of M.units){const p=pre.get(u.uid);if(!p||!u.alive)continue;if(u.x===p.x&&u.y===p.y&&!atkd.has(u.uid)&&out.length<10){out.push({g,turn:M.turn,name:u.name,ticks,...p});}}
   if(endTurn(M))break;}}
 doAttack=orig;rnd=Math.random;return out;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    for e in pg.evaluate(JS,60):print(json.dumps(e,ensure_ascii=False))
    print('ERR',errs[:3]);b.close()
