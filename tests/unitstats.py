import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
N=int(sys.argv[1])
JS=r"""(N)=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS);const U={},T={};const orig=doAttack;let curM=null;
 const uu=m=>U[m]||(U[m]={g:0,k:0,d:0,surv:0,dt:0,dmg:0,taken:0,atk:0,hit:0,blindHit:0,by:{},via:{},killedBy:{},fsd:0,early:0});
 doAttack=function(M,a,pl,ev,dmg){const n=ev.length;const r=orig.apply(this,arguments);
  for(const x of ev.slice(n))if(x.k==='atk'){const A=byId(M,x.a),E=byId(M,x.e);const s=uu(A.mid);s.atk++;if(x.r==='hit'||x.r==='break'){s.hit++;if(x.blind)s.blindHit++;s.dmg+=x.d||0;uu(E.mid).taken+=x.d||0;E._lh=x.a;E._lhN=x.n;}}return r;};
 for(let g=0;g<N;g++){const r0=mulberry32(55000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(700+g);const M=newRankMatch({teams:sh.slice(0,4),map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:900+g,size:31});M.sim=1;curM=M;
  for(const u of M.units){uu(u.mid).g++;}
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);const al=new Set(M.units.filter(u=>u.alive).map(u=>u.uid));
   while(M.tick<TICKS&&anyAction(M))stepTick(M);
   for(const u of M.units)if(al.has(u.uid)&&!u.alive){const s=uu(u.mid);s.d++;s.dt+=M.turn;if(M.turn<=3)s.early++;const k=u._lh&&byId(M,u._lh);
     if(k&&k.side!==u.side){const ks=uu(k.mid);ks.k++;ks.via[u._lhN]=(ks.via[u._lhN]||0)+1;const kt=M.teams[k.side];s.killedBy[k.mid]=(s.killedBy[k.mid]||0)+1;}}
   if(endTurn(M))break;}
  rwFinish(M);for(const u of M.units)if(u.alive)uu(u.mid).surv++;
  for(const sd of sidesOf(M)){const tm=M.teams[sd];const t=T[tm]||(T[tm]={g:0,pts:0,kills:0,sb:0,aliveEnd:0,n:0,lost:0});t.g++;t.pts+=M.pts[sd];t.sb+=M.surv===sd?1:0;t.aliveEnd+=aliveN(M,sd);t.n+=M.units.filter(u=>u.side===sd).length;t.lost+=M.units.filter(u=>u.side===sd&&!u.alive).length;}}
 doAttack=orig;rnd=Math.random;
 const out={};for(const m in U){const s=U[m];out[m]={name:MEM[m][0],g:s.g,キル:+(s.k/s.g).toFixed(2),落:+(s.d/s.g).toFixed(2),生存:Math.round(s.surv/s.g*100)+'%',与ダメ:+(s.dmg/s.g).toFixed(1),被ダメ:+(s.taken/s.g).toFixed(1),命中:Math.round(s.hit/Math.max(1,s.atk)*100)+'%',死角命中:Math.round(s.blindHit/Math.max(1,s.hit)*100)+'%',攻撃回数:+(s.atk/s.g).toFixed(1),序盤落:Math.round(s.early/s.g*100)+'%',via:s.via,killedBy:Object.entries(s.killedBy).sort((a,b)=>b[1]-a[1]).slice(0,4).map(([k,v])=>MEM[k][0].split(' ')[0]+v).join(' ')};}
 const tt={};for(const t in T){const x=T[t];tt[t]={点:+(x.pts/x.g).toFixed(2),生存点率:Math.round(x.sb/x.g*100)+'%',人数:x.n/x.g,終了時生存:+(x.aliveEnd/x.g).toFixed(2),落とされ:+(x.lost/x.g).toFixed(2),撃破:+((x.pts-2*x.sb)/x.g).toFixed(2)};}
 return {units:out,teams:tt};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    r=pg.evaluate(JS,N);json.dump(r,open('./out_unitstats.json','w'),ensure_ascii=False);print('ok','ERR',errs[:2]);b.close()
