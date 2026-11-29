import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300)
    print(pg.evaluate("""()=>{const M=__wt.newMatch(1,4,7,{lvl:2});const out=[];const seen=new Set();
      for(const u of M.units.filter(u=>u.side==='P')){if(seen.has(u.name))continue;seen.add(u.name);
        const lines=[];
        for(const m of [...new Set(sideChoices(u,'M'))])for(const s of [...new Set(sideChoices(u,'S')),null]){u.main=m;u.sub=s;
          for(const q of profiles(u))lines.push(`${q.n}(${q.sd}) r${q.r} arc${q.arc} pw${(q.pw*DMG).toFixed(1)} ap${pCost(u,q)} acc${q.acc}`);}
        u.main=null;u.sub=null;fixActive(u);
        const sh=['M','S'].map(sd=>{const t=sideChoices(u,sd).find(t=>TRIG[t].k==='shield');return t?guardBase(u,t).toFixed(1):'-'});
        out.push(`${u.name} AP${u.ap} HP${u.maxhp} 回避${u.eva} 技${u.tec} shield ${sh.join('/')} default ${u.main}/${u.sub} help=${!!u.help}\\n  `+[...new Set(lines)].join('\\n  '));}
      return out.join('\\n');}"""))
    # 成績
    print(pg.evaluate("""()=>{let w=0,d=0,l=0;for(let i=0;i<60;i++){const opp=[1,2,3,5,6,7,8,9,10,11][i%10];const r=__wt.simMatch(1+(i%3),4,opp,2).res;if(r==='W')w++;else if(r==='D')d++;else l++;}return {w,d,l};}"""))
    b.close()
