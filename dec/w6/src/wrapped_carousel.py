import asyncio,base64,os
from playwright.async_api import async_playwright
S=os.path.dirname(os.path.abspath(__file__))
u=lambda p,m:'data:%s;base64,'%m+base64.b64encode(open(p,'rb').read()).decode()
ff=''.join("@font-face{font-family:C;font-weight:%d;src:url(%s);unicode-range:%s}"%(w,u(f'{S}/node_modules/@fontsource/cairo/files/cairo-{s}-{w}-normal.woff2','font/woff2'),r) for w in(300,400,700,900) for s,r in(('arabic','U+0600-06FF,U+FE70-FEFF'),('latin','U+0000-00FF,U+2000-206F,U+2190-21FF')))
logo=u('/home/claude/nmd-hub/brand/bianco/logo.png','image/png')
css=ff+'''*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;direction:rtl;font-family:C;color:#2B221D;background:#E8D9C4;position:relative;overflow:hidden}
.ph{position:absolute;top:0;left:0;width:1080px;height:950px;overflow:hidden}.ph img{width:1080px;height:950px;object-fit:cover;display:block}
.sh{position:absolute;top:950px;left:0;width:1080px;height:22px;background:linear-gradient(#7a5a42,#5d4331);box-shadow:0 10px 24px rgba(60,40,25,.28)}
.t{position:absolute;top:1005px;right:72px;left:72px}.k{font-size:32px;color:#7A583E;font-weight:400;margin-bottom:4px}
h1{font-weight:300;font-size:60px;line-height:1.36}h1 b{font-weight:700}
.n{position:absolute;bottom:50px;left:72px;font-size:28px;color:#7A583E;direction:ltr}
.rk{position:absolute;top:56px;left:56px;background:#F4F0E8;border-radius:28px;padding:10px 34px 18px;text-align:center;box-shadow:0 8px 24px rgba(40,25,15,.25)}
.rk s{display:block;text-decoration:none;font-size:28px;color:#7A583E}.rk i{font-style:normal;font-weight:900;font-size:110px;line-height:1;color:#2B221D}
.st{position:absolute;top:866px;right:56px;left:56px;display:flex;gap:16px;justify-content:flex-start}
.st span{background:rgba(43,34,29,.82);color:#F4F0E8;border-radius:40px;padding:10px 28px;font-size:32px;font-weight:700}.st span em{font-style:normal;color:#DCBB75}
.lg{position:absolute;top:44px;right:44px;background:#3B2D22;border-radius:22px;padding:20px 26px}.lg img{width:150px;display:block}
.cv{position:absolute;top:56px;left:56px;background:#F4F0E8;border-radius:24px;padding:14px 30px;font-size:34px;font-weight:700;direction:ltr}
.full{position:absolute;inset:0;padding:150px 90px 0;text-align:right}.full .big{font-size:84px;font-weight:300;line-height:1.3}.full .big b{font-weight:900}
.full .line{width:140px;height:6px;background:#DCBB75;margin:50px 0}.full p{font-size:44px;line-height:1.55;font-weight:400}.full p b{font-weight:700}
.box{margin-top:60px;background:#F4F0E8;border-radius:30px;padding:34px 44px;font-size:36px;line-height:1.6}.box b{color:#6A4B35}
.c{position:absolute;inset:0;text-align:center;padding-top:170px}.c .p{display:inline-block;background:#3B2D22;border-radius:36px;padding:44px 60px;margin-bottom:60px}.c .p img{width:330px;display:block}
.c h1{font-size:72px}.c p{font-size:38px;color:#7A583E;margin-top:14px}.b{display:inline-block;margin:52px 0 40px;background:#2B221D;color:#F4F0E8;font-weight:700;font-size:44px;border-radius:60px;padding:20px 64px}.b i{color:#DCBB75;font-style:normal}
.fn{position:absolute;bottom:50px;right:72px;font-size:24px;color:#8C684D}'''
def photo(img,top,k,h,i,extra=''): return f'<div class=ph><img src="{u(S+"/in/"+img,"image/jpeg")}"></div>{extra}<div class=sh></div><div class=t><div class=k>{k}</div><h1>{h}</h1></div><div class=n>← {i}/6</div>'
def rank(n,stats): return f'<div class=rk><s>المركز</s><i>{n}</i></div><div class=st>'+''.join(f'<span>{s}</span>' for s in stats)+'</div>'
SL=[
 photo('p0.jpg',0,'2026 Wrapped · نسخة بيانكو','أكثر 3 منشورات <b>حفظتوها</b> هالسنة…<br>خمّنوا شو بيجمعهم؟',1,f'<div class=lg><img src="{logo}"></div><div class=cv>2026 Wrapped</div>'),
 photo('p3.jpg',0,'أكثر منشورات حفظتوها بـ2026','<b>المركز 3</b><br>الجزيرة الجوز بطولها، والبراد الأسود',2,rank(3,['<em>199</em> حفظ','<em>142</em> مشاركة'])),
 photo('p2.jpg',0,'أكثر منشورات حفظتوها بـ2026','<b>المركز 2</b><br>الجزيرة الجوز من جهة الخزانة المضوية',3,rank(2,['<em>295</em> حفظ','<em>242</em> مشاركة'])),
 photo('p1.jpg',0,'أكثر منشورات حفظتوها بـ2026','<b>المركز 1</b> · الريل اللي ما وقف<br>أكثر من <b>100 ألف</b> شخص شافوه',4,rank(1,['<em>2,325</em> حفظ','<em>2,482</em> مشاركة'])),
]
FULL=f'<div class=full><div class=big>لاحظتوا؟<br><b>الثلاثة نفس المطبخ.</b></div><div class=line></div><p>جزيرة <b>جوز غامق</b>، خزاين <b>بيضا دافية</b>،<br>و<b>ضو مخفي</b> بكل زاوية.<br>واضح إنه هيك ذوقكم 🤎</p><div class=box>وبالمركز الرابع: مطبخ بيركا «بدوم كل العمر»<br>بـ<b>184</b> حفظ وأكثر من <b>11 ألف</b> شخص.</div></div><div class=fn>الأرقام من إنستغرام @bianco__kitchen، لحد 23/12/2026</div><div class=n>← 5/6</div>'
CTA=f'<div class=c><div class=p><img src="{logo}"></div><h1>بـ2027…<br><b>مطبخكم يكون المركز 1؟</b></h1><p>منصمّمه معكم على مقاس بيتكم، والتصميم مجاني</p><div class=b>احجز موعدك <i>←</i></div><p>معرض بيانكو · يركا</p><p style="direction:ltr;font-weight:700;color:#2B221D">054-8888857</p></div>'
async def main():
  os.makedirs(S+'/out',exist_ok=True)
  async with async_playwright() as p:
    b=await p.chromium.launch(); g=await b.new_page(viewport={'width':1080,'height':1350})
    for i,h in enumerate(SL+[FULL,CTA],1):
      await g.set_content(f'<style>{css}</style>{h}'); await g.evaluate('document.fonts.ready'); await g.wait_for_timeout(200)
      await g.screenshot(path=f'{S}/out/wrapped_{i}.jpg',type='jpeg',quality=93)
    await b.close()
asyncio.run(main())
