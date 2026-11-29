import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
P=json.loads(sys.argv[3]) if len(sys.argv)>3 else ['kageura','murakami','kuga','hyuse','ikoma']
JS=r"""([P,N,cfg])=>{for(const[k,v]of Object.entries(cfg))Object.assign(window[k]||eval(k),v);
 const teamOf=mid=>RW_TEAMS.find(t=>t.m.includes(mid)).id;const W={},G={};for(const a of P){if(a==='|')continue;W[a]=0;G[a]=0;}const pair={};
 const SS=P.slice(0,P.indexOf('|')),AA=P.slice(P.indexOf('|')+1);for(let i=0;i<SS.length;i++)for(let j=0;j<AA.length;j++){const A=SS[i],B=AA[j];let wa=0,wb=0,dr=0;
  for(let g=0;g<N;g++){rnd=mulberry32(4100+g*7+i*31+j);const flip=g%2;
   const M=newRankMatch({teams:[teamOf(A),teamOf(B)],map:'cityD',weather:'sunny',turns:12,lvl:1,seed:g});M.sim=1;
   M.units=M.units.filter(u=>u.mid===A||u.mid===B);const a=M.units.find(u=>u.mid===A),b=M.units.find(u=>u.mid===B);
   const y=12;const [xa,xb]=flip?[15,10]:[10,15];a.x=xa;a.y=y;b.x=xb;b.y=y;a.f=dirTo(xb-xa,0);a.f2=a.f;b.f=dirTo(xa-xb,0);b.f2=b.f;startTurn(M);
   for(let t=0;t<10;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);while(M.tick<TICKS&&anyAction(M))stepTick(M);if(!a.alive||!b.alive)break;endTurn(M);M.over=false;}
   if(a.alive&&!b.alive)wa++;else if(b.alive&&!a.alive)wb++;else dr++;}
  pair[MEM[A][0].split(' ')[0]+'-'+MEM[B][0].split(' ')[0]]=`${wa}-${wb}(分${dr})`;W[A]+=wa;W[B]+=wb;G[A]+=wa+wb;G[B]+=wa+wb;}
 rnd=Math.random;const share={};const tot=Object.values(W).reduce((a,b)=>a+b,0);for(const a of P.filter(x=>x!=='|'))share[MEM[a][0].split(' ')[0]]=Math.round(W[a]/Math.max(1,tot)*100)+'%';
 return {pair,share};}"""
cfg=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
N=int(sys.argv[2]) if len(sys.argv)>2 else 60
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    r=pg.evaluate(JS,[P,N,cfg]);print(json.dumps(r,ensure_ascii=False));print('ERR',errs[:2]);b.close()
