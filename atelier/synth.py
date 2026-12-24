import numpy as np, wave
SR=44100
class Mix:
    def __init__(s,D): s.N=int(SR*D);s.dry=np.zeros((s.N,2));s.mus=np.zeros((s.N,2));s.duck=np.ones(s.N)
    def add(s,b,w,t,g=1,p=0):
        i=int(t*SR)
        if i<0 or i>=s.N:return
        w=w[:s.N-i];b[i:i+len(w),0]+=w*g*np.sqrt((1-p)/2)*1.414;b[i:i+len(w),1]+=w*g*np.sqrt((1+p)/2)*1.414
    def m(s,w,t,g=1,p=0): s.add(s.mus,w,t,g,p)
    def f(s,w,t,g=1,p=0): s.add(s.dry,w,t,g,p)
    def dk(s,t,a=.4):
        i=int(t*SR);n=min(int(.2*SR),s.N-i)
        if n>0:s.duck[i:i+n]=np.minimum(s.duck[i:i+n],1-a*np.exp(-np.arange(n)/SR*14))
    def out(s,fn,mg=.62,dg=.8,wet=.5,fade=1.0):
        m=s.mus*s.duck[:,None]*mg+s.dry*dg;rng=np.random.default_rng(1);n=int(.5*SR);ir=rng.standard_normal((n,2))*np.exp(-np.arange(n)/SR*11)[:,None]*.02;L=s.N+n
        m=m+wet*np.stack([np.fft.irfft(np.fft.rfft(m[:,k],L)*np.fft.rfft(ir[:,k],L),L)[:s.N] for k in(0,1)],1);m=np.tanh(m*1.1);f=int(fade*SR);m[-f:]*=np.linspace(1,0,f)[:,None];m/=np.abs(m).max()/.9
        w=wave.open(fn,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32767).astype('<i2').tobytes())
rng=np.random.default_rng(7);tt=lambda d:np.arange(int(d*SR))/SR;mf=lambda m:440*2**((m-69)/12)
def lp(s,f):
    F=np.fft.rfft(s);q=np.fft.rfftfreq(len(s),1/SR);return np.fft.irfft(F/(1+(q/f)**4),len(s))
def hp(s,f):
    F=np.fft.rfft(s);q=np.fft.rfftfreq(len(s),1/SR);return np.fft.irfft(F*(q/f)**4/(1+(q/f)**4),len(s))
nz=lambda d:rng.standard_normal(int(d*SR));env=lambda t,d,a=.005,r=.03:np.minimum(1,t/a)*np.clip((d-t)/r,0,1)
def kick():t=tt(.3);return np.sin(2*np.pi*(48*t+3.6*(1-np.exp(-t*28))))*np.exp(-t*11)
def clap():t=tt(.2);w=hp(nz(.2),1100);return w*(np.exp(-t*24)+.6*np.exp(-np.abs(t-.012)*300))*.7
def hat(d=.04):t=tt(d*3);return hp(nz(d*3),7500)[:len(t)]*np.exp(-t/d*1.6)
def bass(m,d):t=tt(d);f=mf(m);return np.tanh(1.4*sum(np.sin(2*np.pi*f*k*t)/k**1.3*np.exp(-t*k*1.6) for k in range(1,7)))*env(t,d)
def marimba(m,d=.5):t=tt(d);f=mf(m);return (np.sin(2*np.pi*f*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*22)+.1*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*50))*env(t,d,.002)
def acc(m,d):  # accordéon musette : trois anches désaccordées
    t=tt(d);f=mf(m);w=0
    for c in(-9,0,10):
        q=f*2**(c/1200);w=w+sum(np.sin(2*np.pi*q*k*t+k*c)/k**1.05*(1 if k%2 else .7) for k in range(1,11) if q*k<14000)
    return lp(w,5200)*env(t,d,.018,.04)*.3
def sq(m,d,du=.5,dec=2):t=tt(d);ph=(mf(m)*t)%1;return np.where(ph<du,1.,-1.)*env(t,d,.002,.01)*np.exp(-t*dec)
def tri(m,d):t=tt(d);ph=(mf(m)*t)%1;return np.round((4*np.abs(ph-.5)-1)*7)/7*env(t,d,.002,.01)
def nzs(d,h=6):t=tt(d);w=np.repeat(rng.choice([-1.,1.],int(len(t)/h)+2),h)[:len(t)];return w*np.exp(-t*5/d)
def whoosh(d=.42):t=tt(d);n=nz(d)[:len(t)];k=t/d;return (lp(n,900)*(1-k)*2+hp(lp(n,5000),900)*k)*np.sin(np.pi*k)**2
def pop(f=520):t=tt(.09);return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*45)
def thud():t=tt(.5);return np.tanh(2.2*np.sin(2*np.pi*(42*t+4*(1-np.exp(-t*30))))*np.exp(-t*8))+.5*lp(nz(.5),2500)*np.exp(-t*30)
def ding(f=1568):t=tt(1.1);return sum(np.sin(2*np.pi*f*r*t)*a*np.exp(-t*d) for r,a,d in[(1,1,4),(2.01,.45,7),(3.02,.25,11)])
def tick():t=tt(.02);return hp(nz(.02),3000)*np.exp(-t*260)
def cointone():return np.concatenate([sq(83,.06,.5,1),sq(88,.32,.5,9)])
