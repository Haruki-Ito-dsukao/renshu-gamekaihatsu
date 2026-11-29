import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
TEAM=sys.argv[1];N=int(sys.argv[2])
JS=r"""([TEAM,N])=>{const B=RW_TEAMS.filter(t=>!t.a).map(t=>t.id),maps=Object.keys(RW_MAPS);const U={};const orig=doAttack;
 const uu=m=>U[m]||(U[m]={g:0,k:0,d:0,dmg:0,taken:0,atk:0,hit:0,via:{},kb:{},dt:0});
 doAttack=function(M,a,pl,ev){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'){const s=uu(a.mid);s.atk++;if(x.r==='hit'||x.r==='break'){s.hit++;s.dmg+=x.d||0;uu(byId(M,x.e).mid).taken+=x.d||0;byId(M,x.e)._lh=x.a;byId(M,x.e)._lhN=x.n;}}return r;};
 let pts=0,rank=0;
 for(let g=0;g<N;g++){const r0=mulberry32(55000+g);const sb=B.slice();for(let i=sb.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sb[i],sb[j]]=[sb[j],sb[i]];}
  rnd=mulberry32(700+g);const M=newRankMatch({teams:[TEAM,sb[0],sb[1],sb[2]],map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:900+g,size:31});M.sim=1;
  for(const u of M.units)if(u.side==='P')uu(u.mid).g++;
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);const al=new Set(M.units.filter(u=>u.alive).map(u=>u.uid));while(M.tick<TICKS&&anyAction(M))stepTick(M);
   for(const u of M.units)if(al.has(u.uid)&&!u.alive){if(u.side==='P'){uu(u.mid).d++;uu(u.mid).dt+=M.turn;const k=u._lh&&byId(M,u._lh);if(k){const s=uu(u.mid);s.kb[k.s]=(s.kb[k.s]||0)+1;}}else{const k=u._lh&&byId(M,u._lh);if(k&&k.side==='P'){const s=uu(k.mid);s.k++;s.via[u._lhN]=(s.via[u._lhN]||0)+1;}}}
   if(endTurn(M))break;}
  rwFinish(M);pts+=M.pts.P;rank+=sidesOf(M).filter(o=>M.pts[o]>M.pts.P).length+1;}
 doAttack=orig;rnd=Math.random;const out={};for(const m in U){const s=U[m];if(!s.g)continue;out[MEM[m][0]]={撃破:+(s.k/s.g).toFixed(2),生存:Math.round((1-s.d/s.g)*100)+'%',落ちたターン:s.d?+(s.dt/s.d).toFixed(1):'-',与:+(s.dmg/s.g).toFixed(1),被:+(s.taken/s.g).toFixed(1),命中:Math.round(s.hit/Math.max(1,s.atk)*100)+'%',攻撃:+(s.atk/s.g).toFixed(1),via:s.via,kb:Object.entries(s.kb).sort((a,b)=>b[1]-a[1]).slice(0,4).map(x=>x.join('')).join(' ')};}
 return {pts:+(pts/N).toFixed(2),rank:+(rank/N).toFixed(2),out};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    if len(sys.argv)>3:pg.evaluate(sys.argv[3])
    r=pg.evaluate(JS,[TEAM,N]);print(TEAM,'点',r['pts'],'順位',r['rank'])
    for k,v in r['out'].items():print(' ',k,json.dumps(v,ensure_ascii=False))
    print('ERR',errs[:2]);b.close()
