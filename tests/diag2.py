import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(N)=>{const ids=RW_TEAMS.map(t=>t.id).filter(t=>!['ninomiya','kageura'].includes(t)),maps=Object.keys(RW_MAPS);
 const W=['ninomiya','kageura','yuba','nasu','kuga','murakami','ikoma'];const S={};const st=m=>S[m]=S[m]||{atk:0,hit:0,blk:0,brk:0,miss:0,dmg:0,fa:0,recv:0,recvBlind:0,recvSnipe:0,recvHit:0,deathBy:{},n:0,deaths:0,turnsAlive:0,engagedFoes:0};
 const orig=doAttack;
 doAttack=function(M,a,pl,ev,dmg,reg,link){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'){const A=byId(M,x.a),E=byId(M,x.e);
   if(W.includes(A.mid)&&!x.splash){const s=st(A.mid);s.atk++;if(x.r==='miss')s.miss++;else if(x.r==='block')s.blk++;else if(x.r==='break'){s.brk++;s.dmg+=x.d;}else if(x.r==='hit'){s.hit++;s.dmg+=x.d;}if(x.fa)s.fa++;}
   if(W.includes(E.mid)){const s=st(E.mid);s.recv++;if(x.blind)s.recvBlind++;if(x.kind==='snipe')s.recvSnipe++;if(x.r==='hit'||x.r==='break')s.recvHit++;if(x.d>0)E._lk=x.kind+(x.blind?'(死角)':'');}}
   return r;};
 for(let g=0;g<N;g++){const r0=mulberry32(12000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  const teams=['ninomiya','kageura',sh[0],sh[1]];rnd=mulberry32(300+g);
  const M=newRankMatch({teams,map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:100+g});M.sim=1;for(const u of M.units)if(W.includes(u.mid))st(u.mid).n++;
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);const al=new Set(M.units.filter(u=>u.alive).map(u=>u.uid));
   while(M.tick<TICKS&&anyAction(M))stepTick(M);
   for(const u of M.units){if(!W.includes(u.mid))continue;if(al.has(u.uid)){st(u.mid).turnsAlive++;if(!u.alive){st(u.mid).deaths++;const k=u._lk||'?';st(u.mid).deathBy[k]=(st(u.mid).deathBy[k]||0)+1;}}}
   if(endTurn(M))break;}}
 doAttack=orig;rnd=Math.random;
 const out={};for(const[m,s]of Object.entries(S))out[MEM[m][0]]={games:s.n,atkPerGame:+(s.atk/s.n).toFixed(1),hit:Math.round((s.hit+s.brk)/Math.max(1,s.atk)*100)+'%',blocked:Math.round(s.blk/Math.max(1,s.atk)*100)+'%',miss:Math.round(s.miss/Math.max(1,s.atk)*100)+'%',dmgPerAtk:+(s.dmg/Math.max(1,s.atk)).toFixed(1),fa:Math.round(s.fa/Math.max(1,s.atk)*100)+'%',recvPerTurn:+(s.recv/s.turnsAlive).toFixed(2),recvBlind:Math.round(s.recvBlind/Math.max(1,s.recv)*100)+'%',recvSnipe:Math.round(s.recvSnipe/Math.max(1,s.recv)*100)+'%',recvHit:Math.round(s.recvHit/Math.max(1,s.recv)*100)+'%',deathRate:Math.round(s.deaths/s.n*100)+'%',deathBy:s.deathBy};
 return out;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    r=pg.evaluate(JS,300)
    for k,v in r.items():print(k,json.dumps(v,ensure_ascii=False))
    print('ERR',errs);b.close()
