import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
JS=r"""([N,T,mids,v])=>{const ids=RW_TEAMS.map(t=>t.id).filter(t=>t!==T),maps=Object.keys(RW_MAPS);
 Object.assign(TPX,{cut:.7,guard:1.4},v.tpx||{});Object.assign(AZX,{eva:0},v.azx||{});Object.assign(ACEX,{mids:[],mul:1},v.ace||{});Object.assign(AIX,{snHide:3,snFlee:7.5,expo:0,snPatient:0,noChaseTP:1,snFG:0},v.aix||{});
 const S={};const st=m=>S[m]=S[m]||{n:0,k:0,d:0};let pts=0,top=0,rank=0;const orig=doAttack;
 doAttack=function(M,a,pl,ev,dmg,reg,link){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'&&x.d>0&&x.r!=='miss')byId(M,x.e)._lh=x.a;return r;};
 for(let g=0;g<N;g++){const r0=mulberry32(64000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(808+g);const M=newRankMatch({teams:[T,sh[0],sh[1],sh[2]],map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:909+g});M.sim=1;
  if(v.strip)for(const u of M.units)u.sk=u.sk.filter(k=>!v.strip.includes(k));
  for(const u of M.units)if(mids.includes(u.mid))st(u.mid).n++;
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);const al=new Set(M.units.filter(u=>u.alive).map(u=>u.uid));
   while(M.tick<TICKS&&anyAction(M))stepTick(M);
   for(const u of M.units)if(al.has(u.uid)&&!u.alive){if(mids.includes(u.mid))st(u.mid).d++;const k=u._lh&&byId(M,u._lh);if(k&&mids.includes(k.mid)&&k.side!==u.side)st(k.mid).k++;}
   if(endTurn(M))break;}
  rwFinish(M);const my=M.pts.P;const better=sidesOf(M).filter(o=>M.pts[o]>my).length;pts+=my;rank+=better+1;if(!better)top++;}
 doAttack=orig;rnd=Math.random;Object.assign(TPX,{cut:.7,guard:1});Object.assign(AIX,{snHide:3,snFlee:7.5,expo:0,snPatient:0,noChaseTP:0});
 return {team:{pts:+(pts/N).toFixed(2),rank:+(rank/N).toFixed(2),top:Math.round(top/N*100)+'%'},chars:Object.fromEntries(Object.entries(S).map(([m,s])=>[MEM[m][0],`撃破${(s.k/s.n).toFixed(2)} 被撃破${Math.round(s.d/s.n*100)}% KD${(s.k/Math.max(1,s.d)).toFixed(2)}`]))};}"""
T=sys.argv[1];mids=sys.argv[2].split(',');V=json.loads(sys.argv[3])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    for name,v in V.items():print(name,json.dumps(pg.evaluate(JS,[300,T,mids,v]),ensure_ascii=False),flush=True)
    print('ERR',errs[:3]);b.close()
