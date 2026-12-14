import asyncio
from playwright.async_api import async_playwright
from pathlib import Path
URL=(Path(__file__).resolve().parent.parent/'index.html').as_uri()
async def run(pg,scheme,w,h,tag):
    await pg.set_viewport_size({'width':w,'height':h})
    await pg.emulate_media(color_scheme=scheme)
    await pg.goto(URL); await pg.wait_for_timeout(400)
    if tag=='desk-light': await pg.screenshot(path=f'setup-{tag}.png')
    await pg.click('#go')
    await pg.evaluate("()=>{TK.S.set.speed='testi'}")
    # play: human always buys and ends; until round 9
    for _ in range(400):
        await pg.wait_for_timeout(15)
        st=await pg.evaluate("()=>({k:TK.UI.wait&&TK.UI.wait.kind,r:TK.S.round})")
        if st['r']>=9 and st['k']=='roll': break
        k=st['k']
        if k in('roll','end','card','buy','tradeAsk'): await pg.evaluate("()=>TK.act(true)")
        elif k=='jail': await pg.evaluate("()=>TK.act('roll')")
        elif k=='auction': await pg.evaluate("()=>TK.act(null)")
        elif k=='debt': await pg.evaluate("()=>TK.act('pay')")
    await pg.evaluate("()=>{TK.S.set.speed='normaali'}")
    await pg.wait_for_timeout(500)
    await pg.screenshot(path=f'game-{tag}.png',full_page=(w<600))
    await pg.locator('#board .tl').nth(24).click(); await pg.wait_for_timeout(200)
    await pg.screenshot(path=f'prop-{tag}.png')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await run(pg,'light',1400,900,'desk-light')
        await run(pg,'dark',1400,900,'desk-dark')
        await run(pg,'light',390,844,'mobile')
        await b.close()
asyncio.run(main())
