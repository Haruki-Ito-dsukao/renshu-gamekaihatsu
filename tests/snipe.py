import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
N=int(sys.argv[1]);VARS=json.loads(sys.argv[2])
JS=r"""([N,VARS])=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS),out={};
 const orig=doAttack;
 doAttack=function(M,a,pl,ev,dmg,reg,link){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'&&x.d>0&&x.r!=='miss'){const e=byId(M,x.e);e._lh=x.a;}return r;};
 for(const [name,cfg] of Object.entries(VARS)){
  Object.assign(AIX,{snipeHunt:1,snSd:{P:true},snH:1.2,snIn:4,snApp:.6,snV2:0},cfg);
  let pts=0,rank=0,top=0,snK=0,snD=0,snN=0,snShots=0,moveSum=0,pN=0;
  for(let g=0;g<N;g++){const r0=mulberry32(81000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
   // P はスナイパーのいる部隊から選ぶ
   const withSn=sh.filter(t=>rwTeam(t).m.some(m=>{const u=makeUnit(m,'P','','t',false);return roleOf(u)==='N';}));
   const P=withSn[g%withSn.length];const others=sh.filter(t=>t!==P).slice(0,3);const teams=[P,...others];
   rnd=mulberry32(4400+g);
   const M=newRankMatch({teams,map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:9100+g});M.sim=1;
   const sn=M.units.filter(u=>u.side==='P'&&roleOf(u)==='N');snN+=sn.length;const st0=new Map(sn.map(u=>[u.uid,[u.x,u.y]]));
   for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);const al=new Set(M.units.filter(u=>u.alive).map(u=>u.uid));
     const pos=new Map(sn.map(u=>[u.uid,[u.x,u.y]]));
     while(M.tick<TICKS&&anyAction(M))stepTick(M);
     for(const u of sn){const p=pos.get(u.uid);if(u.alive)moveSum+=Math.hypot(u.x-p[0],u.y-p[1]);}
     for(const u of M.units)if(al.has(u.uid)&&!u.alive){const k=u._lh&&byId(M,u._lh);if(k&&k.side==='P'&&roleOf(k)==='N'&&u.side!=='P')snK++;if(u.side==='P'&&roleOf(u)==='N')snD++;}
     if(endTurn(M))break;}
   rwFinish(M);const my=M.pts.P;const better=sidesOf(M).filter(o=>M.pts[o]>my).length;pts+=my;rank+=better+1;if(!better)top++;}
  out[name]={pts:+(pts/N).toFixed(2),rank:+(rank/N).toFixed(2),top:Math.round(top/N*100)+'%',sniperKillsPerSniper:+(snK/snN).toFixed(2),sniperDeathRate:Math.round(snD/snN*100)+'%',sniperMovePerGame:+(moveSum/snN).toFixed(1)};}
 doAttack=orig;rnd=Math.random;Object.assign(AIX,{snipeHunt:0,snSd:null});return out;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    print(json.dumps(pg.evaluate(JS,[N,VARS]),ensure_ascii=False));print('ERR',errs);b.close()
