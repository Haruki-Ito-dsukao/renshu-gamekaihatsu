import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(N)=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS);const S={};const ex=[];
 for(let g=0;g<N;g++){const r0=mulberry32(41000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(900+g);const M=newRankMatch({teams:sh.slice(0,4),map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:4400+g});M.sim=1;
  for(let t=0;t<40;t++){
   const teamsAlive=sidesOf(M).filter(sd=>M.units.some(u=>u.alive&&u.side===sd)).length;
   const pre=new Map(M.units.filter(u=>u.alive).map(u=>[u.uid,[u.x,u.y]]));
   for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
   const info=[];
   for(const u of M.units){if(!u.alive||roleOf(u)!=='N')continue;const v=sideVision(M,u.side);const kn=knownFoes(M,u.side,v);
     info.push({u,known:kn.length,vis:kn.filter(k=>k.vis).length,radar:kn.filter(k=>!k.vis&&k.u).length,old:kn.filter(k=>k.old).length,fake:kn.filter(k=>k.fake).length,path:u.path.length,chase:!!u.chase,inRange:kn.some(k=>k.u&&k.vis&&Math.hypot(k.x-u.x,k.y-u.y)<=8.5)});}
   while(M.tick<TICKS&&anyAction(M))stepTick(M);
   for(const o of info){const p=pre.get(o.u.uid);const moved=o.u.alive&&(o.u.x!==p[0]||o.u.y!==p[1]);const key=teamsAlive+'部隊';const s=S[key]=S[key]||{n:0,still:0,stillNoKnown:0,stillOnlyRadar:0,stillHasVis:0,stillInRange:0,stillShot:0};
     s.n++;if(!o.inRange)s.noTarget=(s.noTarget||0)+1;if(!moved&&!o.inRange)s.stillNoTarget=(s.stillNoTarget||0)+1;if(!moved){s.still++;if(!o.known)s.stillNoKnown++;else if(!o.vis)s.stillOnlyRadar++;else s.stillHasVis++;if(o.inRange)s.stillInRange++;
       if(teamsAlive===2&&!o.inRange&&ex.length<8)ex.push({g,turn:M.turn,name:o.u.name,pos:[o.u.x,o.u.y],h:hU(M,o.u),ap:o.u.ap,pathPlanned:o.path,kn:knownFoes(M,o.u.side,sideVision(M,o.u.side)).map(k=>`${k.vis?'V':k.old?'O':k.fake?'F':'R'}${Math.hypot(k.x-o.u.x,k.y-o.u.y).toFixed(1)}`).join(' '),enemies:M.units.filter(e=>e.alive&&e.side!==o.u.side).map(e=>e.name+'@'+e.x+','+e.y+(isAct(e,'bag')?'(bag)':'')+(isCham(e)?'(cham)':''))});}}
   if(endTurn(M))break;}}
 rnd=Math.random;return {S,ex};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    r=pg.evaluate(JS,200)
    for k,v in sorted(r['S'].items()):print(k,json.dumps(v,ensure_ascii=False))
    for e in r['ex']:print(json.dumps(e,ensure_ascii=False))
    print('ERR',errs[:3]);b.close()
