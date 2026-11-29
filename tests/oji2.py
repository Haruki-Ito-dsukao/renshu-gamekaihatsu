import json,sys
from playwright.sync_api import sync_playwright
N=int(sys.argv[1]);FILES=sys.argv[2].split(',');VAR=json.loads(sys.argv[3])
JS=r"""([N,on])=>{const ids=RW_TEAMS.map(t=>t.id).filter(t=>t!=='oji'),maps=Object.keys(RW_MAPS);Object.assign(AIX,{style:on,styleSd:{P:true}});
 const R={pts:0,rank:0,top:0,surv:0,turns:0,bagQuiet:0,quiet:0,modes:{},atk:0,atkMix:0,atkBlind:0,kills:0,idle:0};const orig=doAttack;
 doAttack=function(M,a,pl,ev,dmg,reg,link){const n=ev.length;const r=orig.apply(this,arguments);
   for(const x of ev.slice(n))if(x.k==='atk'){const A=byId(M,x.a),E=byId(M,x.e);if(x.d>0&&x.r!=='miss')E._lh=x.a;
     if(A.side==='P'&&(A.mid==='oji'||A.mid==='kurauchi')){R.atk++;if(M.units.some(o=>o.alive&&o.side!==E.side&&o.side!=='P'&&dist(o,E)<=3.5))R.atkMix++;}}return r;};
 for(let g=0;g<N;g++){const r0=mulberry32(91000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(6600+g);const M=newRankMatch({teams:['oji',sh[0],sh[1],sh[2]],map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:8800+g});M.sim=1;
  const OK=M.units.filter(u=>u.side==='P'&&(u.mid==='oji'||u.mid==='kurauchi'));
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);const vP=sideVision(M,'P');
   const pos=new Map();for(const u of OK)if(u.alive){R.turns++;pos.set(u.uid,[u.x,u.y]);const m=u.aiMode||'-';R.modes[m]=(R.modes[m]||0)+1;
     const near=M.units.some(e=>e.alive&&e.side!=='P'&&vP.vis.has(e.uid)&&dist(u,e)<=5);if(!near){R.quiet++;if(isAct(u,'bag'))R.bagQuiet++;}}
   const al=new Set(M.units.filter(u=>u.alive).map(u=>u.uid));let acted=new Set();
   while(M.tick<TICKS&&anyAction(M))stepTick(M);
   for(const u of OK)if(u.alive&&pos.has(u.uid)){const p=pos.get(u.uid);if(p[0]===u.x&&p[1]===u.y&&u.cur>=3)R.idle++;}
   for(const u of M.units)if(al.has(u.uid)&&!u.alive){const k=u._lh&&byId(M,u._lh);if(k&&OK.includes(k))R.kills++;}
   if(endTurn(M))break;}
  rwFinish(M);for(const u of OK)if(u.alive)R.surv++;const my=M.pts.P;const better=sidesOf(M).filter(o=>M.pts[o]>my).length;R.pts+=my;R.rank+=better+1;if(!better)R.top++;}
 doAttack=orig;rnd=Math.random;Object.assign(AIX,{style:1,styleSd:null});
 return {pts:+(R.pts/N).toFixed(2),rank:+(R.rank/N).toFixed(2),top:Math.round(R.top/N*100)+'%',kills:+(R.kills/N).toFixed(2),surv2:+(R.surv/N).toFixed(2),
  bag静かな時:Math.round(R.bagQuiet/Math.max(1,R.quiet)*100)+'%',乱戦への攻撃:Math.round(R.atkMix/Math.max(1,R.atk)*100)+'%',止まった:Math.round(R.idle/Math.max(1,R.turns)*100)+'%',modes:R.modes};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    for F in FILES:
        pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto('file://'+F);pg.wait_for_timeout(300);pg.set_default_timeout(0)
        for name,st in VAR.items():
            pg.evaluate("st=>{RW_STYLE.oji=st;}",st);print(name,json.dumps(pg.evaluate(JS,[N,1]),ensure_ascii=False),flush=True)
        print('ERR',errs[:3]);pg.close()
    b.close()
