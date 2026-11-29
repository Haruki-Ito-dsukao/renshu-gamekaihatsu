import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
maps=['cityA','cityB','cityC','cityD','river','factory']
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.click('#hKind button[data-v="rw"]');pg.wait_for_timeout(100)
    pg.screenshot(path='./out_rw_home.png',full_page=True)
    for i,mp in enumerate(maps):
        pg.select_option('#hRwMap',mp);pg.click('#hTim button[data-v="0"]')
        pg.click('#hNext');pg.wait_for_timeout(200)
        if i==0: pg.screenshot(path='./out_rw_setup.png',full_page=True)
        pg.click('#sStart');pg.wait_for_timeout(400)
        pg.evaluate("window.scrollTo(0,0)")
        # reveal all for map check
        pg.evaluate("()=>{ui.fog=null;ui.vis={vis:new Set(G.M.units.filter(u=>u.side!=='P').map(u=>u.uid)),radar:new Set()};draw();}")
        pg.locator('#board').screenshot(path=f'./out_rw_map_{mp}.png')
        if i==0:
            pg.evaluate("()=>{ui.vis=sideVision(G.M,'P');ui.fog=fogFor(G.M,'P');renderBattle();}")
            pg.screenshot(path='./out_rw_battle.png')
            pg.click('#bAutoAll');pg.click('#bGo');pg.evaluate("ui.speed=3")
            pg.wait_for_function("()=>G.M&&G.M.phase==='plan'||!document.querySelector('#modal').hidden",timeout=60000)
            print('after turn1 HUD:',pg.inner_text('.matchup'),'|',pg.inner_text('#hP'),pg.inner_text('#hE'),pg.inner_text('#hTurn'))
        pg.evaluate("()=>{G.M=null;}");pg.evaluate("()=>{show('home');}");pg.wait_for_timeout(100)
    print('ERR',errs);b.close()
