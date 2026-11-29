import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
    pg.click('#hKind button[data-v="rw"]');pg.wait_for_timeout(100)
    pg.select_option('#hRwTeam','ninomiya');pg.wait_for_timeout(100);pg.click('#hTim button[data-v="0"]')
    pg.click('#hNext');pg.wait_for_timeout(200);pg.click('#sStart');pg.wait_for_timeout(400)
    r=pg.evaluate("""(()=>{const M=G.M;const me=M.units.find(u=>u.side==='P'&&u.alive);
      // 見えない位置にバッグワームの敵を置く
      for(const e of M.units.filter(u=>u.side!=='P')){for(let d=3;d<=6;d++){for(let a=0;a<16;a++){const x=Math.round(me.x+Math.cos(a/16*6.283)*d),y=Math.round(me.y+Math.sin(a/16*6.283)*d);
        if(x<0||y<0||x>=M.map.W||y>=M.map.H||M.map.t[y*M.map.W+x]==='water'||M.units.some(o=>o.alive&&o.x===x&&o.y===y))continue;
        const ox=e.x,oy=e.y;e.x=x;e.y=y;e.main=e.slots.S.includes('bag')?e.main:e.main;e.sub='bag';
        if(e.slots.S.includes('bag')&&!M.units.filter(u=>u.side==='P').some(a=>canSee(M,a,x,y))){ui.vis=sideVision(M,'P');return {me:[me.x,me.y],e:[x,y],name:e.name,alert:ui.vis.alert};}
        e.x=ox;e.y=oy;}}}return null;})()""")
    print(r)
    pg.evaluate("draw()");pg.wait_for_timeout(100)
    if r and r['alert']:
        a=r['alert'][0];pg.evaluate(f"(()=>{{const b=document.querySelector('#board');b.scrollLeft=Math.max(0,{a['x']}*ui.cs-b.clientWidth/2);}})()");pg.wait_for_timeout(200)
        cl=pg.evaluate(f"(()=>{{const c=document.querySelector('#cv').getBoundingClientRect();return [c.left+{a['x']}*ui.cs-70,c.top+{a['y']}*ui.cs-70]}})()")
        pg.screenshot(path='./out_op_alert.png',clip={'x':max(0,cl[0]),'y':max(0,cl[1]),'width':160,'height':160})
    print('ERR',errs);b.close()
