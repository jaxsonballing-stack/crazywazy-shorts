from engine import *
def wheel(c,x,y,r,a,rot=G2):
    circ(c,x,y,r,(.03,.03,.04));circ(c,x,y,r*.68,rot)
    for k in range(5):b=a+k*2*pi/5;line(c,[(x,y),(x+r*.6*cos(b),y+r*.6*sin(b))],INK,r*.11)
    circ(c,x,y,r*.16,INK)
def car(c,x,y,a,hot=0):
    c.save();c.translate(x,y)
    c.new_path();c.move_to(-330,0);c.curve_to(-345,-90,-320,-120,-250,-130);c.curve_to(-180,-235,-120,-245,0,-245);c.curve_to(110,-245,150,-190,200,-135);c.curve_to(300,-120,340,-90,335,0);c.close_path();ps(c,YEL)
    c.new_path();c.move_to(-200,-135);c.curve_to(-150,-210,-110,-215,-20,-215);c.line_to(-20,-135);c.close_path();ps(c,BG)
    c.new_path();c.move_to(10,-135);c.line_to(10,-215);c.curve_to(90,-215,115,-185,155,-135);c.close_path();ps(c,BG)
    rr(c,305,-95,32,26,8,INK);rr(c,-338,-95,24,34,6,RED if hot>.02 else G2)
    for wx in(-200,205):wheel(c,wx,5,78,a,mix(G2,(1,.35,.05),hot))
    c.restore()
def s1(c,t,D):
    T=D*.8;p=cl(t/T);d=2600*T*(p-p*p/2);v=1-p
    line(c,[(0,1010),(W,1010)],G2,10)
    for k in range(-1,6):x=(k*260-d)%1560-240;rr(c,x,1050,150,16,8,G2)
    for k in range(7):
        x=(k*370-d*.8)%1500-300
        if v>.05:rr(c,x,690+k*37,230*v+12,8,4,G1)
    car(c,530,925,d/78,p)
    text(c,f'{round(67*v)}',W/2-20,560,190,INK,'r');text(c,'MPH',W/2+20,560,80,G3,'l')
    text(c,'HEAT MADE BY THE BRAKES',W/2,1150,44,G3);rr(c,140,1180,800,64,32,G1);rr(c,140,1180,64+736*(1-v*v),64,32,mix(YEL,RED,p))
    if p>.75:text(c,'enough to boil 1/2 gallon of water',W/2,1310,46,YEL)
def s2(c,t,D):
    p=ez((t-.5)/1.3);x=95*p
    line(c,[(150,470),(150,570)],G2,18);rr(c,90,450,120,26,8,G2)
    a=.18-.28*p;px,py=150,560;q=lambda l:(px+l*sin(a)*-1,py+l*cos(a))
    line(c,[(px,py),q(450)],G3,30);c.save();c.translate(*q(450));c.rotate(a);rr(c,-28,-25,56,130,14,YEL);c.restore();circ(c,px,py,24,INK)
    m=q(230);line(c,[m,(560+x,790)],INK,20)
    rr(c,300,610,230,360,60,G1,G2,10);line(c,[(415+x*.5,640),(415+x*.5,940)],BLU,14)
    line(c,[m,(640+x,790)],INK,20)
    rr(c,545,700,410,180,24,G1,G2,10);rr(c,640+x,714,300-x,152,12,BLU);rr(c,615+x,712,40,156,8,INK)
    rr(c,680,600,170,100,18,G2);line(c,[(955,790),(1040,790),(1040,900+300*p)],mix(BLU,YEL,p*.6),22)
    arrow(c,60,1120,60+120*p+30,1120,YEL);text(c,'YOUR FOOT',60,1200,38,G3,'l')
    label(c,'BOOSTER',400,1060,415,930);label(c,'MASTER CYLINDER',765,960,790,850);label(c,'PEDAL',180,395)if 0 else None
    if t>D*.6:text(c,'small push  >  big pressure',W/2,1310,54,YEL)
def s3(c,t,D):
    p=ez((t-.6)/max(1,D*.55))
    rr(c,360,420,360,880,120,G1,G2,10);rr(c,410,600,260,130,30,BG);rr(c,410,1020,260,110,30,BG)
    ws=[(310,560),(770,560),(310,1150),(770,1150)]
    for x,y in ws:
        rr(c,x-45,y-95,90,190,26,mix((.03,.03,.04),YEL,ez((p-.8)*5)),G2,8)
    m=(540,500);paths=[[m,(540,560),w] if w[1]<700 else [m,(540,1150),w] for w in ws]
    for P in paths:line(c,P,G2,20)
    for P in paths:
        seg=[math.dist(P[i],P[i+1]) for i in range(2)];d=p*(650+230);o=[P[0]]
        for i in range(2):
            f=cl(d/seg[i]);o.append(tuple(mix(P[i],P[i+1],f)));d-=seg[i]
            if d<=0:break
        line(c,o,BLU,20)
    rr(c,490,455,100,70,14,YEL);label(c,'BRAKE FLUID',540,860)
    if p>.95:
        for x,y in ws:
            k=(t*1.5)%1;c.set_source_rgba(1,.8,.1,1-k);c.set_line_width(7);c.new_path();c.arc(x,y,110+70*k,0,2*pi);c.stroke()
def s4(c,t,D):
    p=ez((t-.9)/1.2);g=40*(1-p);hot=ez((t-2)/3)
    c.save();c.rectangle(500,560,80,760);c.clip();c.set_source_rgb(*mix(G3,(1,.45,.2),hot*.7));c.paint()
    for k in range(22):y=560+((k*40+t*330)%880)-60;line(c,[(522,y),(558,y)],G2,9)
    c.restore()
    rr(c,470,1230,140,90,10,G2)
    # caliper
    poly(c,[(215-g*.0,470),(850-0,470),(850,900),(700,900),(700,580),(440,580),(440,610),(215,610)],G1,G2,8)
    rr(c,215,470,245,440,20,G1,G2,8);rr(c,255,650,205,170,10,BLU);rr(c,300+(40-g)*.9,656,170-g*.6,158,12,INK)
    rr(c,445-g+15,600,40,290,8,YEL);rr(c,580+g,600,40,290,8,YEL);rr(c,620+g,610,80-g,270,6,G2)
    line(c,[(110,735),(255,735)],BLU,24)
    if p>.9:
        k=10*sin(t*9);arrow(c,160,1010,440+k,1010,YEL);arrow(c,920,1010,640-k,1010,YEL)
    label(c,'CALIPER',330,425,330,500);label(c,'PISTON',210,930,400,770);label(c,'PADS',830,960,605+g,800);label(c,'ROTOR',760,1250,560,1180)
def s5(c,t,D):
    h=ez(t/(D*.5));x,y=540,775;c.translate(x,y);c.scale(.82,.82);c.translate(-x,-y);col=mix(G3,(1,.32,.05),h);a=t*5
    g=C.RadialGradient(x,y,250,x,y,470);g.add_color_stop_rgba(0,1,.35,.05,.6*h);g.add_color_stop_rgba(1,1,.35,.05,0);c.set_source(g);c.paint()
    circ(c,x,y,350,col);circ(c,x,y,170,G1)
    for k in range(24):b=a+k*pi/12;line(c,[(x+200*cos(b),y+200*sin(b)),(x+325*cos(b+.22),y+325*sin(b+.22))],mix(col,BG,.45),9)
    for k in range(5):b=a+k*2*pi/5;circ(c,x+105*cos(b),y+105*sin(b),20,BG)
    circ(c,x,y,45,BG)
    q=ez((t-D*.5)/.6)
    if q>0:
        for k in range(8):
            b=k*pi/4+.2;e=(t*1.2+k*.13)%1;r=365+40*e;arrow(c,x+r*cos(b),y+r*sin(b),x+(r+80*q)*cos(b),y+(r+80*q)*sin(b),BLU,12)
        label(c,'COOLING VENTS',540,1345,540,1120) if 0 else text(c,'air pumped out through the vents',W/2,1400,52,BLU)
    text(c,f'{round(70+430*h)}°F'+('+' if h>.99 else ''),W/2,1310,130,mix(INK,YEL,h))
def s6(c,t,D):
    c.save();c.translate(540,1000);c.rotate(.2)
    c.set_source_rgb(*G1);c.rectangle(-900,0,1800,1500);c.fill();line(c,[(-900,0),(900,0)],G2,10)
    for k in range(9):rr(c,(k*260-t*420)%2080-1040,44,140,14,7,G2)
    low=ez((t-D*.68)/.5);car(c,0,-85,t*6,cl(t/(D*.5))*(1-low));c.restore()
    if t>D*.62:
        rr(c,390,440,300,190,30,YEL);text(c,'LOW',540,545,96,BG);text(c,'GEAR',540,605,46,BG)
    elif t>D*.3:
        rr(c,230,450,620,140,30,RED);text(c,'BRAKE FADE',540,545,84)
def s7(c,t,D):
    z=ez(t/.35);text(c,'NEW CAR PART',W/2,700,112*(.8+.2*z));text(c,'EVERY DAY',W/2,840,150*(.8+.2*z),YEL)
    rr(c,290,960,500,10,5,G2);text(c,'Next: the alternator',W/2,1070,62,G3)
sc=[dict(draw=s1,say="Stop hard from highway speed, and your brakes make enough heat to boil half a gallon of water. Here's how."),
dict(draw=s2,say="Your foot pushes a piston in the master cylinder, and a booster multiplies that force."),
dict(draw=s3,say="Brake fluid barely compresses, so the pressure hits all four wheels almost instantly."),
dict(draw=s4,say="At each wheel, the caliper squeezes two pads against a spinning metal disc, called the rotor."),
dict(draw=s5,say="Friction turns your speed into heat. The rotor can top five hundred degrees, so hidden vents fling hot air out."),
dict(draw=s6,say="But ride the brakes down a mountain, and they overheat and stop gripping. Shift to a low gear instead."),
dict(draw=s7,say="New car part, every day.",nohead=1,tail=.8)]
main(sc,'DISC BRAKES','Disc Brakes Short.mp4')
