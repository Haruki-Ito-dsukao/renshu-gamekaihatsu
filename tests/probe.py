import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
TEAM=sys.argv[1];N=int(sys.argv[2]);VAR=json.loads(sys.argv[3])
JS=r"""([N,TEAM])=>{const ids=RW_TEAMS.map(t=>t.id).filter(t=>t!==TEAM),maps=Object.keys(RW_MAPS);const R={pts:0,rank:0,top:0,kills:0,sb:0,lost:0,mk:{}};const orig=doAttack;
 doAttack=function(M,a,pl,ev){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'&&(x.r==='hit'||x.r==='break'))byId(M,x.e)._lh=x.a;return r;};
 for(let g=0;g<N;g++){const r0=mulberry32(91000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(6600+g);const M=newRankMatch({teams:[TEAM,sh[0],sh[1],sh[2]],map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:8800+g,size:31});M.sim=1;
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);const al=new Set(M.units.filter(u=>u.alive).map(u=>u.uid));while(M.tick<TICKS&&anyAction(M))stepTick(M);
   for(const u of M.units)if(al.has(u.uid)&&!u.alive){const k=u._lh&&byId(M,u._lh);if(k&&k.side==='P'&&u.side!=='P')R.mk[k.mid]=(R.mk[k.mid]||0)+1;}
   if(endTurn(M))break;}
  rwFinish(M);const my=M.pts.P;const better=sidesOf(M).filter(o=>M.pts[o]>my).length;R.pts+=my;R.rank+=better+1;if(!better)R.top++;if(M.surv==='P')R.sb++;R.lost+=M.units.filter(u=>u.side==='P'&&!u.alive).length;}
 doAttack=orig;rnd=Math.random;const mk={};for(const k in R.mk)mk[MEM[k][0].split(' ')[0]]=+(R.mk[k]/N).toFixed(2);
 return {点:+(R.pts/N).toFixed(2),順位:+(R.rank/N).toFixed(2),'1位':Math.round(R.top/N*100)+'%',生存点:Math.round(R.sb/N*100)+'%',落とされ:+(R.lost/N).toFixed(2),撃破:mk};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    for name,code in VAR.items():
        pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
        if code:pg.evaluate(code)
        print(name,json.dumps(pg.evaluate(JS,[N,TEAM]),ensure_ascii=False),'ERR',errs[:1],flush=True);pg.close()
    b.close()
