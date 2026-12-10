import cairocffi as C,subprocess as S,os,sys,math,numpy as np
from math import pi,sin,cos
W,H,F=1080,1920,30
BG=(.07,.08,.11);INK=(.96,.96,.94);YEL=(1,.8,.1);RED=(.95,.25,.15);BLU=(.25,.65,1);G1=(.17,.19,.24);G2=(.36,.39,.46);G3=(.62,.65,.71)
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def ez(x):x=cl(x);return x*x*(3-2*x)
mix=lambda a,b,t:tuple(p+(q-p)*t for p,q in zip(a,b))
def rr(c,x,y,w,h,r,f=None,s=None,lw=6):
    c.new_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,3*pi/2);c.close_path();ps(c,f,s,lw)
def ps(c,f=None,s=None,lw=6):
    if f:c.set_source_rgb(*f);c.fill_preserve()
    if s:c.set_source_rgb(*s);c.set_line_width(lw);c.stroke_preserve()
    c.new_path()
def circ(c,x,y,r,f=None,s=None,lw=6):c.new_path();c.arc(x,y,r,0,2*pi);ps(c,f,s,lw)
def line(c,pts,col,lw=8):
    c.set_source_rgb(*col);c.set_line_width(lw);c.set_line_cap(1);c.set_line_join(1);c.new_path()
    for p in pts:c.line_to(*p)
    c.stroke()
def poly(c,pts,f=None,s=None,lw=6):
    c.new_path()
    for p in pts:c.line_to(*p)
    c.close_path();ps(c,f,s,lw)
def arrow(c,x,y,x2,y2,col,lw=14):
    a=math.atan2(y2-y,x2-x);k=lw*2.2;line(c,[(x,y),(x2-k*cos(a),y2-k*sin(a))],col,lw)
    poly(c,[(x2,y2)]+[(x2-k*1.6*cos(a+d),y2-k*1.6*sin(a+d)) for d in(.5,-.5)],col)
def text(c,s,x,y,sz,col=INK,al='c',font='Poppins',out=0):
    c.select_font_face(font,0,1);c.set_font_size(sz);w=c.text_extents(s)[4]
    x-={'c':w/2,'l':0,'r':w}[al]
    if out:c.new_path();c.move_to(x,y);c.text_path(s);c.set_source_rgb(*BG);c.set_line_width(out);c.set_line_join(1);c.stroke()
    c.set_source_rgb(*col);c.move_to(x,y);c.show_text(s);c.new_path();return w
def label(c,s,x,y,tx=None,ty=None,sz=40):
    if tx is not None:line(c,[(x,y),(tx,ty)],YEL,5);circ(c,tx,ty,11,YEL)
    c.select_font_face('Poppins',0,1);c.set_font_size(sz);w=c.text_extents(s)[4]
    rr(c,x-w/2-26,y-sz*.85,w+52,sz*1.7,18,YEL);text(c,s,x,y+sz*.36,sz,BG)
def chunks(s,n=4):
    w=s.split();out=[];cur=[]
    for x in w:
        cur.append(x)
        if len(cur)==n or x[-1] in '.,?!:':out.append(' '.join(cur));cur=[]
    if cur:out.append(' '.join(cur))
    return out
def frame(sc,t,D,title):
    sf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(sf);c.set_source_rgb(*BG);c.paint()
    c.save();sc['draw'](c,t,D);c.restore()
    if not sc.get('nohead'):
        text(c,'HOW IT WORKS',W/2,235,40,YEL);c.select_font_face('Poppins',0,1);c.set_font_size(82);text(c,title,W/2,325,82*min(1,860/c.text_extents(title)[4]))
    ch=chunks(sc['say']);L=[len(x)+2+(5 if x[-1] in '.,?!' else 0) for x in ch];u=t/sc['voice']*sum(L);a=0
    for x,l in zip(ch,L):
        if a<=u<a+l:
            sz=78;c.select_font_face('Poppins',0,1);c.set_font_size(sz);w=c.text_extents(x)[4];sz*=min(1,860/w)
            text(c,x,W/2,1480,sz,INK,out=18)
        a+=l
    return sf
def main(scenes,title,out,gap=.28):
    if len(sys.argv)>1 and sys.argv[1]=='tts':
        from kokoro_onnx import Kokoro;import soundfile as sf
        k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
        for i,s in enumerate(scenes):a,r=k.create(s['say'],voice='am_michael',speed=1.08);sf.write(f'v{i}.wav',a,r)
        return
    import soundfile as sf
    for i,s in enumerate(scenes):
        a,r=sf.read(f'v{i}.wav');s['voice']=len(a)/r;s['n']=math.ceil((s['voice']+gap+s.get('tail',0))*F)
    if sys.argv[1]=='still':
        for i,s in enumerate(scenes):
            for q in(.45,.92):frame(s,s['n']/F*q,s['n']/F,title).write_to_png(f's{i}_{int(q*100)}.png')
        S.run('montage s*_*.png -tile 7x -geometry 400x711+4+4 sheet.jpg',shell=True);return
    if sys.argv[1]=='scene':
        i=int(sys.argv[2]);s=scenes[i];p=S.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {F} -i - -c:v libx264 -crf 18 -preset veryfast -threads 1 -pix_fmt yuv420p tmp{i}.mp4'.split(),stdin=S.PIPE)
        for n in range(s['n']):
            f=frame(s,n/F,s['n']/F,title);f.flush();p.stdin.write(f.get_data())
        p.stdin.close();assert p.wait()==0;os.rename(f'tmp{i}.mp4',f'p{i}.mp4');return
    S.run(f'seq 0 {len(scenes)-1}|xargs -P2 -I@ python3 {sys.argv[0]} scene @',shell=True,check=True)
    au=[]
    for i,s in enumerate(scenes):
        a,r=sf.read(f'v{i}.wav');au.append(np.pad(a,(0,round(s['n']/F*r)-len(a))))
    sf.write('voice.wav',np.concatenate(au),r);open('l.txt','w').write(''.join(f"file p{i}.mp4\n" for i in range(len(scenes))))
    S.run(f'ffmpeg -v error -y -f concat -i l.txt -i voice.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -af loudnorm=I=-14:TP=-1.5 -movflags +faststart "{out}"',shell=True,check=True)
