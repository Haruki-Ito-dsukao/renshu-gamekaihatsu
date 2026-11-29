import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""()=>{const W=__wt;const M=W.newMatch(1,7,9,{});const o=M.units.find(u=>u.mid==='osamu');
 o.main='spider';o.sub='asteroid';o.path=[];o.chase=null;
 const ev=W.stepTick(M);
 const live=W.G?null:null;
 let setCount=0;
 for(let i=0;i<30;i++){const M2=W.newMatch(1,7,9,{lvl:2});W.aiPlan(M2,'P',2);for(const u of M2.units)if(u.main==='spider'||u.sub==='spider')setCount++;}
 return {webs:M.webs,ev:ev.filter(e=>e.k==='wire'),main:o.main,sub:o.sub,cur:o.cur,setCount};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']);pg=b.new_page()
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    print(pg.evaluate(JS)); print(errs); b.close()
