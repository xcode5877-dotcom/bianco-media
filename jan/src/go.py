import sys,asyncio,os
from playwright.async_api import async_playwright
ts=[float(x) for x in sys.argv[1:]]
N=456
async def w(b,k,K,fr):
    g=await b.new_page(viewport={'width':1080,'height':1920}); await g.goto('file:///home/claude/reel/r.html'); await g.evaluate("Promise.all([document.fonts.load('900 50px Cairo','خ'),document.fonts.load('900 50px Cairo','1')])")
    for i in fr[k::K]:
        t=i if ts else i/30
        await g.evaluate('t=>render(t)',t); await g.screenshot(path=(f'p_{t}.png' if ts else f'o/{i:04d}.jpg'),**({} if ts else dict(type='jpeg',quality=96)))
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        fr=ts or list(range(N)); K=1 if ts else 4
        await asyncio.gather(*[w(b,k,K,fr) for k in range(K)])
os.makedirs('o',exist_ok=True); asyncio.run(m())
