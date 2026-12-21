import asyncio,base64,os
from playwright.async_api import async_playwright
S=os.path.dirname(os.path.abspath(__file__)); I=S+'/in/bianco/350/input/'
u=lambda p,m:'data:%s;base64,'%m+base64.b64encode(open(p,'rb').read()).decode()
ff=''.join("@font-face{font-family:C;font-weight:%d;src:url(%s);unicode-range:%s}"%(w,u(f'{S}/node_modules/@fontsource/cairo/files/cairo-{s}-{w}-normal.woff2','font/woff2'),r) for w in(300,400,700) for s,r in(('arabic','U+0600-06FF,U+FE70-FEFF'),('latin','U+0000-00FF,U+2000-206F')))
logo=u('/home/claude/nmd-hub/brand/bianco/logo.png','image/png')
SL=[('17',150,'بيت بيركا · تصميم وتنفيذ بيانكو','وين بيخلص المطبخ…<br><b>ووين بيبلّش الصالون؟</b>'),
('05',0,'جزيرة وحدة','جهة للشغل…<br><b>وجهة للقعدة</b>'),
('13',0,'من جهة المطبخ','<b>جوارير على طول الجزيرة</b><br>وكل إشي إله مكان'),
('01',60,'على طريق الصالون','ركن قهوة بضو مخفي،<br><b>بنفس لون الخزاين</b>'),
('19',0,'وبالصالون نفسه','<b>رفوف مفتوحة</b><br>بنفس الخشب الغامق'),
('11',0,'والسر؟','خشب واحد ولون واحد،<br><b>من الجزيرة للكنباية</b>')]
css=ff+'''*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;direction:rtl;font-family:C;color:#2B221D;background:#E8D9C4;position:relative;overflow:hidden}
.ph{position:absolute;top:0;left:0;width:1080px;height:950px;overflow:hidden}.ph img{width:1080px;display:block}
.sh{position:absolute;top:950px;left:0;width:1080px;height:22px;background:linear-gradient(#7a5a42,#5d4331);box-shadow:0 10px 24px rgba(60,40,25,.28)}
.t{position:absolute;top:1010px;right:72px;left:72px}.k{font-size:32px;color:#7A583E;font-weight:400;margin-bottom:6px}
h1{font-weight:300;font-size:62px;line-height:1.36}h1 b{font-weight:700}
.n{position:absolute;bottom:52px;left:72px;font-size:28px;color:#7A583E;direction:ltr}
.lg{position:absolute;top:44px;right:44px;background:#3B2D22;border-radius:22px;padding:20px 26px}.lg img{width:150px;display:block}
.c{position:absolute;inset:0;text-align:center;padding-top:190px}.c .p{display:inline-block;background:#3B2D22;border-radius:36px;padding:44px 60px;margin-bottom:64px}.c .p img{width:330px;display:block}
.c h1{font-size:72px}.c p{font-size:38px;color:#7A583E;margin-top:14px}.b{display:inline-block;margin:56px 0 44px;background:#2B221D;color:#F4F0E8;font-weight:700;font-size:44px;border-radius:60px;padding:20px 64px}.b i{color:#DCBB75;font-style:normal}'''
async def main():
  os.makedirs(S+'/open',exist_ok=True)
  async with async_playwright() as p:
    b=await p.chromium.launch(); g=await b.new_page(viewport={'width':1080,'height':1350})
    for i,(f,o,k,h) in enumerate(SL,1):
      lg=f'<div class=lg><img src="{logo}"></div>' if i==1 else ''
      await g.set_content(f'<style>{css}</style><div class=ph><img style="margin-top:-{o}px" src="{u(I+f+".jpg","image/jpeg")}"></div>{lg}<div class=sh></div><div class=t><div class=k>{k}</div><h1>{h}</h1></div><div class=n>← {i}/7</div>')
      await g.evaluate('document.fonts.ready'); await g.screenshot(path=f'{S}/open/open_{i}.jpg',type='jpeg',quality=93)
    await g.set_content(f'<style>{css}</style><div class=c><div class=p><img src="{logo}"></div><h1>بتخططوا<br><b>لمطبخ مفتوح؟</b></h1><p>منصمّمه معكم على مقاس بيتكم، والتصميم مجاني</p><div class=b>احجز موعدك <i>←</i></div><p>معرض بيانكو · يركا</p><p style="direction:ltr;font-weight:700;color:#2B221D">054-8888857</p></div>')
    await g.evaluate('document.fonts.ready'); await g.screenshot(path=f'{S}/open/open_7.jpg',type='jpeg',quality=93)
    await b.close()
asyncio.run(main())
