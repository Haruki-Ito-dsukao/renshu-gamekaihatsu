import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""()=>{const out=[];const M=__wt.newRankMatch({teams:['tamakoma2','kageura','arafune','nasu'],map:'cityA',lvl:2,seed:5});
 for(const u of M.units){if(![...u.slots.M,...u.slots.S].some(t=>['egret','ibis','lightning'].includes(t)))continue;
  const row=[u.name,'tr'+u.tr,'atk'+u.atk];for(const t of ['egret','ibis','lightning']){if(!u.slots.M.includes(t)&&!u.slots.S.includes(t))continue;const T=TRIG[t];row.push(T.n+':'+(T.pw(u)*DMG).toFixed(1));}out.push(row.join(' '));}
 return out.join('\\n');}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300)
    print(pg.evaluate(JS));b.close()
