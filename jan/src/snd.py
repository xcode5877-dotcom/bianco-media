import numpy as np, soundfile as sf, librosa
from scipy.signal import butter,sosfilt
SR=44100;D=15.2;N=int(D*SR);rng=np.random.default_rng(127)
mix=np.zeros((N,2))
def bp(x,a,b): return sosfilt(butter(2,[a,b],'bandpass',fs=SR,output='sos'),x)
def add(s,t,g=1,pan=0.):
    i=int(t*SR); s=s[:N-i]
    mix[i:i+len(s),0]+=s*g*np.sqrt((1-pan)/2)*1.41; mix[i:i+len(s),1]+=s*g*np.sqrt((1+pan)/2)*1.41
def norm(x): return x/np.abs(x).max()
def wood(f=170,d=.28,hard=1.):
    t=np.arange(int(d*SR))/SR; x=sum(a*np.sin(2*np.pi*f*m*t+p)*np.exp(-t*k) for m,a,k,p in((1,1,22,0),(1.83,.6,34,1),(2.9,.42,48,2),(4.6,.25,70,.5)))
    n=bp(rng.normal(size=len(t)),900,4200)*np.exp(-t*190)*hard; return norm(x+n*1.3)
def thunk():
    t=np.arange(int(.6*SR))/SR; x=np.sin(2*np.pi*(62*t+10*(1-np.exp(-t*30))/30*3))*np.exp(-t*9)+.45*np.r_[wood(120,.28),np.zeros(len(t)-int(.28*SR))]
    return norm(x)
def whoosh(d=.45,pk=.55,lo=300,hi=3800):
    n=int(d*SR);t=np.linspace(0,1,n);x=rng.normal(size=n);o=np.zeros(n);B=14
    for j in range(B):
        fc=lo*(hi/lo)**((j+.5)/B); c=(j+.5)/B; pos=np.where(t<pk,t/pk,1-(t-pk)/(1-pk)*.6); o+=bp(x,fc*.8,fc*1.25)*np.exp(-((pos-c)/.16)**2)
    return norm(o*np.sin(np.pi*np.clip(np.where(t<pk,t/pk*.5,.5+(t-pk)/(1-pk)*.5),0,1))**1.4)
def pop(f=520):
    t=np.arange(int(.11*SR))/SR; return np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*42)
def slide(d):
    n=int(d*SR);t=np.linspace(0,1,n); return norm(bp(rng.normal(size=n),140,900)*(.25+.75*t**1.5)*(1+.25*np.sin(2*np.pi*23*t*d)))
B=.4878;R=5.0;F0=R+5*B;F1=F0+8*B
add(slide(1.2),.24,.30,-.1); add(thunk(),1.44,1.0); add(wood(230),1.45,.5)
d=1.75;t_=np.arange(int(d*SR))/SR;u=t_/d
sw=sum(a*np.sin(2*np.pi*f*t_*(1+.0015*np.sin(2*np.pi*.7*t_+f))) for f,a in((220,.5),(330,.45),(440,.5),(660,.3),(880,.2),(1320,.1)))*u**2.2
add(norm(sw+bp(rng.normal(size=len(t_)),2500,7000)*u**3*.9)*np.minimum(1,(d-t_)/.05),1.98,.42)
add(whoosh(.3),1.58,.28); add(whoosh(.42),3.55,.55); add(wood(260),3.73,.5)
add(whoosh(.8,.5,200,4200),R-.25,.75); add(thunk(),R+.44,.75); add(pop(430),R+.44,.35); add(whoosh(.25,.6,1200,6000),R+.95,.4); add(pop(600),R+1.18,.4)
for i in range(4): add(whoosh(.42,.5),F0+i*2*B-.12,.62,[-.3,.3,-.3,.3][i]); add(wood(200+15*i),F0+i*2*B+.2,.55)
add(pop(560),F0+.18,.35); add(pop(560),F0+4*B+.18,.35)
add(slide(.6),F1,.4); add(whoosh(.55),F1-.05,.5); add(thunk(),F1+.57,.7)
for a,f in((.5,480),(.62,540),(.8,620),(.97,700)): add(pop(f),F1+a+.1,.3)
m,_=librosa.load('/tmp/mk623.mp3',sr=SR,mono=False,offset=15.515-R,duration=D); m=m.T[:N]
t=np.arange(N)/SR; g=np.interp(t,[0,.3,4.6,4.95,5.0,14.0,15.2],[.0,.34,.30,.2,.62,.62,0])
m=m/np.sqrt((m[int(6*SR):int(12*SR)]**2).mean())*.13
o=mix*.55+m*g[:,None]/.62
sf.write('a.wav',np.tanh(o*1.1),SR)
