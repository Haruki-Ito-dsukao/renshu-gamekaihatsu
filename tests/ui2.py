import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.click('#hNext');pg.wait_for_timeout(150);pg.click('#sStart');pg.wait_for_timeout(300)
    uid=pg.evaluate("()=>__wt.G.M.units.find(u=>u.mid==='katori').uid")
    pg.click(f'#chips .chip[data-u="{uid}"]');pg.wait_for_timeout(100)
    pg.click('.stance button[data-st="fa"]');pg.wait_for_timeout(150)
    print('FA', pg.evaluate("(id)=>{const u=__wt.G.M.units.find(x=>x.uid===id);return [u.main,u.sub]}",uid))
    pg.locator('#uCard').screenshot(path='./out_c_fa.png')
    pg.click('.stance button[data-st="fg"]');pg.wait_for_timeout(150)
    print('FG', pg.evaluate("(id)=>{const u=__wt.G.M.units.find(x=>x.uid===id);return [u.main,u.sub]}",uid))
    pg.locator('#uCard').screenshot(path='./out_c_fg.png')
    pg.click('.stance button[data-st="n"]');pg.wait_for_timeout(100)
    print('N', pg.evaluate("(id)=>{const u=__wt.G.M.units.find(x=>x.uid===id);return [u.main,u.sub]}",uid))
    # play a turn to ensure exec path ok with FA chosen
    pg.click('.stance button[data-st="fa"]'); pg.click('#bAutoAll'); pg.click('#bGo'); pg.click('#bSpeed')
    for i in range(80):
        if pg.evaluate("()=>__wt.G.M.phase+__wt.G.M.turn")=='plan2':break
        pg.wait_for_timeout(150)
    print('turn', pg.evaluate("()=>__wt.G.M.phase+__wt.G.M.turn"), 'ERRS', errs)
    b.close()
