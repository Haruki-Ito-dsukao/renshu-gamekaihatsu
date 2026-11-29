import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
N=int(sys.argv[1]);TEAMS=sys.argv[2].split(',')
JS=r"""([N,T])=>{const ids=RW_TEAMS.map(t=>t.id).filter(t=>t!==T),maps=Object.keys(RW_MAPS),R={};
 for(const [name,on] of [['off',0],['on',1]]){Object.assign(AIX,{style:on,styleSd:{P:true}});let pts=0,rank=0,top=0,pd=0,pn=0;
  for(let g=0;g<N;g++){const r0=mulberry32(91000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
   const teams=[T,sh[0],sh[1],sh[2]];rnd=mulberry32(6600+g);
   const M=newRankMatch({teams,map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:8800+g});M.sim=1;
   const st=RW_STYLE[T]||{};const prs=(st.pairs||[]).concat(st.follow||[]);
   for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
    for(const [a,b] of prs){const ua=M.units.find(u=>u.side==='P'&&u.mid===a&&u.alive),ub=M.units.find(u=>u.side==='P'&&u.mid===b&&u.alive);if(ua&&ub){pd+=dist(ua,ub);pn++;}}
    while(M.tick<TICKS&&anyAction(M))stepTick(M);if(endTurn(M))break;}
   rwFinish(M);const my=M.pts.P;const better=sidesOf(M).filter(o=>M.pts[o]>my).length;pts+=my;rank+=better+1;if(!better)top++;}
  R[name]={pts:+(pts/N).toFixed(2),rank:+(rank/N).toFixed(2),top:Math.round(top/N*100)+'%',pairDist:pn?+(pd/pn).toFixed(1):null};}
 rnd=Math.random;Object.assign(AIX,{style:1,styleSd:null});return R;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    for T in TEAMS:print(T,json.dumps(pg.evaluate(JS,[N,T]),ensure_ascii=False),flush=True)
    print('ERR',errs[:3]);b.close()
