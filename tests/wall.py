import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
JS=r"""([N,variants])=>{const ids=RW_TEAMS.map(t=>t.id).filter(t=>t!=='suzunari'),maps=Object.keys(RW_MAPS),R={};
 const orig=doAttack;
 for(const [name,v] of Object.entries(variants)){Object.assign(AIX,{wall:1,wallSd:null},v.aix||{});
  const S={};const st=m=>S[m]=S[m]||{n:0,k:0,d:0,dmg:0,wallT:0,blockedFor:0};let pts=0,top=0,lr=0;
  doAttack=function(M,a,pl,ev,dmg,reg,link){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'){if(x.d>0&&x.r!=='miss'){byId(M,x.e)._lh=x.a;st(byId(M,x.a).mid).dmg+=Math.min(x.d,99);}if(x.cover){const c=byId(M,x.cover);if(c)st(c.mid).blockedFor++;}}return r;};
  for(let g=0;g<N;g++){const r0=mulberry32(52000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
   const teams=['suzunari',sh[0],sh[1],sh[2]];rnd=mulberry32(1500+g);
   const M=newRankMatch({teams,map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:2500+g});M.sim=1;
   if(v.oldMura){const mu=M.units.find(u=>u.mid==='murakami');mu.sk=mu.sk.map(k=>k==='sleepLearn'?'learning':k).filter(k=>k!=='tateyaku');}
   for(const u of M.units)st(u.mid).n++;
   for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);for(const u of M.units)if(u.alive&&u.aiWall){st(u.mid).wallT++;u.aiWall=0;}
    const al=new Set(M.units.filter(u=>u.alive).map(u=>u.uid));while(M.tick<TICKS&&anyAction(M))stepTick(M);
    for(const u of M.units)if(al.has(u.uid)&&!u.alive){st(u.mid).d++;const k=u._lh&&byId(M,u._lh);if(k&&k.side!==u.side)st(k.mid).k++;}
    if(endTurn(M))break;}
   rwFinish(M);const my=M.pts.P;const better=sidesOf(M).filter(o=>M.pts[o]>my).length;pts+=my;lr+=better+1;if(!better)top++;}
  doAttack=orig;
  R[name]={team:{pts:+(pts/N).toFixed(2),rank:+(lr/N).toFixed(2),top:Math.round(top/N*100)+'%'},chars:Object.fromEntries(['murakami','kuruma','betchaku'].filter(m=>S[m]).map(m=>{const s=S[m];return[MEM[m][0],{kpg:+(s.k/s.n).toFixed(2),dr:Math.round(s.d/s.n*100)+'%',kd:+(s.k/Math.max(1,s.d)).toFixed(2),dmg:+(s.dmg/s.n).toFixed(1),wallTurns:+(s.wallT/s.n).toFixed(1),coverBlocks:+(s.blockedFor/s.n).toFixed(1)}];}))};}
 rnd=Math.random;Object.assign(AIX,{wall:1,wallSd:null});return R;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    print(pg.evaluate("RW_TEAMS.find(t=>t.id==='suzunari').m"))
    r=pg.evaluate(JS,[int(sys.argv[1]),json.loads(sys.argv[2])])
    for k,v in r.items():print(k,json.dumps(v,ensure_ascii=False))
    print('ERR',errs[:3]);b.close()
