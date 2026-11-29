import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.click('#hRule button[data-v="2"]');pg.click('#hNext');pg.wait_for_timeout(200);pg.click('#sStart');pg.wait_for_timeout(300)
    k=pg.evaluate("()=>__wt.G.M.units.find(u=>u.mid==='katori').uid")
    pg.click(f'#chips .chip[data-u="{k}"]');pg.wait_for_timeout(80)
    pg.click('.pad button[data-f="chase"]');pg.wait_for_timeout(80)
    info=pg.evaluate("""()=>{const M=__wt.G.M;return M.units.filter(u=>u.side==='E').map(u=>[u.uid,u.x,u.y,u.main,u.sub])}""")
    print(info)
    radar=pg.evaluate("()=>{const M=__wt.G.M;return M.units.filter(u=>u.side==='E'&&u.alive&&u.main!=='bag'&&u.sub!=='bag').map(u=>u.uid)}")
    print('nonbag',radar)
    t=[x for x in info if x[0]==radar[2]][0]
    pg.evaluate("()=>window.scrollTo(0,0)");pg.wait_for_timeout(100)
    box=pg.query_selector('#cv').bounding_box();cs=pg.evaluate("()=>document.querySelector('#cv').clientWidth/__wt.G.M.map.W")
    print('box',box,'cs',cs,'target',t)
    pg.mouse.click(box['x']+(t[1]+.5)*cs, box['y']+(t[2]+.5)*cs);pg.wait_for_timeout(100)
    print('chase now', pg.evaluate(f"()=>__wt.G.M.units.find(x=>x.uid==='{k}').chase"))
    b.close()
