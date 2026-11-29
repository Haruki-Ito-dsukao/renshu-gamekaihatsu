import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch( args=['--no-sandbox'])
    pg = b.new_page(viewport={'width':390,'height':844}, device_scale_factor=2)
    errs=[]
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(GAME_URL); pg.wait_for_timeout(400)
    pg.screenshot(path='./out_s1_home.png', full_page=True)
    pg.click('#hNext'); pg.wait_for_timeout(200)
    pg.screenshot(path='./out_s2_setup.png', full_page=True)
    pg.click('#sStart'); pg.wait_for_timeout(300)
    # tap a cell two rows ahead of selected unit
    box=pg.query_selector('#cv').bounding_box()
    cs=pg.evaluate("()=>{return {cs:document.querySelector('#cv').clientWidth/__wt.G.M.map.W, u:(()=>{const M=__wt.G.M;const u=M.units.find(x=>x.side==='P'&&x.alive);return [u.x,u.y,u.uid]})()}}")
    c=cs['cs']; ux,uy,uid=cs['u']
    pg.mouse.click(box['x']+(ux+0.5)*c, box['y']+(uy+0.5)*c); pg.wait_for_timeout(100)
    pg.mouse.click(box['x']+(ux+0.5)*c, box['y']+(uy-3+0.5)*c); pg.wait_for_timeout(200)
    print('path', pg.evaluate("(id)=>__wt.G.M.units.find(u=>u.uid===id).path", uid))
    pg.click('#bAutoAll'); pg.wait_for_timeout(200)
    pg.screenshot(path='./out_s3_plan.png', full_page=True)
    pg.click('#bGo'); pg.wait_for_timeout(2500)
    pg.screenshot(path='./out_s4_exec.png', full_page=True)
    # speed through: click speed and wait until plan phase of turn 2
    pg.click('#bSpeed')
    for i in range(60):
        ph=pg.evaluate("()=>__wt.G.M&&__wt.G.M.phase+':'+__wt.G.M.turn")
        if ph.startswith('plan') and not ph.endswith(':1'): break
        pg.wait_for_timeout(250)
    print('phase', ph)
    pg.screenshot(path='./out_s5_turn2.png', full_page=True)
    print('ERRS', errs)
    b.close()
