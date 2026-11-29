import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
N=int(sys.argv[1]);VAR=json.loads(sys.argv[2])
JS=r"""([N,ov])=>{const sv=Object.assign({},AIX);Object.assign(AIX,ov);const ids=RW_TEAMS.map(t=>t.id).filter(t=>t!=='suzunari'),maps=Object.keys(RW_MAPS);let ms=0,ks=0,rank=0,mk=0;const orig=doAttack;
 doAttack=function(M,a,pl,ev){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'&&x.d>0&&x.r!=='miss')byId(M,x.e)._lh=x.a;return r;};
 for(let g=0;g<N;g++){const r0=mulberry32(77000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(300+g);const M=newRankMatch({teams:['suzunari',sh[0],sh[1],sh[2]],map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:500+g});M.sim=1;const Mu=M.units.find(u=>u.mid==='murakami');
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);const al=new Set(M.units.filter(u=>u.alive).map(u=>u.uid));while(M.tick<TICKS&&anyAction(M))stepTick(M);
   for(const u of M.units)if(al.has(u.uid)&&!u.alive&&u._lh===Mu.uid)mk++;if(endTurn(M))break;}
  rwFinish(M);if(Mu.alive)ms++;const better=sidesOf(M).filter(o=>M.pts[o]>M.pts.P).length;rank+=better+1;}
 doAttack=orig;Object.assign(AIX,sv);rnd=Math.random;return {村上生存:Math.round(ms/N*100)+'%',村上撃破:+(mk/N).toFixed(2),鈴鳴順位:+(rank/N).toFixed(2)};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    for k,v in VAR.items():print(k,json.dumps(pg.evaluate(JS,[N,v]),ensure_ascii=False),flush=True)
    b.close()
