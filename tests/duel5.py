import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS=r"""()=>{rnd=mulberry32(700);const teamOf=mid=>RW_TEAMS.find(t=>t.m.includes(mid)).id;
 const op=planUnit;planUnit=function(M,u){const r=op.apply(this,arguments);if(u.mid==='kageura'&&M.turn<=4)window.__L.push(`plan T${M.turn} dest${r.dest} f${r.f} path${r.path.length} main${r.main}/${r.sub} near${r.near}`);return r;};window.__L=[];
 const M=newRankMatch({teams:[teamOf('kageura'),teamOf('tsuji')],map:'cityD',weather:'sunny',turns:12,lvl:1,seed:0});M.sim=1;
 M.units=M.units.filter(u=>u.mid==='kageura'||u.mid==='tsuji');const a=M.units.find(u=>u.mid==='kageura'),b=M.units.find(u=>u.mid==='tsuji');
 a.x=9;a.y=12;b.x=15;b.y=12;a.f=dirTo(1,0);a.f2=a.f;b.f=dirTo(-1,0);b.f2=b.f;startTurn(M);const L=[];
 const orig=doAttack;doAttack=function(M,x,pl,ev){const n=ev.length;const r=orig.apply(this,arguments);for(const e of ev.slice(n))if(e.k==='atk')L.push(`T${M.turn}.${M.tick} ${byId(M,e.a).name.split(' ')[0]}→${byId(M,e.e).name.split(' ')[0]} ${e.n} d=${dist(byId(M,e.a),byId(M,e.e)).toFixed(1)} ${e.r}${e.d?'-'+e.d:''}${e.blind?' 死角':''} [${x.main}/${x.sub}]`);return r;};
 for(let t=0;t<8;t++){if(t===1||t===2){const v=sideVision(M,a.side);L.push('known影:'+JSON.stringify(knownFoes(M,a.side,v).map(k=>[k.x,k.y,k.vis,!!k.fake,!!k.old])));}for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);L.push(`--T${M.turn} 影 ${a.x},${a.y} f${a.f}/${a.f2} cur${a.cur} st${a.aiStage} ${a.main}/${a.sub} | 辻 ${b.x},${b.y} f${b.f}/${b.f2} cur${b.cur} st${b.aiStage} ${b.main}/${b.sub} fA=${JSON.stringify(bestAttack(M,a,sideVision(M,a.side)))} fB=${JSON.stringify(bestAttack(M,b,sideVision(M,b.side)))}`.slice(0,400));
  while(M.tick<TICKS&&anyAction(M)){stepTick(M);if(M.turn===2&&M.tick<=3)L.push(`  tick${M.tick} 影 f${a.f}/${a.f2} cur${a.cur} chase${a.chase} | 辻 f${b.f}/${b.f2} cur${b.cur} chase${b.chase}`);}if(M.turn===2)L.push('anyAction='+anyAction(M)+' tick='+M.tick);if(!a.alive||!b.alive)break;endTurn(M);M.over=false;}
 doAttack=orig;rnd=Math.random;planUnit=op;L.push(...window.__L);L.push(`end 影 ${a.alive} hp${a.hp} 辻 ${b.alive} hp${b.hp}`);return L.join('\n');}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300)
    print(pg.evaluate(JS));b.close()
