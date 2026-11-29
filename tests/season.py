import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys,collections
from playwright.sync_api import sync_playwright
S=int(sys.argv[1]);TURNS=int(sys.argv[2]);SZ=int(sys.argv[3]);OUT=sys.argv[4]
JS=r"""([seed,TURNS,SZ])=>{
 // 前シーズン順位と初期ボーナス（原作準拠・玉狛第2は新設で0点）
 const start=['ninomiya','kageura','ikoma','yuba','oji','azuma','katori','suzunari','suwa','arafune','nasu','urushima','kakizaki','tamakoma2'];
 const pts={},met={};start.forEach((t,i)=>{pts[t]=t==='tamakoma2'?0:15-i;met[t]={};});
 const prev=t=>start.indexOf(t);const maps=Object.keys(RW_MAPS);const R=mulberry32(seed);
 const order=()=>start.slice().sort((a,b)=>pts[b]-pts[a]||prev(a)-prev(b));
 const log=[];
 for(let rd=1;rd<=8;rd++){const ord=order();const groups=[ord.slice(0,7),ord.slice(7,14)];const games=[];
  for(const g of groups){let best=null,bs=1e9;
   for(let k=0;k<40;k++){const s=g.slice();for(let i=s.length-1;i>0;i--){const j=Math.floor(R()*(i+1));[s[i],s[j]]=[s[j],s[i]];}
    const parts=[s.slice(0,4),s.slice(4)];let rep=0;for(const p of parts)for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++)rep+=(met[p[i]][p[j]]||0);
    if(rep<bs){bs=rep;best=parts;}}
   games.push(...best);}
  for(const tm of games){for(const a of tm)for(const b of tm)if(a!==b)met[a][b]=(met[a][b]||0)+1;
   rnd=mulberry32((seed*131+rd*17+games.indexOf(tm))>>>0);
   const wx=R()<.7?'sunny':(R()<.5?'storm':'snow');
   const M=newRankMatch({teams:tm,map:maps[Math.floor(R()*maps.length)],weather:wx,turns:TURNS,lvl:1,seed:(seed*7+rd*3+games.indexOf(tm))>>>0,size:SZ});M.sim=1;
   for(let t=0;t<60;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);while(M.tick<TICKS&&anyAction(M))stepTick(M);if(endTurn(M))break;}
   rwFinish(M);for(const sd of sidesOf(M))pts[M.teams[sd]]+=M.pts[sd];}
 }
 rnd=Math.random;const fin=order();return fin.map(t=>[t,pts[t]]);}"""
names={}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    names=pg.evaluate("Object.fromEntries(RW_TEAMS.map(t=>[t.id,t.name]))")
    res=[]
    for s in range(S):
        res.append(pg.evaluate(JS,[1000+s,TURNS,SZ]))
    json.dump({'names':names,'res':res},open(OUT,'w'),ensure_ascii=False)
    print('done',len(res),'ERR',errs[:2]);b.close()
