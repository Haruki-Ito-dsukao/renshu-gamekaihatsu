import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
N=int(sys.argv[1]) if len(sys.argv)>1 else 600
KJ=int(sys.argv[2]) if len(sys.argv)>2 else 10
JS=r"""([N,kj])=>{KJX.acc=kj;const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS),wx=['sunny','sunny','storm','snow'];
 const S={};const st=mid=>S[mid]=S[mid]||{n:0,k:0,d:0,dmg:0,tk:0,surv:0,chamT:0,chamDie:0,chamKill:0,team:{}};
 const tS={};
 const orig=doAttack;let curM=null;
 doAttack=function(M,a,pl,ev,dmg,reg,link){const n=ev.length;const r=orig.apply(this,arguments);
   for(const x of ev.slice(n))if(x.k==='atk'&&x.d>0&&x.r!=='miss'){const e=byId(M,x.e);if(!e)continue;const d=Math.min(x.d,99);st(byId(M,x.a).mid).dmg+=Math.min(d,e.maxhp);st(e.mid).tk+=Math.min(d,e.maxhp);e._lh=x.a;if(x.a&&byId(M,x.a)&&byId(M,x.a).chamDropT===M.turn*TICKS+M.tick)e._lhCham=1;}
   return r;};
 for(let g=0;g<N;g++){const r0=mulberry32(31000+g);const n=r0()<.5?3:4;const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}const teams=sh.slice(0,n);
  const M=newRankMatch({teams,map:maps[Math.floor(r0()*maps.length)],weather:wx[Math.floor(r0()*4)],turns:12,lvl:1,seed:5000+g});M.sim=1;
  for(const u of M.units){const s=st(u.mid);s.n++;s.role=s.role||roleOf(u);}
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
    const alive=new Set(M.units.filter(u=>u.alive).map(u=>u.uid));
    while(M.tick<TICKS&&anyAction(M)){const ch=new Set(M.units.filter(u=>u.alive&&isCham(u)).map(u=>u.uid));stepTick(M);for(const u of M.units)if(ch.has(u.uid)){st(u.mid).chamT++;if(!u.alive)st(u.mid).chamDie++;}}
    for(const u of M.units)if(alive.has(u.uid)&&!u.alive){st(u.mid).d++;if(u._lh){const k=byId(M,u._lh);if(k&&k.side!==u.side)st(k.mid).k++;}}
    if(endTurn(M))break;}
  rwFinish(M);for(const u of M.units)if(u.alive)st(u.mid).surv++;
  const sc=sidesOf(M).map(sd=>[M.teams[sd],M.pts[sd]]).sort((a,b)=>b[1]-a[1]);
  sc.forEach(([tid,p],i)=>{const o=tS[tid]=tS[tid]||{n:0,pts:0,win:0,rank:0};o.n++;o.pts+=p;o.rank+=1+sc.filter(x=>x[1]>p).length;if(sc.filter(x=>x[1]>p).length===0)o.win++;});}
 doAttack=orig;
 const out=Object.entries(S).map(([mid,s])=>({mid,name:MEM[mid][0],role:s.role,n:s.n,kpg:+(s.k/s.n).toFixed(2),dr:Math.round(s.d/s.n*100),kd:+(s.k/Math.max(1,s.d)).toFixed(2),dmg:+(s.dmg/s.n).toFixed(1),tk:+(s.tk/s.n).toFixed(1),surv:Math.round(s.surv/s.n*100),chamT:+(s.chamT/s.n).toFixed(1),chamDie:s.chamDie}));
 const teams=Object.entries(tS).map(([t,o])=>({t:rwTeam(t).name,n:o.n,pts:+(o.pts/o.n).toFixed(2),rank:+(o.rank/o.n).toFixed(2),win:Math.round(o.win/o.n*100)}));
 return {out,teams};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    r=pg.evaluate(JS,[N,KJ]);json.dump(r,open('./out_chars.json','w'),ensure_ascii=False)
    for t in sorted(r['teams'],key=lambda x:-x['pts']):print(t)
    print('--- by kills/game')
    for o in [x for x in sorted(r['out'],key=lambda x:-x['kpg']) if x['name'].split(' ')[0] in ('二宮','影浦','空閑','ヒュース','香取','村上','生駒','弓場','犬飼','辻','北添','絵馬')]:print(f"{o["role"]} {o["name"]:8} n{o['n']:4} 撃破{o['kpg']:.2f} 被撃破{o['dr']:3}% KD{o['kd']:.2f} 与ダメ{o['dmg']:5} 被ダメ{o['tk']:5} 生存{o['surv']:3}% cham{o['chamT']} chamDie{o['chamDie']}")
    print('ERR',errs);b.close()
