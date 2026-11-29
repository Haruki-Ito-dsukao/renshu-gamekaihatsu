import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300)
    r=pg.evaluate("""()=>{const pts={};for(let a=1;a<=11;a++)pts[a]={w:0,d:0,l:0};
      for(let rep=0;rep<3;rep++)for(let a=1;a<=11;a++)for(let b=1;b<=11;b++){if(a===b)continue;const r=__wt.simMatch(1+((a+b+rep)%3),a,b,2).res;
        if(r==='W'){pts[a].w++;pts[b].l++;}else if(r==='L'){pts[a].l++;pts[b].w++;}else{pts[a].d++;pts[b].d++;}}
      return Object.entries(pts).map(([k,v])=>[__wt.TEAMS.find(t=>t.id==k).name,v.w,v.d,v.l,((v.w+v.d*.5)/(v.w+v.d+v.l)).toFixed(2)]).sort((x,y)=>y[4]-x[4]);}""")
    for x in r: print(x)
    b.close()
