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
def boom(d=1.1):
    t=np.arange(int(d*SR))/SR; x=np.sin(2*np.pi*(44*t+(1-np.exp(-t*24))*3.4))*np.exp(-t*4.2); c=bp(rng.normal(size=len(t)),300,3500)*np.exp(-t*38)*.9
    return norm(np.tanh(2.2*x+c))
def riser(d):
    n=int(d*SR);t=np.linspace(0,1,n);x=rng.normal(size=n);o=sum(bp(x,f*.85,f*1.2)*np.exp(-((t-(k+.5)/12)/.14)**2) for k,f in enumerate(np.geomspace(300,7000,12)))
    ph=2*np.pi*np.cumsum(90+500*t**2.5)/SR; return norm(norm(o)*t**1.6+.35*np.sin(ph)*t**2)
add(slide(1.2),.24,.5,-.1); add(boom(),1.47,1.25); add(wood(230),1.48,.9); add(thunk(),1.47,.8)
for k,g in((6,.95),(5,1.05),(4,1.2)): add(boom(.55),R-k*B,g); add(whoosh(.2,.8),R-k*B-.15,.5)
add(riser(4*B-3*B+.42),R-4*B-.4,.6); add(boom(),R-3*B,1.3); add(whoosh(.5,.35,200,5000),R-3*B-.08,1.0); add(wood(210),R-3*B,.8)
add(riser(1.1),R-1.12,.6); add(whoosh(.6,.5,200,4800),R-.22,1.0); add(boom(),R+B,1.35); add(whoosh(.25,.6,1200,6000),R+.95,.5); add(boom(.4),R+1.18,.5)
C=[0,1,2,4,5,6]
for i,c in enumerate(C): add(whoosh(.34,.5),F0+c*B-.1,.85,[-.35,.35][i%2]); add(wood(200+12*i),F0+c*B+.02,.7)
add(boom(.5),F0+.02,.8); add(boom(.5),F0+4*B+.02,.8)
add(slide(.6),F1,.4); add(whoosh(.55),F1-.05,.5); add(boom(),F1+.57,1.0)
for a,f in((.5,480),(.62,540),(.8,620),(.97,700)): add(pop(f),F1+a+.1,.3)
K=15.515;y,_=librosa.load('/tmp/mk623.mp3',sr=SR,mono=False,offset=0,duration=60);y=y.T
def seg(a,d): return y[int(a*SR):int(a*SR)+int(d*SR)]
m=np.zeros((N,2)); pre=seg(K+32*B-1.47,1.5); pre[-int(.03*SR):]*=np.linspace(1,0,int(.03*SR))[:,None]; m[:len(pre)]=pre
i0=int(3.72*SR); low=seg(K-(R-3.72),R-3.72); m[i0:i0+len(low)]=low*.8
i1=int(R*SR); dr=seg(K+32*B,D-R)[:N-i1]; m[i1:i1+len(dr)]=dr
t=np.arange(N)/SR; m*=np.interp(t,[0,14.3,15.2],[1,1,0])[:,None]
m=m/np.sqrt((dr**2).mean())*.17
o=mix*.5+m
sf.write('a.wav',np.tanh(o*1.15),SR)
