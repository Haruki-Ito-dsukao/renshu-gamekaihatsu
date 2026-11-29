import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
N=int(sys.argv[1]);VARS=json.loads(sys.argv[2])
JS=r"""([N,VARS])=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS),out={};
 const orig=doAttack;
 doAttack=function(M,a,pl,ev,dmg,reg,link){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'&&x.d>0&&x.r!=='miss'){byId(M,x.e)._lh=x.a;}return r;};
 for(const [name,cfg] of Object.entries(VARS)){Object.assign(AIX,{retreat:0,kite:0,rtSd:{P:true}},cfg);
  let pts=0,rank=0,top=0,sN=0,sK=0,sD=0,rtT=0,ut=0;
  for(let g=0;g<N;g++){const r0=mulberry32(33000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
   rnd=mulberry32(7700+g);const M=newRankMatch({teams:sh.slice(0,4),map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:5500+g});M.sim=1;
   const SS=M.units.filter(u=>u.side==='P'&&(roleOf(u)==='S'||roleOf(u)==='R'));sN+=SS.length;
   for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);const al=new Set(M.units.filter(u=>u.alive).map(u=>u.uid));
    for(const u of SS)if(u.alive){ut++;if(u.main&&u.sub&&isGuardT(u.main)&&isGuardT(u.sub)&&!isAtk(u.main)&&!isAtk(u.sub))rtT++;}
    while(M.tick<TICKS&&anyAction(M))stepTick(M);
    for(const u of M.units)if(al.has(u.uid)&&!u.alive){if(SS.includes(u))sD++;const k=u._lh&&byId(M,u._lh);if(k&&SS.includes(k)&&u.side!=='P')sK++;}
    if(endTurn(M))break;}
   rwFinish(M);const my=M.pts.P;const better=sidesOf(M).filter(o=>M.pts[o]>my).length;pts+=my;rank+=better+1;if(!better)top++;}
  out[name]={pts:+(pts/N).toFixed(2),rank:+(rank/N).toFixed(2),top:Math.round(top/N*100)+'%',shooterKills:+(sK/sN).toFixed(2),shooterDeath:Math.round(sD/sN*100)+'%',fullGuardTurns:Math.round(rtT/ut*100)+'%'};}
 doAttack=orig;rnd=Math.random;Object.assign(AIX,{retreat:1,kite:1,rtSd:null});return out;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    print(json.dumps(pg.evaluate(JS,[N,VARS]),ensure_ascii=False));print('ERR',errs[:3]);b.close()
