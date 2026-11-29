import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""([N,strip])=>{const ids=RW_TEAMS.map(t=>t.id).filter(t=>t!=='katori'),maps=Object.keys(RW_MAPS);
 const C=['katori','kuga','kageura','hyuse'];const S={};const st=m=>S[m]=S[m]||{n:0,ap:0,apt:null,atk:0,byW:{},link:0,linkDmg:0,dmg:0,blind:0,blindDmg:0,fa:0,kills:0,killW:{},recv:0,turns:0,deaths:0};
 const orig=doAttack;
 doAttack=function(M,a,pl,ev,dmg,reg,link){const n=ev.length;const r=orig.apply(this,arguments);
  for(const x of ev.slice(n))if(x.k==='atk'){const A=byId(M,x.a),E=byId(M,x.e);
   if(C.includes(A.mid)){const s=st(A.mid);s.atk++;const w=x.n.replace(/〔.*?〕/g,'');s.byW[w]=s.byW[w]||{n:0,dmg:0};s.byW[w].n++;const d=Math.min(x.d||0,E.maxhp);s.byW[w].dmg+=d;s.dmg+=d;if(x.link){s.link++;s.linkDmg+=d;}if(x.blind){s.blind++;s.blindDmg+=d;}if(x.fa)s.fa++;}
   if(x.d>0&&x.r!=='miss'){E._lh=x.a;E._lw=x.n;}
   if(C.includes(E.mid))st(E.mid).recv++;}
  return r;};
 for(let g=0;g<N;g++){const r0=mulberry32(72000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  const teams=['katori',sh[0],sh[1],sh[2]];rnd=mulberry32(2500+g);
  const M=newRankMatch({teams,map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:3500+g});M.sim=1;
  for(const u of M.units)if(u.mid==='katori'&&strip.length){u.sk=u.sk.filter(k=>!strip.includes(k));setAP(u);}
  for(const u of M.units)if(C.includes(u.mid)){const s=st(u.mid);s.n++;s.ap+=u.ap;s.apt=(u.apt||[]).join('+')||s.apt;s.sk=u.sk.join(',');s.range=profiles(u).map(p=>p.n+':'+p.r.toFixed(1)).join(' ');}
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);const al=new Set(M.units.filter(u=>u.alive).map(u=>u.uid));
   for(const u of M.units)if(u.alive&&C.includes(u.mid))st(u.mid).turns++;
   while(M.tick<TICKS&&anyAction(M))stepTick(M);
   for(const u of M.units)if(al.has(u.uid)&&!u.alive){if(C.includes(u.mid))st(u.mid).deaths++;const k=u._lh&&byId(M,u._lh);if(k&&C.includes(k.mid)&&k.side!==u.side){const s=st(k.mid);s.kills++;const w=(u._lw||'').replace(/〔.*?〕/g,'');s.killW[w]=(s.killW[w]||0)+1;}}
   if(endTurn(M))break;}}
 doAttack=orig;rnd=Math.random;
 const out={};for(const[m,s]of Object.entries(S)){out[MEM[m][0]]={games:s.n,AP:+(s.ap/s.n).toFixed(1),apt:s.apt,skills:s.sk,ranges:s.range,atkPerTurn:+(s.atk/s.turns).toFixed(2),dmgPerGame:+(s.dmg/s.n).toFixed(1),linkShare:Math.round(s.linkDmg/Math.max(1,s.dmg)*100)+'%',blindShare:Math.round(s.blindDmg/Math.max(1,s.dmg)*100)+'%',faRate:Math.round(s.fa/Math.max(1,s.atk)*100)+'%',recvPerTurn:+(s.recv/s.turns).toFixed(2),kpg:+(s.kills/s.n).toFixed(2),deathRate:Math.round(s.deaths/s.n*100)+'%',byWeapon:Object.fromEntries(Object.entries(s.byW).sort((a,b)=>b[1].dmg-a[1].dmg).slice(0,6).map(([w,o])=>[w,`${o.n}回/${Math.round(o.dmg)}dmg`])),killW:s.killW};}
 return out;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    import sys
    r=pg.evaluate(JS,[250,sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1] else []])
    for k,v in r.items():print(k,json.dumps(v,ensure_ascii=False))
    print('ERR',errs[:3]);b.close()
