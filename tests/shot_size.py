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
    print('default size pressed:',pg.evaluate("()=>[...document.querySelectorAll('#hRwSz button')].map(b=>b.dataset.v+':'+b.getAttribute('aria-pressed')).join(' ')"))
    for sz,mp in [('31','cityA'),('37','river')]:
        pg.click(f'#hRwSz button[data-v="{sz}"]');pg.select_option('#hRwMap',mp);pg.click('#hTim button[data-v="0"]')
        pg.click('#hNext');pg.wait_for_timeout(200);print('setup:',pg.inner_text('#sKick'))
        pg.click('#sStart');pg.wait_for_timeout(400)
        print(sz,'map W',pg.evaluate("G.M.map.W"),'cs',pg.evaluate("ui.cs"),'board sw/cw',pg.evaluate("[document.querySelector('#board').scrollWidth,document.querySelector('#board').clientWidth]"))
        pg.screenshot(path=f'./out_size_{sz}.png')
        # select a unit on the far side to test focus scroll
        uid=pg.evaluate("(()=>{const us=G.M.units.filter(u=>u.side==='P'&&u.alive).sort((a,b)=>b.x-a.x);return us[0].uid})()")
        pg.evaluate(f"selectUnit('{uid}')");pg.wait_for_timeout(600)
        print('after focus scrollLeft',pg.evaluate("document.querySelector('#board').scrollLeft"),'unit x',pg.evaluate(f"byId(G.M,'{uid}').x"))
        pg.screenshot(path=f'./out_size_{sz}_focus.png')
        pg.evaluate("ui.speed=3")
        for t in range(3):
            pg.click('#bAutoAll');pg.wait_for_timeout(50);pg.click('#bGo')
            pg.wait_for_function("()=>!document.querySelector('#modal').hidden||(G.M&&G.M.phase==='plan')",timeout=90000);pg.wait_for_timeout(150)
        print('turn',pg.evaluate("G.M.turn"))
        pg.evaluate("show('home')");pg.wait_for_timeout(200)
    print('ERR',errs);b.close()
