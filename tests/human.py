import asyncio, json, random
from playwright.async_api import async_playwright
from pathlib import Path
URL=(Path(__file__).resolve().parent.parent/'index.html').as_uri()
random.seed(3)
async def click(pg,sel):
    try:
        loc=pg.locator(sel).first
        if await loc.count()==0: return False
        if not await loc.is_enabled(timeout=500): return False
        await loc.click(timeout=1500); return True
    except Exception:
        return False
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1300,'height':900})
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(300)
        # start via setup UI: 2 humans + 2 bots
        await pg.select_option('#pt1','')
        await pg.fill('#pn1','Liisa')
        await pg.select_option('#oSpd','nopea')
        await pg.click('#go')
        await pg.evaluate("()=>{TK.S.set.speed='testi'}")
        counts={}
        for step in range(2500):
            await pg.wait_for_timeout(25)
            st=await pg.evaluate("()=>({k:TK.UI.wait&&TK.UI.wait.kind,over:TK.S.over,err:window.__err||null,modal:TK.UI.modal&&TK.UI.modal.kind})")
            if st['err'] or st['over']: break
            k=st['k']; counts[k]=counts.get(k,0)+1
            if st['modal'] in ('prop','trade','rules') : await click(pg,'#box [data-close]'); continue
            if k=='roll': await click(pg,'#acts [data-a=roll]')
            elif k=='jail': await click(pg,random.choice(['#acts [data-a=j-roll]','#acts [data-a=j-pay]','#acts [data-a=j-card]'])) or await click(pg,'#acts [data-a=j-roll]')
            elif k=='buy': await click(pg,'#acts [data-a=buy]') if random.random()<.7 else await click(pg,'#acts [data-a=nobuy]')
            elif k=='card': await click(pg,'#cardv [data-a=ok]')
            elif k=='auction':
                bs=await pg.query_selector_all('#box [data-bid]:not([disabled])')
                if bs: await random.choice(bs).click()
            elif k=='tradeAsk': await click(pg,'#box [data-ta="%d"]'%random.randint(0,1)); counts['ta_done']=counts.get('ta_done',0)+1
            elif k=='end':
                r=random.random()
                if r<.25:
                    # try trade
                    await click(pg,'#bTrade'); await pg.wait_for_timeout(30)
                    opts=await pg.query_selector_all('#box [data-to]')
                    if opts: await random.choice(opts).click()
                    cbs=await pg.query_selector_all('#box input[type=checkbox]')
                    for cb in random.sample(cbs,min(2,len(cbs))): await cb.check()
                    await pg.fill('#tCg',str(random.choice([0,50,200])))
                    await click(pg,'#tGo'); await pg.wait_for_timeout(30)
                    if await pg.query_selector('#box [data-tc]'):
                        await click(pg,'#box [data-tc="%d"]'%random.randint(0,1)); counts['hh_trade']=counts.get('hh_trade',0)+1
                    res=await pg.inner_text('#box') if await pg.query_selector('#box .res') else ''
                    if 'hyväksyi' in res: counts['trade_ok']=counts.get('trade_ok',0)+1
                    await click(pg,'#box [data-close]')
                elif r<.5:
                    # open own tiles and try build / mortgage
                    me=await pg.evaluate("()=>TK.S.turn")
                    mine=await pg.evaluate("me=>TK.S.pr.map((r,i)=>r&&r.o===me?i:-1).filter(i=>i>=0)",me)
                    if mine:
                        i=random.choice(mine)
                        await click(pg,f'#board .tl >> nth={i}'); await pg.wait_for_timeout(30)
                        for a in ['b','u','b','b']:
                            if await click(pg,f'#box [data-mg={a}]'): counts['mg_'+a]=counts.get('mg_'+a,0)+1
                        await click(pg,'#box [data-close]')
                await click(pg,'#acts [data-a=end]')
            elif k=='debt':
                d=await pg.evaluate("()=>TK.UI.wait.data.p")
                mine=await pg.evaluate("me=>TK.S.pr.map((r,i)=>r&&r.o===me&&!r.m?i:-1).filter(i=>i>=0)",d)
                tiles=await pg.query_selector_all('#board .tl')
                for i in mine[:6]:
                    
                    try:
                        await pg.locator("#board .tl").nth(i).click(timeout=2000)
                    except Exception as e:
                        dbg=await pg.evaluate("()=>({m:TK.UI.modal&&TK.UI.modal.kind,w:TK.UI.wait&&TK.UI.wait.kind,pi:TK.UI.pi})")
                        print('DEBUG debt tile click failed',dbg,(await pg.inner_text('#box'))[:300]); raise
                    await pg.wait_for_timeout(20)
                    await click(pg,'#box [data-mg=s]'); await click(pg,'#box [data-mg=m]'); await click(pg,'#box [data-close]')
                    if await click(pg,'#acts [data-a=pay]'): counts['debt_paid']=counts.get('debt_paid',0)+1; break
                else:
                    if not await click(pg,'#acts [data-a=pay]'):
                        await click(pg,'#acts [data-a=bk]'); await pg.wait_for_timeout(30); await click(pg,'#acts [data-a=bk]'); counts['bk']=counts.get('bk',0)+1
        info=await pg.evaluate('''()=>{const S=TK.S;return {over:S.over,round:S.round,err:window.__err||null,cash:S.players.map(p=>p.cash),out:S.players.map(p=>p.out),neg:S.players.some(p=>p.cash<0),houses:S.pr.reduce((s,r)=>s+(r?r.h:0),0)}}''')
        print(json.dumps(info,ensure_ascii=False)); print(counts); print('pageerrors',errs[:5])
        await b.close()
asyncio.run(main())
