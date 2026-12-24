from synth import *
M=Mix(22);B=60/160;O=.08
ch=[(45,[57,60,64]),(41,[53,57,60]),(48,[55,60,64]),(43,[55,59,62])];lead=[[81,None,79,76,72,None,76,79],[81,None,77,None,72,77,81,84],[83,None,79,76,79,None,72,None],[74,76,77,79,83,None,79,None]]
b=0
while b*4*B<22:
    t0=b*4*B;r,c=ch[b%4];brk=10.4<t0<13.2
    for q in range(8):M.m(tri(r-12+(12 if q%2 else 0),.16),t0+q*.5*B,.36)
    for q in range(4):
        M.m(kick() if q%2==0 else nzs(.13,3),t0+q*B,.45 if q%2==0 else .13)
    for q in range(8):M.m(nzs(.03,1),t0+(q*.5+.25)*B,.05,.3)
    for q in range(16):M.m(sq(c[q%3]+12,.07,.25,6),t0+q*.25*B,.05,-.35)
    if not brk:
        L=lead[b%4]
        for i,m in enumerate(L):
            if m:M.m(sq(m,B/2*.9,.5,2.4),t0+i*.5*B,.10,.15)
    b+=1
up=np.concatenate([sq(m,.045,.5,3) for m in(64,67,72,76,79,84)]);dn=np.concatenate([sq(m,.06,.5,3) for m in(72,67,63,58,51)])
def bang(g=1):return (nzs(.55,10)*.8+np.pad(thud(),(0,max(0,int(.55*SR)-int(.5*SR))))[:int(.55*SR)])*g
M.f(bang(),.84+O,.42);[M.f(cointone(),2.1+i*.13+O,.07,(i%3-1)*.4) for i in range(9)];M.f(up,2.28+O,.16)
[M.f(sq(60+i,.03,.25,8),3.5+i*.03,.09) for i in range(12)];M.f(bang(),4.72+O,.42);[M.f(nzs(.25,8),4.9+i*.14+O,.2) for i in range(3)]
M.f(whoosh(.3),6.4,.3);M.f(up,6.66+O,.22);[M.f(cointone(),6.85+i*.16+O,.06,(i%3-1)*.4) for i in range(14)];M.f(thud(),9.36+O,.55)
[M.f(sq(66+i*2,.08,.5,10),11.38+i*.42,.14) for i in range(5)];M.f(dn,14.2+O,.2);M.f(thud(),14.2+O,.4)
[M.f(tick(),17+i*.2,.4) for i in range(6)];M.f(np.concatenate([sq(60+i,.05,.5,1) for i in range(20)]),18.15+O,.13);M.f(up,18.56+O+.6,.14)
M.f(whoosh(.35),19.25,.3);M.f(thud(),20.36+O,.4)
M.out('ferrari_court.wav',mg=.66,wet=.2,fade=.12)
