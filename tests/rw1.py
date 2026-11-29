import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""()=>{const W=__wt;const ids=W.RW_TEAMS.map(t=>t.id);const maps=Object.keys(W.RW_MAPS);const out={games:0,byMap:{},surv:0,kills:0,teamPts:{},teamN:{},turnsEnd:{},errs:[]};
 for(let i=0;i<120;i++){const n=3+(i%2);const sh=ids.slice().sort(()=>Math.random()-.5).slice(0,n);const mp=maps[i%maps.length];
  try{const r=W.simRank({teams:sh,map:mp,weather:['sunny','storm','snow'][i%3],lvl:2,seed:1000+i});out.games++;
   const tot=r.rows.reduce((a,x)=>a+x.pts,0);out.kills+=tot;if(r.rows.some(x=>x.surv))out.surv++;
   const b=out.byMap[mp]=out.byMap[mp]||{g:0,pts:0,alive:0};b.g++;b.pts+=tot;b.alive+=r.rows.reduce((a,x)=>a+x.alive,0);
   for(const x of r.rows){out.teamPts[x.team]=(out.teamPts[x.team]||0)+x.pts;out.teamN[x.team]=(out.teamN[x.team]||0)+1;}}
  catch(e){out.errs.push(String(e.stack).slice(0,300));if(out.errs.length>3)break;}}
 const tp={};for(const k in out.teamPts)tp[k]=(out.teamPts[k]/out.teamN[k]).toFixed(2);out.teamPts=tp;delete out.teamN;
 for(const k in out.byMap){const b=out.byMap[k];out.byMap[k]=`pts${(b.pts/b.g).toFixed(1)} alive${(b.alive/b.g).toFixed(1)}`;}
 return out;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL); pg.wait_for_timeout(300)
    import json;print(json.dumps(pg.evaluate(JS),ensure_ascii=False,indent=1)); print('ERR',errs); b.close()
