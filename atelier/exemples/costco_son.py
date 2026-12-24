import numpy as np, wave
SR=44100;D=67.5;N=int(SR*D);rng=np.random.default_rng(7);B=.625
dry=np.zeros((N,2));mus=np.zeros((N,2));duck=np.ones(N)
def add(b,s,t,g=1,pan=0):
    i=int(t*SR)
    if i>=N or i<0:return
    s=s[:N-i];b[i:i+len(s),0]+=s*g*np.sqrt((1-pan)/2)*1.414;b[i:i+len(s),1]+=s*g*np.sqrt((1+pan)/2)*1.414
tt=lambda d:np.arange(int(d*SR))/SR
def lp(s,f):
    F=np.fft.rfft(s);q=np.fft.rfftfreq(len(s),1/SR);return np.fft.irfft(F/(1+(q/f)**4),len(s))
def hp(s,f):
    F=np.fft.rfft(s);q=np.fft.rfftfreq(len(s),1/SR);return np.fft.irfft(F*(q/f)**4/(1+(q/f)**4),len(s))
mf=lambda m:440*2**((m-69)/12)
def kick():
    t=tt(.32);return np.sin(2*np.pi*(48*t+ (150-48)*(1-np.exp(-t*28))/28))*np.exp(-t*11)+.25*rng.standard_normal(len(t))*np.exp(-t*400)
def snare():
    t=tt(.24);return .8*hp(rng.standard_normal(len(t)),1400)*np.exp(-t*20)+.5*np.sin(2*np.pi*190*t)*np.exp(-t*26)
def hat(d=.05):
    t=tt(d*3);return hp(rng.standard_normal(len(t)),7500)*np.exp(-t/d*1.6)
def bass(m,d):
    t=tt(d);f=mf(m);s=sum(np.sin(2*np.pi*f*k*t)/k**1.3*np.exp(-t*k*1.6) for k in range(1,8));e=np.minimum(1,t/.006)*np.minimum(1,(d-t)/.03);return np.tanh(1.5*s)*e
def ep(m,d):
    t=tt(d);f=mf(m);return (np.sin(2*np.pi*f*t+1.3*np.exp(-t*5)*np.sin(2*np.pi*f*2*t))+.25*np.sin(2*np.pi*f*4*t)*np.exp(-t*9))*np.exp(-t*2.1)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.04)
K,S,H,O=kick(),snare(),hat(),hat(.16)
# funk léger en la mineur : Am9 | D9 | Fmaj7 | E7
ch=[([57,60,64,67,71],45),([54,60,62,64,69],38),([53,57,60,64,67],41),([52,56,62,64,67],40)]
for bar in range(27):
    t0=bar*4*B;c,b=ch[bar%4]
    brk=8<=bar<11;end=bar==26;soft=bar==13 or bar==20
    if not end:
        for q,g in[(0,1),(1.5,.7),(2.75,.8)] if not brk else [(0,.7)]:
            add(mus,K,t0+q*B,.85*g);i=int((t0+q*B)*SR);n=int(.2*SR);duck[i:i+n]=np.minimum(duck[i:i+n],1-.45*np.exp(-np.arange(min(n,N-i))/SR*14))
        if not brk:
            for q in(1,3):add(mus,S,t0+q*B,.42)
        for q in np.arange(0,4,.5 if (brk or soft) else .25):
            sw=.035 if (q*4)%2==1 else 0;add(mus,H,t0+q*B+sw,.13 if q%1 else .08,.3)
        if not brk:add(mus,O,t0+3.5*B,.1,.3)
        pat=[(0,0,.6),(.75,12,.2),(1.5,0,.35),(2.25,7,.2),(2.75,10,.2),(3.25,12,.25)] if not brk else [(0,0,1.4),(2.5,7,.4)]
        for q,o,d in pat:add(mus,bass(b+o-12+(12 if b<40 else 0),d),t0+q*B,.3)
    for q,d in([(0,.5),(1.5,.35),(2.5,.6)] if not brk and not end else [(0,2.4)]):
        for j,m in enumerate(c):add(mus,ep(m,d if not end else 2.4),t0+q*B+j*.006,.085,(j-2)*.22)
mus*=duck[:,None]
# bruitages
def whoosh(d=.42):
    t=tt(d);n=rng.standard_normal(len(t));a=lp(n,900);b=hp(lp(n,5000),900);k=t/d;return (a*(1-k)*2+b*k)*np.sin(np.pi*k)**2
def pop(f=520):
    t=tt(.09);return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*45)
def thud():
    t=tt(.5);return np.tanh(2.2*np.sin(2*np.pi*(42*t+120*(1-np.exp(-t*30))/30))*np.exp(-t*8))+.6*lp(rng.standard_normal(len(t)),2500)*np.exp(-t*30)
def ding(f=1568):
    t=tt(1.1);return sum(np.sin(2*np.pi*f*r*t)*a*np.exp(-t*d) for r,a,d in[(1,1,4),(2.01,.45,7),(3.02,.25,11)])
def beep():
    t=tt(.13);return np.sign(np.sin(2*np.pi*1980*t))*.5*np.minimum(1,(.13-t)/.01)
def tick():
    t=tt(.02);return hp(rng.standard_normal(len(t)),3000)*np.exp(-t*260)
def printer(d):
    t=tt(d);return hp(lp(rng.standard_normal(len(t)),4200),900)*(.35+.65*(np.sin(2*np.pi*34*t)>0))*np.minimum(1,(d-t)/.03)
for s in[5,12.5,20,32.5,40,50,57.5,63]:add(dry,whoosh(),s-.06,.34)
A=lambda s,t,g=1,p=0:add(dry,s,t,g,p)
A(thud(),2.4,.5);[A(pop(420+i*22),2.45+i*.045,.16,(i%7-3)*.2) for i in range(20)]
[A(tick(),5.7+i*.09,.22) for i in range(26)];A(ding(1175),10.7,.16)
A(pop(700),13.9,.4);A(thud(),16.62,.95);A(pop(600),18.2,.4)
for a,d in[(21.2,.5),(22.4,.4),(24.1,.5),(26.1,.5),(28.2,.6)]:A(printer(d),a,.3)
A(ding(),29.4,.24);A(pop(330),33,.4);A(whoosh(.6),35,.35);A(beep(),37.7,.3)
[A(tick(),40.7+i*.06,.22) for i in range(30)];A(ding(1319),42.5,.24);A(ding(1976),42.56,.14)
A(pop(480),44.6,.35);A(thud(),45.72,.55);A(pop(620),46.2,.3)
for i,a in enumerate([50,50.5,51]):A(pop(440+i*130),a+.05,.35)
A(whoosh(.5),58,.3);[A(pop(560+i*60),58.8+i*.12,.22) for i in range(4)];A(thud(),60.45,.45)
c=tt(.12);A(hp(rng.standard_normal(len(c)),1500)*np.exp(-c*38),63.9,.55);A(pop(640),64.2,.35);A(ding(1568),64.3,.14)
# petite salle
def rev(b):
    n=int(.5*SR);ir=rng.standard_normal((n,2))*np.exp(-np.arange(n)/SR*11)[:,None]*.02;L=N+n;return np.stack([np.fft.irfft(np.fft.rfft(b[:,k],L)*np.fft.rfft(ir[:,k],L),L)[:N] for k in(0,1)],1)
m=mus*.62+dry*.8;m+=rev(m)*.5;m=np.tanh(m*1.15);f=int(.9*SR);m[-f:]*=np.linspace(1,0,f)[:,None];m/=np.abs(m).max()/.9
w=wave.open('son.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32767).astype('<i2').tobytes())
