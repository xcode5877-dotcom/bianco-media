import cv2, numpy as np, json, subprocess, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0,'/home/claude/qa2'); from data import R
W,H,FPS=1080,1920,30
F='/home/claude/fix27/fnt/expo-google-fonts-cairo-0.4.2/package/'
def font(w,s): return ImageFont.truetype(F+{600:'600SemiBold/Cairo_600SemiBold.ttf',700:'700Bold/Cairo_700Bold.ttf',800:'800ExtraBold/Cairo_800ExtraBold.ttf'}[w],s)
OLD='/home/claude/bianco-media/dec/w7/'
amap=json.load(open('/home/claude/qa/amap.json'))
IV=(250,246,238); GOLD=(240,212,150)
def wrap(txt,f,maxw,d):
    words=txt.split(' '); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f,direction='rtl',language='ar')<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
def text_layer(txt,f,fill,stroke,maxw=940,lh=None,shadow=10):
    tmp=ImageDraw.Draw(Image.new('L',(1,1))); lines=wrap(txt,f,maxw,tmp)
    asc,desc=f.getmetrics(); lh=lh or int((asc+desc)*0.95)
    w=int(max(tmp.textlength(l,font=f,direction='rtl',language='ar') for l in lines))+80; h=lh*len(lines)+80
    sh=Image.new('L',(w,h),0); ds=ImageDraw.Draw(sh); im=Image.new('RGBA',(w,h),(0,0,0,0)); di=ImageDraw.Draw(im)
    for i,l in enumerate(lines):
        y=40+i*lh+lh//2
        ds.text((w//2,y+4),l,font=f,fill=255,anchor='mm',direction='rtl',language='ar',stroke_width=stroke+2,stroke_fill=255)
        di.text((w//2,y),l,font=f,fill=fill+(255,),anchor='mm',direction='rtl',language='ar',stroke_width=stroke,stroke_fill=(28,20,14,235))
    sh=sh.filter(ImageFilter.GaussianBlur(shadow)); out=Image.new('RGBA',(w,h),(0,0,0,0))
    out.paste((0,0,0,150),(0,0),sh); out.alpha_composite(im); return out
def card_layer(img):
    cw,ch=600,int(600*img.shape[0]/img.shape[1]); im=Image.fromarray(cv2.cvtColor(cv2.resize(img,(cw,ch),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)).convert('RGBA')
    pad=30; L=Image.new('RGBA',(cw+2*pad,ch+2*pad),(0,0,0,0))
    sh=Image.new('L',L.size,0); ImageDraw.Draw(sh).rounded_rectangle((pad,pad+8,pad+cw,pad+ch+8),24,fill=140); L.paste((0,0,0,255),(0,0),sh.filter(ImageFilter.GaussianBlur(12)))
    m=Image.new('L',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw-1,ch-1),22,fill=255); L.paste(im,(pad,pad),m)
    ImageDraw.Draw(L).rounded_rectangle((pad,pad,pad+cw-1,pad+ch-1),22,outline=IV+(255,),width=3)
    return L
def comp(frame,layer,cx,cy,alpha=1.0,scale=1.0):
    if alpha<=0: return
    if scale!=1.0: layer=layer.resize((max(1,int(layer.width*scale)),max(1,int(layer.height*scale))),Image.BICUBIC)
    a=np.asarray(layer); x0=int(cx-a.shape[1]/2); y0=int(cy-a.shape[0]/2)
    x1,y1=max(0,x0),max(0,y0); x2,y2=min(W,x0+a.shape[1]),min(H,y0+a.shape[0])
    if x2<=x1 or y2<=y1: return
    sub=a[y1-y0:y2-y0,x1-x0:x2-x0].astype(np.float32); al=sub[...,3:4]/255*alpha
    reg=frame[y1:y2,x1:x2].astype(np.float32); rgb=sub[...,2::-1]
    frame[y1:y2,x1:x2]=(reg*(1-al)+rgb*al).astype(np.uint8)
def ease(t): t=min(1,max(0,t)); return 1-(1-t)**3
lut=np.stack([np.clip(np.arange(256)*k,0,255).astype(np.uint8) for k in (0.97,1.02,1.025)],0)  # B,G,R
def grade(f):
    out=f.copy()
    for c in range(3): out[...,c]=cv2.LUT(f[...,c],lut[c])
    return out
def offsets(name,T):
    rows=[r for r in amap[name]['rows'] if r[1] is not None and r[2]>0.6]
    ts=np.array([r[0] for r in rows]); off=np.array([r[1]-r[0] for r in rows]); cc=np.array([r[2] for r in rows])
    res=[]
    for t in T:
        m=np.abs(ts-t)<=0.25
        if not m.any(): i=np.argmin(np.abs(ts-t)); res.append(off[i]); continue
        idx=np.where(m)[0]; i=idx[np.argmax(cc[idx]-0.3*np.abs(ts[idx]-t))]; res.append(off[i])
    res=np.array(res)
    # enforce monotone raw time
    rt=T+res
    for k in range(1,len(rt)):
        if rt[k]<rt[k-1]: rt[k]=rt[k-1]
    return rt
def render(name,out):
    d=R[name]; raw=f"/home/claude/qa/raw/r{amap[name]['raw']}.mov"
    old=cv2.VideoCapture(OLD+f'qa_{name}.mp4'); N=int(old.get(7)); endf=int(round(d['end']*FPS))
    # card crops
    cards=[]
    for qs in d['q']:
        old.set(1,int((qs+1.0)*FPS)); ok,f=old.read(); cards.append(card_layer(f[232:440,270:810]))
    fQ=font(700,60); fA=font(800,96); fS=font(600,46); fH=font(700,34)
    hdr=text_layer('أسئلة عالسريع مع '+d['who'],fH,IV,2,shadow=6)
    Ql=[text_layer(q,fQ,(255,255,255),3,maxw=900) for q in d['Q']]
    Al=[text_layer(a,fA,GOLD,5) for _,a in d['A']]
    Sl=[text_layer(s,fS,(255,255,255),4,maxw=980) for _,_,s in d['S']]
    AY,SY={0:(1300,1405),1:(1300,1405),2:(1300,1405),3:(1275,1378)}.get(amap[name]['raw'],(1160,1262))
    T=np.arange(endf)/FPS; RT=offsets(name,T)
    cap=cv2.VideoCapture(raw); cur=None; curt=-1
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-i',OLD+f'qa_{name}.mp4','-map','0:v','-map','1:a','-c:a','copy','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
    qs=d['q']+[d['end']]
    for k in range(endf):
        t=T[k]; want=RT[k]
        while curt<want-0.5/60 or cur is None:
            ok,f=cap.read()
            if not ok: break
            cur=f; curt=cap.get(cv2.CAP_PROP_POS_MSEC)/1000
        fr=grade(cur)
        qi=max(i for i in range(6) if qs[i]<=t+1e-6); tq=t-qs[qi]; a=ease(tq/0.28)
        # progress bars
        for i in range(6):
            x0=120+i*(130+12); col=GOLD if i<qi else (IV if i>qi else None)
            cv2.rectangle(fr,(x0,84),(x0+130,90),(60,50,40),-1)
            if i<qi: cv2.rectangle(fr,(x0,84),(x0+130,90),GOLD[::-1],-1)
            elif i==qi: cv2.rectangle(fr,(x0,84),(x0+int(130*min(1,tq/(qs[qi+1]-qs[qi]))),90),GOLD[::-1],-1)
        comp(fr,hdr,540,135)
        comp(fr,cards[qi],540,170+cards[qi].height/2-30+ (1-a)*18,alpha=a)
        ch=cards[qi].height-60
        comp(fr,Ql[qi],540,170+ch+28+Ql[qi].height/2-40+(1-a)*18,alpha=a)
        at,_=d['A'][qi]
        if t>=at:
            p=(t-at)/0.18; comp(fr,Al[qi],540,AY,alpha=ease(p),scale=0.82+0.18*ease(p))
        for si,(s0,s1,_) in enumerate(d['S']):
            if s0<=t<s1: comp(fr,Sl[si],540,SY,alpha=ease((t-s0)/0.15))
        enc.stdin.write(fr.tobytes())
    old.set(1,endf)
    while True:
        ok,f=old.read()
        if not ok: break
        enc.stdin.write(f.tobytes())
    enc.stdin.close(); enc.wait()
if __name__=='__main__':
    n=sys.argv[1]; render(n,f'/home/claude/qa2/{n}_v2.mp4'); print('done',n)
