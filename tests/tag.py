import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS=r"""()=>{let c={atk:0,sup:0,warn:0,foc:0};const orig=doAttack;
doAttack=function(M,a,pl,ev,dmg,reg,link){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'){c.atk++;if(x.sup)c.sup++;if(x.warn)c.warn++;if(x.foc)c.foc++;}return r;};
for(let g=0;g<40;g++)simRank({teams:['tamakoma2','ninomiya','kageura','ikoma'],map:'cityA',weather:'sunny',turns:10,lvl:1,seed:g});
const e={atk:0,sup:0};doAttack=function(M,a,pl,ev,dmg,reg,link){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'){e.atk++;if(x.sup||x.warn||x.foc)e.sup++;}return r;};
for(let g=0;g<10;g++)simMatch(1,TEAMS[g%TEAMS.length].id,TEAMS[(g+1)%TEAMS.length].id,1);
doAttack=orig;return {rw:c,exam:e};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    print(pg.evaluate(JS));b.close()
