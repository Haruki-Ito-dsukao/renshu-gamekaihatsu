import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS=r"""()=>{const met=Object.keys(MEM).filter(k=>MEM[k][3].concat(MEM[k][4]).includes('meteora')).map(k=>MEM[k][0]);
 const spd=Object.keys(MEM).filter(k=>MEM[k][3].concat(MEM[k][4]).includes('spider')).map(k=>MEM[k][0]);
 let cuts=0,cells=0,atks=0,sample=null;const orig=doAttack;
 doAttack=function(M,a,pl,ev,dmg,reg,link){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'&&x.web){cuts++;cells+=x.web;if(!sample)sample=`${byId(M,x.a).name}→${byId(M,x.e).name} ${x.n} ${x.r} web${x.web} webs left:${Object.keys(M.webs).length}`;}return r;};
 const teams=[['tamakoma2','ninomiya','oji','katori'],['tamakoma2','oji','kageura','suzunari']];
 for(let g=0;g<60;g++)simRank({teams:teams[g%2],map:['cityA','cityB','river','factory'][g%4],weather:'sunny',turns:12,lvl:1,seed:g});
 doAttack=orig;return {met,spd,games:60,cuts,cells,sample};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    print(pg.evaluate(JS));print('ERR',errs);b.close()
