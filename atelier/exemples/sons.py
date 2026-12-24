from synth import *
# --- McDonald's : pop ensoleillée, marimba, 112 à la noire
M=Mix(66);B=60/112;K,Cl,H,O=kick(),clap(),hat(),hat(.13)
ch=[(41,[60,65,69,72]),(38,[60,62,65,69]),(46,[58,62,65,70]),(36,[60,64,67,70])]
bars=int(66/(4*B))+1;rif=[0,2,3,1,2,3,0,3]
for b in range(bars):
    t0=b*4*B;r,c=ch[b%4];brk=b in(11,19);last=t0>63.2
    if last:
        for j,m in enumerate([53,60,65,69,77]):M.m(marimba(m,1.4),t0+j*.05,.4)
        break
    if not brk:
        for q in range(4):M.m(K,t0+q*B,.7);M.dk(t0+q*B)
        for q in(1,3):M.m(Cl,t0+q*B,.3)
    for q in range(8):M.m(H,t0+(q*.5+(.0 if q%2==0 else .04))*B,.07 if q%2==0 else .12,.35)
    for q,o,d in[(0,0,.4),(.75,12,.2),(1.5,0,.3),(2.5,7,.3),(3.25,12,.22)]:M.m(bass(r+o-(12 if r>42 else 0),d),t0+q*B,.32)
    for q in range(8):
        m=c[rif[(q+b)%8]];M.m(marimba(m+(12 if q%3==0 else 0)),t0+q*.5*B,.3,(-.35 if q%2 else .35))
    if b%4>1:
        for q,m in[(0,84),(1.5,81),(2,79),(3,77)]:M.m(marimba(m-(2 if b%4==3 and q>1 else 0),.4),t0+q*B,.16,.1)
for s in[6,14.5,24,32.5,42.5,53,60]:M.f(whoosh(),s-.02,.32)
M.f(thud(),2.3,.55);[M.f(ding(1400+i*90),2.45+i*.07,.07,(i%5-2)*.3) for i in range(9)]
[M.f(tick(),6.3+i*.05,.22) for i in range(46)];[M.f(pop(420+i*16),18.5+i*.075,.14,(i%5-2)*.3) for i in range(24)]
M.f(whoosh(.8),15.1,.3);[M.f(pop(480+i*110),16.7+i*2,.38) for i in range(3)]
[M.f(ding(1760 if i%2 else 1568),24.8+i*.53,.07,.3) for i in range(14)]
for a,f in[(33.2,300),(35.1,380),(37.3,460)]:M.f(pop(f),a,.45);M.f(thud(),a+.05,.35)
for a in(42.8,47.7):[M.f(tick(),a+i*.03,.25) for i in range(24)];M.f(whoosh(1.4),a+1.3,.28);M.f(ding(1319 if a<45 else 1976),a+3,.22)
M.f(thud(),56.2,.6);[M.f(ding(1200+i*110),56.3+i*.05,.07) for i in range(12)];M.f(pop(400),60.5,.4);M.f(pop(560),61.1,.4);M.f(ding(),62.05,.18)
M.out('mcdo.wav')
# --- Michelin : valse musette à trois temps
M=Mix(65.5);B=60/178;Gm=(43,[58,62,67]);Cm=(36,[60,63,67]);D7=(38,[60,62,66]);Bb=(46,[58,62,65]);F7=(41,[57,60,63]);Eb=(39,[58,63,67])
prog=[Gm,Gm,D7,D7,D7,D7,Gm,Gm,Cm,Cm,Gm,Gm,D7,D7,Gm,Gm, Bb,Bb,F7,F7,F7,F7,Bb,Bb,Eb,Eb,Bb,Gm,Cm,D7,Gm,Gm]
A=[[79,78,79,82,79,74],[70,None,74,None,79,None],[78,77,78,81,78,74],[72,None,74,None,78,None],[81,80,81,84,81,78],[74,None,78,None,81,None],[79,None,None,None,82,81],[79,None,None,None,None,None],
[84,83,84,87,84,79],[75,None,79,None,84,None],[82,81,82,86,82,79],[74,None,79,None,82,None],[81,None,78,None,74,None],[72,None,69,None,66,None],[67,None,None,None,None,None],[None,None,74,None,78,None],
[82,None,None,None,81,82],[86,None,82,None,77,None],[84,None,None,None,82,84],[87,None,84,None,81,None],[81,None,82,None,84,None],[87,86,84,82,81,79],[82,None,None,None,None,None],[77,None,82,None,86,None],
[87,None,None,86,87,None],[91,None,87,None,82,None],[86,None,None,85,86,None],[82,None,79,None,74,None],[75,None,79,None,84,None],[81,None,78,None,72,None],[79,None,None,None,None,None],[74,None,None,None,None,None]]
n=0;t=0
while t<63.2:
    r,c=prog[n%32];soft=40.6<t<50.6;M.m(bass(r-(12 if r>42 else 0)+(7 if n%2 and not soft else 0),.34),t,.4)
    for q in(1,2):
        for m in c:M.m(acc(m,.13),t+q*B,.10 if not soft else .06,-.3)
        if not soft:M.m(hat(.03),t+q*B,.10,.3)
    if not soft and n>3:M.m(kick(),t,.28)
    L=A[n%32];i=0
    while i<6:
        m=L[i]
        if m is None:i+=1;continue
        j=i+1
        while j<6 and L[j] is None:j+=1
        d=(j-i)*B/2
        if soft:M.m(marimba(m+12,.9),t+i*B/2,.2,.15)
        else:M.m(acc(m,d*.96),t+i*B/2,.36,.12)
        i=j
    t+=3*B;n+=1
for j,m in enumerate([43,55,62,67,70,79]):M.m(acc(m,1.7),t+j*.012,.2)
roul=lp(nz(1.6),420)*np.hanning(int(1.6*SR))*3
for s in[6,14,21,31,41,51,58]:M.f(roul[:int(1.6*SR)],s-.8,.22);M.f(whoosh(.9),s-.5,.16)
M.f(roul,0,.3);M.f(ding(),2.42,.26);M.f(ding(2093),2.5,.12)
[M.f(tick(),7.2+i*.06,.25) for i in range(30)];M.f(pop(300),9,.3)
[M.f(pop(240+i*14),14.5+i*.09,.22,(i%3-1)*.3) for i in range(12)];M.f(pop(500),21.7,.35);M.f(whoosh(.7),23.9,.35);[M.f(pop(460+i*90),24.9+i*.35,.32,(i-1.5)*.3) for i in range(4)]
[M.f(thud(),31.6+i*.35,.14) for i in range(5)];M.f(thud(),33.3,.45);M.f(pop(380),35.7,.4);M.f(ding(1046),35.8,.2)
for a in(41.6,44.6,44.78,46.3,46.48,46.66):M.f(ding(1760+(a*97%5)*60),a,.2,.1)
for a,d in[(51.4,1.2),(53.2,1.2),(54.6,1.3)]:M.f(lp(nz(d),700)*np.hanning(int(d*SR))*2,a,.25)
M.f(ding(),58.1,.2);M.f(pop(520),62.4,.4)
M.out('michelin.wav',mg=.6)
# --- Ferrari : musique de borne d'arcade, 150 à la noire
M=Mix(64.5);B=60/150
ch=[(45,[57,60,64]),(41,[53,57,60]),(48,[55,60,64]),(43,[55,59,62])];lead=[[76,None,76,74,72,None,74,76],[77,None,76,74,72,None,69,None],[79,None,79,77,76,None,72,74],[74,None,71,None,67,71,74,79],
[81,None,79,76,72,None,76,79],[81,None,77,None,72,77,81,84],[83,None,79,76,79,None,72,None],[74,76,77,79,83,None,79,None]]
b=0
while b*4*B<62.4:
    t0=b*4*B;r,c=ch[b%4];quiet=24<t0<33;calm=33.4<t0<43
    for q in range(8):M.m(tri(r-12+(12 if q%2 else 0),.17),t0+q*.5*B,.34)
    if not quiet:
        for q in range(4):M.m(nzs(.1,14) if q%2==0 else nzs(.13,3),t0+q*B,.16 if q%2==0 else .13)
        for q in range(8):M.m(nzs(.03,1),t0+(q*.5+.25)*B,.05,.3)
    for q in range(16):M.m(sq(c[q%3]+12,.075,.25,6),t0+q*.25*B,.055 if not quiet else .09,-.35)
    if not quiet and b>0:
        L=lead[(b)%8]
        for i,m in enumerate(L):
            if m:
                d=B/2*(2 if i<7 and L[i+1] is None else 1)*.92;M.m(sq(m-(12 if calm else 0),d,.5,2.2),t0+i*.5*B,.13,.15);M.m(sq(m-(12 if calm else 0),d,.5,3),t0+(i*.5+.75)*B,.035,-.3)
    b+=1
for j,m in enumerate([57,64,69,72,76,81]):M.m(sq(m,1.3,.5,2.5),b*4*B+j*.05,.1)
t=tt(1.4);eng=np.where(((55+75*t)*t%1)<.4,1.,-1.)*np.exp(-t*1.4);M.f(lp(eng,1500),0,.18)
for i in range(12):M.f(cointone(),2.7+i*.22,.055,(i%3-1)*.4)
up=np.concatenate([sq(m,.05,.5,3) for m in(64,67,72,76,79,84)]);dn=np.concatenate([sq(m,.07,.5,3) for m in(72,67,63,58,51)])
for s in[6,15,24,33.5,43.5,51.5,58.5]:M.f(up,s,.13)
[M.f(sq(60+i,.04,.25,8),6.5+i*.07,.1) for i in range(12)];M.f(nzs(.5,9),10.6,.32);M.f(dn,10.75,.17);M.f(sq(48,.2,.5,6),11.85,.2)
[M.f(cointone(),16+i*.75,.07) for i in range(10)];M.f(up,20.5,.17)
M.f(nzs(.4,12),25.8,.25);[M.f(sq(60+i*2,.05,.25,5),26.2+i*.075,.11) for i in range(18)];M.f(up,27.65,.2);[M.f(cointone(),28+i*.4,.05) for i in range(10)]
[M.f(sq(66+i*2,.09,.5,10),37.9+i*.42,.16) for i in range(5)];M.f(dn,40.55,.18)
[M.f(sq(72+(i%12),.03,.25,10),44.5+i*.17,.1) for i in range(24)];M.f(up,48.8,.15);M.f(np.concatenate([sq(m,d,.5,2) for m,d in[(72,.1),(72,.1),(72,.1),(76,.25),(74,.1),(76,.1),(79,.45)]]),52,.17)
[M.f(sq(57,.08,.5,9),58.5+i/1.4,.16) for i in range(8)]
M.out('ferrari.wav',mg=.66,wet=.25)
