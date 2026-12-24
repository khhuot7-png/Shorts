from synth import *
M=Mix(22);O=.08;B=60/124
def pad(ms,d):
    t=tt(d);w=0
    for m in ms:
        for c in(-6,5):
            f=mf(m)*2**(c/1200);w=w+sum(np.sin(2*np.pi*f*k*t+k*m)/k**1.4 for k in range(1,9))
    return lp(w,900)*env(t,d,.25,.4)*.12
def sub(m,d):t=tt(d);return np.tanh(1.6*np.sin(2*np.pi*mf(m)*t))*env(t,d,.004,.05)*np.exp(-t*1.2)
def pluck(m,d=.3):t=tt(d);f=mf(m);return lp(sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,12)),2600)*np.exp(-t*11)*env(t,d,.002)
def riser(d):t=tt(d);k=t/d;return (hp(nz(d)[:len(t)],1200)*k**2.4*.6+np.sin(2*np.pi*(200*t+500*t*t/d))*k**3*.25)
def boum():t=tt(1.5);return np.tanh(2.6*np.sin(2*np.pi*(34*t+5.5*(1-np.exp(-t*22))))*np.exp(-t*3.2))+.35*lp(nz(1.5)[:len(t)],1800)*np.exp(-t*14)
prog=[(38,[62,65,69]),(34,[58,62,65]),(41,[60,65,69]),(36,[60,64,67])]
b=0
while b*4*B<22:
    t0=b*4*B;r,c=prog[b%4];brk=10.4<t0+.1<12
    M.m(pad([c[0]-12]+c,4*B),t0,.55)
    for q in range(8):
        if not brk:M.m(sub(r,.22),t0+q*.5*B,.34 if q%2==0 else .22)
    for q in range(16):M.m(pluck(c[[0,1,2,1][q%4]]+(12 if q%8==7 else 0)),t0+q*.25*B,.085,(-.4 if q%2 else .4))
    if not brk:
        for q in(0,2):M.m(kick(),t0+q*B,.62);M.dk(t0+q*B,.35)
        for q in(1,3):M.m(clap(),t0+q*B,.22)
        for q in range(8):M.m(hat(),t0+(q*.5+.25)*B,.10,.3)
    b+=1
# moteur : montée en régime au début et à la fin
def moteur(d,f0,f1):
    t=tt(d);f=f0+(f1-f0)*(t/d)**.7;ph=np.cumsum(f)/SR;w=sum(np.sin(2*np.pi*ph*k+k)/k**.8 for k in(1,2,3,4,6,8))*(1+.35*np.sin(2*np.pi*ph*.5));return lp(np.tanh(w*.9),2600)*env(t,d,.05,.25)
M.f(moteur(1.7,85,210),0,.2);M.f(moteur(2.6,80,240),19.3,.17)
for a in(.84,4.72,6.68,14.2,18.56,20.36):M.f(boum(),a+O,.5)
for a,d in((3.45,.7),(6.36,.8),(10.46,.8),(16,.9),(19.3,1.0)):M.f(riser(d),a+O-d,.22);M.f(whoosh(.35),a+O-.15,.35)
[M.f(ding(1500+i%4*170),6.9+i*.13+O,.035,(i%5-2)*.3) for i in range(16)]
[M.f(tick(),16.2+i*.25,.7,(-.3 if i%2 else .3)) for i in range(9)]
M.out('reel.wav',mg=.6,dg=.8,wet=.45,fade=.35)
