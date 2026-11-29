import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
A=sys.argv[1];B=sys.argv[2];G=int(sys.argv[3])
JS=r"""([A,B,g])=>{const teamOf=mid=>RW_TEAMS.find(t=>t.m.includes(mid)).id;const L=[];
 const orig=doAttack;doAttack=function(M,x,pl,ev){const n=ev.length;const r=orig.apply(this,arguments);for(const e of ev.slice(n))if(e.k==='atk')L.push(`  t${M.tick} ${byId(M,e.a).s}→${byId(M,e.e).s} ${e.n}${e.fa?'(FA)':''} ${e.r} d${e.d||0} 距離${dist(byId(M,e.a),byId(M,e.e)).toFixed(1)} 死角${e.blind?1:0} cost${pl.cost}`);return r;};
 rnd=mulberry32(700+g);
 const M=newRankMatch({teams:[teamOf(A),teamOf(B)],map:'cityD',weather:'sunny',turns:12,lvl:1,seed:g});M.sim=1;
 M.units=M.units.filter(u=>u.mid===A||u.mid===B);const a=M.units.find(u=>u.mid===A),b=M.units.find(u=>u.mid===B);
 a.x=9;a.y=12;b.x=15;b.y=12;a.f=dirTo(1,0);a.f2=a.f;b.f=dirTo(-1,0);b.f2=b.f;startTurn(M);
 for(let t=0;t<8;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
  for(const u of[a,b])L.push(`T${M.turn} ${u.s} (${u.x},${u.y}) hp${u.hp} ap${u.cur} f${u.f}/${u.f2} ${u.main}/${u.sub} mode=${u.aiMode} chase=${u.chase?1:0} kite=${u.kite?1:0} path${u.path.length}`);
  while(M.tick<TICKS&&anyAction(M))stepTick(M);
  for(const u of[a,b])L.push(`  end ${u.s} (${u.x},${u.y}) hp${u.hp} ap残${u.cur}`);
  if(!a.alive||!b.alive)break;endTurn(M);M.over=false;}
 doAttack=orig;rnd=Math.random;L.push(`結果 ${a.s}${a.alive?'生':'落'} ${b.s}${b.alive?'生':'落'}`);return L.join('\n');}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    print(pg.evaluate(JS,[A,B,G]));print('ERR',errs[:2]);b.close()
