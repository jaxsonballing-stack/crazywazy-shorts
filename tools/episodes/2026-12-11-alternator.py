from engine import *
COP=(.85,.5,.2)
def flow(c,P,t,col,sp=240,gap=70,r=10,rev=False):
    seg=[math.dist(P[i],P[i+1]) for i in range(len(P)-1)];L=sum(seg);d=(t*sp)%gap
    while d<L:
        q=L-d if rev else d;i=0
        while i<len(seg)-1 and q>seg[i]:q-=seg[i];i+=1
        circ(c,*mix(P[i],P[i+1],cl(q/seg[i])),r,col);d+=gap
def wire(c,P,lw=14):line(c,P,G2,lw)
def wheel(c,x,y,r,a):
    circ(c,x,y,r,(.03,.03,.04));circ(c,x,y,r*.68,G2)
    for k in range(5):b=a+k*2*pi/5;line(c,[(x,y),(x+r*.6*cos(b),y+r*.6*sin(b))],INK,r*.11)
    circ(c,x,y,r*.16,INK)
def car(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s)
    c.new_path();c.move_to(-330,0);c.curve_to(-345,-90,-320,-120,-250,-130);c.curve_to(-180,-235,-120,-245,0,-245);c.curve_to(110,-245,150,-190,200,-135);c.curve_to(300,-120,340,-90,335,0);c.close_path();ps(c,YEL)
    c.new_path();c.move_to(-200,-135);c.curve_to(-150,-210,-110,-215,-20,-215);c.line_to(-20,-135);c.close_path();ps(c,BG)
    c.new_path();c.move_to(10,-135);c.line_to(10,-215);c.curve_to(90,-215,115,-185,155,-135);c.close_path();ps(c,BG)
    rr(c,305,-95,32,26,8,INK)
    for wx in(-200,205):wheel(c,wx,5,78,0)
    c.restore()
def batt(c,x,y,w,h,lvl,col=G2):
    rr(c,x+w*.15,y-18,w*.18,24,6,col);rr(c,x+w*.67,y-18,w*.18,24,6,col)
    rr(c,x,y,w,h,18,G1,col,8)
    if lvl is not None:rr(c,x+16,y+h-34,max(20,(w-32)*lvl),20,10,mix(RED,YEL,cl(lvl*1.6)))
def altr(c,x,y,r,a):
    circ(c,x,y,r,G1,G2,8)
    for k in range(12):b=a+k*pi/6;line(c,[(x+r*.45*cos(b),y+r*.45*sin(b)),(x+r*.85*cos(b+.25),y+r*.85*sin(b+.25))],G3,10)
    circ(c,x,y,r*.3,G2,INK,6)
def bulb(c,x,y,r,g):
    if g>.02:
        gr=C.RadialGradient(x,y,r*.5,x,y,r*2.4);gr.add_color_stop_rgba(0,1,.8,.1,.55*g);gr.add_color_stop_rgba(1,1,.8,.1,0);c.set_source(gr);c.arc(x,y,r*2.4,0,2*pi);c.fill()
    circ(c,x,y,r,mix(G1,YEL,g),G2,6);rr(c,x-r*.45,y+r*.8,r*.9,r*.6,8,G2)
# 1 hook: battery runs things, then alternator takes over
def s1(c,t,D):
    T=D*.42;on=t>T;e=ez((t-T)/.5)
    P1=[(250,700),(250,540),(470,540)];P2=[(800,690),(800,540),(610,540)]
    wire(c,P1);wire(c,P2)
    if not on:flow(c,P1,t,BLU)
    else:flow(c,P2,t,BLU);flow(c,P1,t,YEL,rev=True)
    bulb(c,540,540,70,1)
    lv=.8-.3*cl(t/T) if not on else .5+.4*e
    batt(c,130,720,240,190,lv)
    altr(c,800,820,125,(t-T)*9*e if on else 0)
    label(c,'BATTERY',250,1010);label(c,'ALTERNATOR',800,1010)
    if on:
        z=ez((t-T)/.25);rr(c,540-200*z,1110,400*z+1,100,50,YEL)
        if z>.9:text(c,'ENGINE ON',540,1182,56,BG)
    else:text(c,'ENGINE OFF',540,1180,52,G3)
# 2 belt drive
def s2(c,t,D):
    x1,y1,r1=380,980,200;x2,y2,r2=760,600,75
    th=math.atan2(y2-y1,x2-x1);ph=math.acos((r1-r2)/math.dist((x1,y1),(x2,y2)));a1,a2=th+ph,th-ph
    circ(c,x2,y2,130,G1,G2,8)
    for k in range(8):b=k*pi/4;circ(c,x2+105*cos(b),y2+105*sin(b),9,G2)
    def belt():
        c.new_path();c.arc(x1,y1,r1+11,a1,a2+2*pi);c.arc(x2,y2,r2+11,a2,a1);c.close_path()
    belt();c.set_source_rgb(.03,.03,.04);c.set_line_width(26);c.stroke()
    belt();c.set_source_rgb(*G3);c.set_line_width(5);c.set_dash([26,22],-t*330);c.stroke();c.set_dash([])
    A=t*1.65;B=A*r1/r2
    for (x,y,r,a) in((x1,y1,r1,A),(x2,y2,r2,B)):
        circ(c,x,y,r,G1,G2,8);circ(c,x,y,r*.55,BG,G2,6);circ(c,x,y,r*.18,INK)
        circ(c,x+r*.78*cos(a),y+r*.78*sin(a),r*.11,YEL)
    label(c,'ALTERNATOR',760,432);label(c,'BELT',190,560,498,672);label(c,'CRANKSHAFT',380,1255,380,1182)
    if t>D*.45:
        z=ez((t-D*.45)/.3);text(c,'2-3x FASTER',800,1000,int(50*(.7+.3*z)),YEL)
        text(c,'than the engine',800,1052,36,G3)
# 3 rotor becomes an electromagnet
def s3(c,t,D):
    p=ez((t-D*.42)/.7)
    if p>0:
        c.set_line_width(7)
        for k in range(3):
            c.save();c.translate(380,800);c.scale(200+k*45,230+k*50);c.arc(0,0,1,0,2*pi);c.restore()
            c.set_source_rgba(.25,.65,1,.8*p);c.set_dash([24,18],-t*60);c.stroke();c.set_dash([])
    line(c,[(110,800),(960,800)],G3,26)
    rr(c,180,620,400,360,30,G1,G2,8)
    c.save();rr(c,280,680,200,240,14);c.rectangle(280,680,200,240);c.clip();c.set_source_rgb(*mix(COP,YEL,p*.5));c.paint()
    for k in range(12):yy=680+((k*28+t*160)%336)-28;line(c,[(280,yy),(480,yy)],mix((.55,.3,.1),(.8,.55,.1),p),8)
    c.restore()
    if p>.05:
        text(c,'N',230,825,70,mix(G1,RED,p));text(c,'S',530,825,70,mix(G1,BLU,p))
    for x in(705,775):rr(c,x,730,40,140,10,G3)
    for x in(705,775):rr(c,x,630,40,92,8,G2)
    wire(c,[(725,630),(725,470)]);wire(c,[(795,630),(795,470)])
    flow(c,[(725,470),(725,630)],t,BLU,r=9);flow(c,[(795,470),(795,630)],t,BLU,r=9,rev=True)
    text(c,'small current in',760,440,36,G3)
    label(c,'BRUSHES',890,575,815,670);label(c,'SLIP RINGS',780,1030,760,870);label(c,'ROTOR',380,1080,380,980)
    if p>.6:text(c,'NOW IT\'S A MAGNET',540,1240,60,YEL)
# 4 stator coils make AC
def s4(c,t,D):
    x,y=540,800;a=t*1.4
    circ(c,x,y,330,G1,G2,8);circ(c,x,y,212,BG,G2,6)
    for k in range(12):
        th=k*pi/6;m=(cos(6*(th-a))+1)/2;m=m**3
        c.save();c.translate(x+272*cos(th),y+272*sin(th));c.rotate(th);rr(c,-48,-34,96,68,12,mix(COP,YEL,m));c.restore()
    for j in range(6):
        b=a+j*pi/3;c.new_path();c.move_to(x,y);c.arc(x,y,190,b-.42,b+.42);c.close_path();ps(c,RED if j%2==0 else BLU)
        text(c,'N' if j%2==0 else 'S',x+130*cos(b),y+130*sin(b)+15,40,INK)
    circ(c,x,y,62,G1,G2,6)
    line(c,[(120,1245),(960,1245)],G2,4)
    pts=[(xx,1245-62*sin(6*(a-(960-xx)*.004))) for xx in range(120,961,6)]
    line(c,pts,YEL,9)
    label(c,'STATOR COILS',830,440,760,560);label(c,'ROTOR',190,440,430,720)
    text(c,'ALTERNATING CURRENT',540,1365,46,YEL)
# 5 diodes + regulator
def s5(c,t,D):
    p=ez((t-D*.35)/.6)
    line(c,[(80,560-0),(300,560)],G2,3)
    line(c,[(xx,560-55*sin((xx-t*300)*.045)) for xx in range(80,301,4)],YEL,8)
    rr(c,320,450,300,230,24,G1,G2,8)
    for i in range(6):
        dx=385+(i%3)*85;dy=520+(i//3)*85;on=int(t*6)%6==i
        col=YEL if on else INK
        poly(c,[(dx-22,dy-24),(dx-22,dy+24),(dx+18,dy)],col);line(c,[(dx+22,dy-24),(dx+22,dy+24)],col,8)
    line(c,[(640,560),(960,560)],G2,3)
    line(c,[(xx,510-8*abs(sin((xx-t*300)*.09))) for xx in range(640,961,4)],BLU,8)
    text(c,'AC',190,470,56,YEL);text(c,'DC',800,470,56,BLU);text(c,'6 DIODES',470,428,36,G3)
    wire(c,[(470,680),(470,800)]);flow(c,[(470,680),(470,800)],t,BLU,r=9)
    rr(c,320,800,300,170,24,G1,G2,8);text(c,'REGULATOR',470,850,36,G3)
    v=14.0+.1*sin(t*3)*(1-p);text(c,f'{v:.1f} V',470,940,72,YEL)
    PA=[(400,970),(400,1060),(190,1060),(190,1120)];PB=[(540,970),(540,1060),(840,1060),(840,1110)]
    wire(c,PA);wire(c,PB)
    if p>0:flow(c,PA,t,BLU,r=9);flow(c,PB,t,BLU,r=9)
    batt(c,110,1125,160,110,.35+.55*p);bulb(c,840,1165,52,p)
    text(c,'BATTERY',190,1310,38,G3);text(c,'EVERYTHING ELSE',840,1310,38,G3)
# 6 warning signs
def s6(c,t,D):
    dim=ez((t-D*.12)/1.2);fl=.12*(sin(t*23)>.6)*dim;b=cl(1-.75*dim+fl)
    c.save();c.translate(700,771)
    c.new_path();c.move_to(0,-6);c.line_to(360,-120);c.line_to(360,110);c.line_to(0,6);c.close_path()
    g=C.LinearGradient(0,0,360,0);g.add_color_stop_rgba(0,1,.95,.6,.75*b);g.add_color_stop_rgba(1,1,.95,.6,0);c.set_source(g);c.fill();c.restore()
    car(c,420,840,.85)
    label(c,'DIM AT IDLE',850,900) if dim>.5 else None
    rr(c,140,990,800,290,40,G1,G2,8)
    on=t>D*.38 and sin(t*7)>-.3
    batt(c,450,1090,180,110,None,RED if on else G2)
    text(c,'+',500,1160,52,RED if on else G2);text(c,'-',580,1160,52,RED if on else G2)
    text(c,'BATTERY LIGHT',540,1255,36,G3)
    if t>D*.62:
        z=ez((t-D*.62)/.25);rr(c,540-260*z,385,520*z+1,95,47,YEL)
        if z>.9:text(c,'GET IT CHECKED',540,450,52,BG)
def s7(c,t,D):
    z=ez(t/.35);text(c,'NEW CAR PART',W/2,700,112*(.8+.2*z));text(c,'EVERY DAY',W/2,840,150*(.8+.2*z),YEL)
    rr(c,290,960,500,10,5,G2);text(c,'Next: the spark plug',W/2,1070,62,G3)
sc=[dict(draw=s1,say="Once your engine starts, your car stops living off the battery. This spinning part takes over. Here's how."),
dict(draw=s2,say="A belt from the crankshaft spins the alternator, about two to three times faster than the engine."),
dict(draw=s3,say="Inside, brushes feed a small current into the spinning rotor, turning it into a magnet."),
dict(draw=s4,say="That spinning magnet sweeps past copper coils, called the stator, and creates alternating current."),
dict(draw=s5,say="Six diodes turn it into direct current, and a regulator holds it near fourteen volts, to run your car and recharge the battery."),
dict(draw=s6,say="If your headlights dim at idle, or the battery light comes on, get your alternator checked."),
dict(draw=s7,say="New car part, every day.",nohead=1,tail=.8)]
main(sc,'THE ALTERNATOR','alternator.mp4')
