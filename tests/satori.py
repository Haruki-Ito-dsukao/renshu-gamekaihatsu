import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(N)=>{const B=RW_TEAMS.filter(t=>!t.a).map(t=>t.id),maps=Object.keys(RW_MAPS);const C={turns:0,twinPlan:0,modes:{},atk:{}};const orig=doAttack;
 doAttack=function(M,a,pl,ev){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'&&a.mid==='satori'){C.atk[x.n]=(C.atk[x.n]||0)+1;}return r;};
 for(let g=0;g<N;g++){const r0=mulberry32(55000+g);const sb=B.slice();for(let i=sb.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sb[i],sb[j]]=[sb[j],sb[i]];}
  rnd=mulberry32(700+g);const M=newRankMatch({teams:['arashiyama',sb[0],sb[1],sb[2]],map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:900+g,size:31});M.sim=1;const S=M.units.find(u=>u.mid==='satori');
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);if(S.alive){C.turns++;const k=S.main+'/'+S.sub;C.modes[k]=(C.modes[k]||0)+1;}
   while(M.tick<TICKS&&anyAction(M))stepTick(M);if(endTurn(M))break;}}
 doAttack=orig;rnd=Math.random;return C;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    print(json.dumps(pg.evaluate(JS,40),ensure_ascii=False));print('ERR',errs[:3]);b.close()
