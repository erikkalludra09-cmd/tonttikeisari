import asyncio, json, sys
from playwright.async_api import async_playwright
from pathlib import Path
URL=(Path(__file__).resolve().parent.parent/'index.html').as_uri()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1400,'height':900})
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.on('console',lambda m:errs.append('console:'+m.text) if m.type=='error' else None)
        await pg.goto(URL)
        await pg.wait_for_timeout(500)
        results=[]
        for g in range(12):
            lvl=['easy','normal','hard'][g%3]
            n=2+g%5
            players=[{'name':f'B{k}','tok':['karhu','kettu','pollo','norppa','hirvi','janis'][k],'ai':['easy','normal','hard'][(k+g)%3]} for k in range(n)]
            cfg={'players':players,'set':{'cash':1500,'limit':120 if g%2 else 300,'speed':'testi','auction':g%4!=3,'pot':g%2==0,'go2':g%3==0}}
            await pg.evaluate('cfg=>TK.newGame(cfg)',cfg)
            for _ in range(600):
                st=await pg.evaluate('()=>({over:TK.S.over,round:TK.S.round,err:window.__err||null})')
                if st['over'] or st['err']: break
                await pg.wait_for_timeout(50)
            info=await pg.evaluate('''()=>{const S=TK.S;return {over:S.over,reason:S.reason,round:S.round,err:window.__err||null,
              cash:S.players.map(p=>p.cash),out:S.players.map(p=>p.out),
              neg:S.players.some(p=>p.cash<0),
              houses:S.pr.filter(r=>r&&r.h).length,
              owned:S.pr.filter(r=>r&&r.o>=0).length,
              badOwner:S.pr.some(r=>r&&r.o>=0&&S.players[r.o].out),
              deck:[S.deck.chance.length,S.deck.chest.length],cards:S.players.reduce((s,p)=>s+p.cards.length,0)}}''')
            results.append(info)
            print(g,n,json.dumps(info,ensure_ascii=False))
            if info['err']: print(info['err']); break
        print('ERRORS',errs[:10])
        await b.close()
asyncio.run(main())
