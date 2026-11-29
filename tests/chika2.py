import json,sys
from playwright.sync_api import sync_playwright
N=int(sys.argv[1]);SZ=int(sys.argv[2])
JS=r"""([N,SZ])=>{const ids=RW_TEAMS.map(t=>t.id).filter(t=>t!=='tamakoma2'),maps=Object.keys(RW_MAPS);const R={osSurv:0,guard:0,turnsC:0,lead:0,other:0,leadHit:0,chSurv:0,rank:0,top:0,pts:0};const orig=doAttack;
 doAttack=function(M,a,pl,ev){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'){const A=byId(M,x.a);if(A.mid==='chika'&&A.side!=='P'){if(x.r==='lead'){R.lead++;R.leadHit++;}else if(pl&&pl.p&&pl.p.lead)R.lead++;else R.other++;}}return r;};
 for(let g=0;g<N;g++){const r0=mulberry32(91000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(6600+g);const M=newRankMatch({teams:[sh[0],'tamakoma2',sh[1],sh[2]],map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:8800+g,size:SZ});M.sim=1;
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);{const o=M.units.find(u=>u.mid==='osamu');if(o&&o.alive){R.turnsC++;if(o.aiMode==='guard')R.guard++;}}while(M.tick<TICKS&&anyAction(M))stepTick(M);if(endTurn(M))break;}
  rwFinish(M);const c=M.units.find(u=>u.mid==='chika');if(c.alive)R.chSurv++;if(M.units.find(u=>u.mid==='osamu').alive)R.osSurv++;const better=sidesOf(M).filter(o=>M.pts[o]>M.pts.E).length;R.rank+=better+1;if(!better)R.top++;R.pts+=M.pts.E;}
 doAttack=orig;rnd=Math.random;return {玉狛順位:+(R.rank/N).toFixed(2),'1位率':Math.round(R.top/N*100)+'%',点:+(R.pts/N).toFixed(1),千佳の鉛弾:+(R.lead/N).toFixed(1),うち命中:+(R.leadHit/N).toFixed(1),千佳の通常射撃:R.other,千佳生存:Math.round(R.chSurv/N*100)+'%',修生存:Math.round(R.osSurv/N*100)+'%',修が守ったターン:Math.round(R.guard/Math.max(1,R.turnsC)*100)+'%'};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    for F in sys.argv[3].split(','):
        pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto('file://'+F);pg.wait_for_timeout(300);pg.set_default_timeout(0)
        print(F.split('/')[-1],SZ,json.dumps(pg.evaluate(JS,[N,SZ]),ensure_ascii=False),flush=True);print('ERR',errs[:2]);pg.close()
    b.close()
