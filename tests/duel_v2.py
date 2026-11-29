import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
JS=r"""([A,Bs,N])=>{const out={};
 const teamOf=mid=>RW_TEAMS.find(t=>t.m.includes(mid)).id;
 for(const B of Bs){let wa=0,wb=0,dr=0;
  for(let g=0;g<N;g++){rnd=mulberry32(700+g);
   const tA=teamOf(A),tB=teamOf(B),tB2=tA===tB?RW_TEAMS.find(t=>t.id!==tA).id:tB;
   const M=newRankMatch({teams:[tA,tB2],map:'cityD',weather:'sunny',turns:12,lvl:1,seed:g});M.sim=1;
   const a=M.units.find(u=>u.mid===A&&u.side==='P');let b=M.units.find(u=>u.mid===B&&u.side==='E');
   if(!b){const t=M.units.find(u=>u.side==='E');b=makeUnit(B,'E',t.n,t.uid);}
   M.units=[a,b];
   // 平地の道路で6マス離して向かい合わせ
   const y=12;a.x=9;a.y=y;b.x=15;b.y=y;a.f=dirTo(1,0);a.f2=a.f;b.f=dirTo(-1,0);b.f2=b.f;startTurn(M);
   for(let t=0;t<8;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);while(M.tick<TICKS&&anyAction(M))stepTick(M);if(!a.alive||!b.alive)break;endTurn(M);M.over=false;}
   if(a.alive&&!b.alive)wa++;else if(b.alive&&!a.alive)wb++;else dr++;}
  out[MEM[B][0]]=`${MEM[A][0].split(' ')[0]} ${wa}勝 ${wb}敗 ${dr}分`;}
 rnd=Math.random;return out;}"""
A=sys.argv[1];Bs=sys.argv[2].split(',');PATCH=sys.argv[3] if len(sys.argv)>3 else ''
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    if PATCH:pg.evaluate(PATCH)
    print(json.dumps(pg.evaluate(JS,[A,Bs,100]),ensure_ascii=False));print('ERR',errs[:2]);b.close()
