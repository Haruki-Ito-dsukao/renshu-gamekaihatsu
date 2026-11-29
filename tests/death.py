import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
JS=r"""([N,T,mid])=>{const ids=RW_TEAMS.map(t=>t.id).filter(t=>t!==T),maps=Object.keys(RW_MAPS);
 const R={games:0,deaths:0,byRole:{},byKind:{},fa:0,blind:0,mode:{},turn:{},hitsTaken:{},attackersInTurn:{}};const inc=(o,k)=>o[k]=(o[k]||0)+1;
 const orig=doAttack;
 doAttack=function(M,a,pl,ev,dmg,reg,link){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'){const E=byId(M,x.e);if(E.mid===mid&&x.d>0&&x.r!=='miss'){E._lk={role:roleOf(a),kind:x.kind,blind:x.blind,fa:isAtk(E.main)&&isAtk(E.sub),mode:E.aiMode||'-',name:a.name.split(' ')[0]};E._atk=E._atk||new Set();E._atk.add(a.uid);inc(R.hitsTaken,x.kind+(x.blind?'(死角)':''));}}return r;};
 for(let g=0;g<N;g++){const r0=mulberry32(27000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(55+g);const M=newRankMatch({teams:[T,sh[0],sh[1],sh[2]],map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:66+g});M.sim=1;R.games++;const U=M.units.find(u=>u.mid===mid);
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);const was=U.alive;U._atk=new Set();while(M.tick<TICKS&&anyAction(M))stepTick(M);
   if(was&&!U.alive){R.deaths++;const k=U._lk||{};inc(R.byRole,k.role);inc(R.byKind,k.kind+(k.blind?'(死角)':''));if(k.fa)R.fa++;inc(R.mode,k.mode);inc(R.turn,M.turn);inc(R.attackersInTurn,U._atk.size);}
   if(endTurn(M))break;}}
 doAttack=orig;rnd=Math.random;R.deathRate=Math.round(R.deaths/R.games*100)+'%';return R;}"""
T,mid=sys.argv[1],sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    print(json.dumps(pg.evaluate(JS,[250,T,mid]),ensure_ascii=False));b.close()
