import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(N)=>{const ids=RW_TEAMS.map(t=>t.id).filter(t=>t!=='yuba'),maps=Object.keys(RW_MAPS);
 const R={turns:{},hits:{},unguarded:{},fromBehind:{},act:{},ex:[]};const inc=(o,k)=>o[k]=(o[k]||0)+1;
 const orig=doAttack;
 doAttack=function(M,a,pl,ev,dmg,reg,link){const n=ev.length;const r=orig.apply(this,arguments);
  for(const x of ev.slice(n))if(x.k==='atk'){const E=byId(M,x.e);if(E.mid!=='yuba')continue;const md=E.aiMode||'normal';inc(R.hits,md);
   if(x.r==='hit'||x.r==='break'){inc(R.unguarded,md);const A=byId(M,x.a);const ang=Math.atan2(A.y-E.y,A.x-E.x);const off=Math.min(angDiff(ang,fAng(E.f)),angDiff(ang,fAng(E.f2!=null?E.f2:E.f)))*180/Math.PI;if(off>90)inc(R.fromBehind,md);
     if(R.ex.length<6&&md!=='normal')R.ex.push({mode:md,act:E.main+'/'+E.sub,f:E.f,f2:E.f2,attacker:A.name.split(' ')[0],off:Math.round(off),r:x.r,blind:x.blind});}}
  return r;};
 for(let g=0;g<N;g++){const r0=mulberry32(5000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(77+g);const M=newRankMatch({teams:['yuba',sh[0],sh[1],sh[2]],map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:99+g});M.sim=1;const Y=M.units.find(u=>u.mid==='yuba');
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);if(Y.alive){inc(R.turns,Y.aiMode||'normal');inc(R.act,(Y.aiMode||'normal')+':'+Y.main+'/'+Y.sub);}
   while(M.tick<TICKS&&anyAction(M))stepTick(M);if(endTurn(M))break;}}
 doAttack=orig;rnd=Math.random;return R;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    r=pg.evaluate(JS,200)
    for k in ['turns','hits','unguarded','fromBehind']:print(k,json.dumps(r[k],ensure_ascii=False))
    print('act',json.dumps(dict(sorted(r['act'].items(),key=lambda x:-x[1])[:10]),ensure_ascii=False))
    for e in r['ex']:print(json.dumps(e,ensure_ascii=False))
    print('ERR',errs[:3]);b.close()
