import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.click('#hRule button[data-v="2"]');pg.click('#hNext');pg.wait_for_timeout(200);pg.click('#sStart');pg.wait_for_timeout(300)
    print('map H', pg.evaluate("()=>__wt.G.M.map.H"))
    k=pg.evaluate("()=>__wt.G.M.units.find(u=>u.mid==='katori').uid")
    pg.click(f'#chips .chip[data-u="{k}"]');pg.wait_for_timeout(80)
    pg.click('.pad button[data-f="chase"]');pg.wait_for_timeout(80)
    print('chase', pg.evaluate(f"()=>__wt.G.M.units.find(x=>x.uid==='{k}').chase"), '|', pg.inner_text('.apline'))
    # tap a radar blip to switch target
    tgt=pg.evaluate("()=>{const M=__wt.G.M;const e=M.units.filter(u=>u.side==='E'&&u.alive&&!u.main?.includes('bag')&&u.sub!=='bag')[3];return [e.uid,e.x,e.y]}")
    box=pg.query_selector('#cv').bounding_box();cs=pg.evaluate("()=>document.querySelector('#cv').clientWidth/__wt.G.M.map.W")
    pg.mouse.click(box['x']+(tgt[1]+.5)*cs, box['y']+(tgt[2]+.5)*cs);pg.wait_for_timeout(100)
    print('chase after tap', pg.evaluate(f"()=>__wt.G.M.units.find(x=>x.uid==='{k}').chase"), 'expected', tgt[0])
    o=pg.evaluate("()=>__wt.G.M.units.find(u=>u.mid==='osamu').uid")
    pg.click(f'#chips .chip[data-u="{o}"]');pg.wait_for_timeout(80)
    pg.click('.tchip[data-slot="main"][data-t="spider"]');pg.wait_for_timeout(80)
    pg.locator('#uCard').screenshot(path='./out_c_osamu_spider.png')
    pg.click('#bGo');pg.click('#bSpeed')
    for i in range(150):
        if pg.evaluate("()=>__wt.G.M.phase+__wt.G.M.turn")=='plan3':break
        if pg.evaluate("()=>__wt.G.M.phase")=='plan' and pg.evaluate("()=>__wt.G.M.turn")==2:
            pg.click('#bAutoAll');pg.click('#bGo')
        pg.wait_for_timeout(120)
    pg.locator('#board').screenshot(path='./out_board_t3.png')
    print('webs', pg.evaluate("()=>Object.keys(__wt.G.M.webs||{}).length"), 'turn', pg.evaluate("()=>__wt.G.M.phase+__wt.G.M.turn"), 'ERRS', errs)
    b.close()
