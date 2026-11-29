import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.click('#hNext');pg.wait_for_timeout(200);pg.click('#sStart');pg.wait_for_timeout(300)
    # engine check
    r=pg.evaluate("""()=>{const M=__wt.G.M;const u=M.units.find(x=>x.side==='P'&&x.name.startsWith('諏訪'));
      u.main='sg_ast';u.sub='shield';u.f=2;u.f2=5;const L={x:u.x-2,y:u.y+2},R={x:u.x+2,y:u.y};
      return {f:[u.f,u.f2],guardFromLowerLeft:guardOne(u,L,'S'),guardFromRight:guardOne(u,R,'S'),awareLL:aware(u,L),awareR:aware(u,R),awareUp:aware(u,{x:u.x,y:u.y-3})};}""")
    print(r)
    us=pg.evaluate("()=>__wt.G.M.units.filter(u=>u.side==='P').map(u=>[u.uid,u.name])")
    uid=[x for x in us if x[1].startswith('諏訪')][0][0]
    pg.click(f'#chips .chip[data-u="{uid}"]');pg.wait_for_timeout(100)
    pg.click('.stance button[data-st="n"]');pg.wait_for_timeout(100)
    pg.click('.pad button[data-f="2"]');pg.wait_for_timeout(80)
    pg.click('.facesel button[data-fs="S"]');pg.wait_for_timeout(80)
    pg.click('.pad button[data-f="5"]');pg.wait_for_timeout(80)
    print(pg.evaluate(f"()=>{{const u=__wt.G.M.units.find(x=>x.uid==='{uid}');return [u.main,u.sub,u.f,u.f2]}}"))
    pg.locator('#uCard').screenshot(path='./out_c_face.png')
    pg.evaluate("window.scrollTo(0,0)");pg.wait_for_timeout(100)
    pg.locator('#cv').screenshot(path='./out_b_face.png')
    pg.click('.facesel button[data-fs="B"]');pg.wait_for_timeout(80);pg.click('.pad button[data-f="0"]');pg.wait_for_timeout(80)
    print('relinked',pg.evaluate(f"()=>{{const u=__wt.G.M.units.find(x=>x.uid==='{uid}');return [u.f,u.f2]}}"))
    print('ERR',errs);b.close()
