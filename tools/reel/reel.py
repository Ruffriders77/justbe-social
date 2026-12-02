import sys, math, subprocess, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
EMERALD=(6,95,70); MINT=(167,243,208); LIGHT=(205,233,221); OFFW=(247,250,248)
DARKBG=(4,52,44); MID=(19,154,114); DEEP=(13,122,92); WHITE=(255,255,255); GREY=(110,130,124)
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),"fonts","Poppins-")
def F(w,s): return ImageFont.truetype(FD+w+".ttf", s)
def ease(t): t=max(0.0,min(1.0,t)); return 1-(1-t)**3
def prog(t, start, dur=0.45): return ease((t-start)/dur)

def wrap(text, font, maxw):
    d=ImageDraw.Draw(Image.new("RGB",(10,10))); out=[]; cur=""
    for w in text.split():
        trial=(cur+" "+w).strip()
        if d.textlength(trial,font=font)<=maxw: cur=trial
        else: out.append(cur); cur=w
    if cur: out.append(cur)
    return out

def text_layer(text, font, fill, maxw, align="left", lh=1.18):
    lines=wrap(text,font,maxw); d=ImageDraw.Draw(Image.new("RGB",(10,10)))
    asc,desc=font.getmetrics(); step=int(font.size*lh)
    w=int(max(d.textlength(l,font=font) for l in lines))+4; h=step*len(lines)+desc
    im=Image.new("RGBA",(w,h),(0,0,0,0)); dr=ImageDraw.Draw(im)
    for i,l in enumerate(lines):
        lw=dr.textlength(l,font=font)
        x=0 if align=="left" else (w-lw)/2 if align=="center" else w-lw
        dr.text((x,i*step),l,font=font,fill=fill)
    return im

def put(base, layer, x, y, a=1.0):
    if a<=0: return
    if a<1:
        layer=layer.copy(); layer.putalpha(layer.getchannel("A").point(lambda v:int(v*a)))
    base.alpha_composite(layer,(int(x),int(y)))

def put_c(base, layer, cy, a=1.0, rise=0): put(base, layer, (W-layer.width)/2, cy+rise, a)

def canvas(col): return Image.new("RGBA",(W,H),col+(255,))

def leaf_mark(size, col):
    im=Image.new("RGBA",(size,size),(0,0,0,0)); d=ImageDraw.Draw(im)
    bx,by=size/2,size*0.92; L=size*0.78; Wd=size*0.19
    for ang in (-118,-62):
        a=math.radians(ang); pts=[]
        for s in (1,-1):
            rng=range(0,41) if s==1 else range(40,-1,-1)
            for i in rng:
                t=i/40; x=L*t; y=s*Wd*math.sin(math.pi*t)
                pts.append((bx+x*math.cos(a)-y*math.sin(a), by+x*math.sin(a)+y*math.cos(a)))
        d.polygon(pts,fill=col)
    return im

def tick(d, cx, cy, r, col, w):
    d.line([(cx-r*0.45,cy+r*0.02),(cx-r*0.1,cy+r*0.38),(cx+r*0.5,cy-r*0.35)],fill=col,width=w,joint="curve")

# ---------- Scene 1: hook ----------
S1_POV=None
def scene1(t):
    im=canvas(DARKBG); d=ImageDraw.Draw(im)
    a=prog(t,0.05)
    pill=Image.new("RGBA",(230,96),(0,0,0,0)); pd=ImageDraw.Draw(pill)
    pd.rounded_rectangle((0,0,229,95),48,fill=MINT); pd.text((115,48),"POV",font=F("Bold",52),fill=DARKBG,anchor="mm")
    put(im,pill,90,520+(1-a)*40,a)
    h=text_layer("You asked the class group chat for volunteers.",F("Bold",104),OFFW,900)
    a2=prog(t,0.25); put(im,h,90,660+(1-a2)*50,a2)
    a3=prog(t,0.9)
    if a3>0:
        b=Image.new("RGBA",(300,150),(0,0,0,0)); bd=ImageDraw.Draw(b)
        bd.rounded_rectangle((0,0,299,149),75,fill=EMERALD)
        for i in range(3):
            ph=(math.sin((t*5)-i*0.9)+1)/2; r=17+6*ph
            cx=80+i*70; bd.ellipse((cx-r,75-r,cx+r,75+r),fill=MINT)
        put(im,b,90,1250+(1-a3)*30,a3)
    return im

# ---------- Scene 2: chat ----------
def bubble(text, mine, sender=None):
    f=F("Regular",46); body=text_layer(text,f,DARKBG,690)
    name=text_layer(sender,F("Medium",34),MID,690) if sender else None
    padx,pady=40,30
    w=max(body.width,name.width if name else 0)+padx*2
    h=body.height+pady*2+(name.height+6 if name else 0)
    im=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    if mine: d.rounded_rectangle((0,0,w-1,h-1),40,fill=MINT)
    else: d.rounded_rectangle((0,0,w-1,h-1),40,fill=WHITE,outline=LIGHT,width=3)
    y=pady
    if name: im.alpha_composite(name,(padx,y)); y+=name.height+6
    im.alpha_composite(body,(padx,y))
    return im
MSGS=[(0.3,True,None,"Can anyone help at the Christmas fair on Saturday? We need 6 people."),
      (1.5,False,"Oscar's mum","Is it PE tomorrow?"),
      (2.3,False,"Leo's dad","Has anyone seen a blue lunchbox?"),
      (3.1,False,"Mia's mum","Is Friday non-uniform or not?"),
      (4.0,True,None,"Anyone? For the fair?")]
BUB=[(st,m,bubble(tx,m,s)) for st,m,s,tx in MSGS]
SEEN=text_layer("Seen by 28",F("Regular",34),GREY,600)
def stamp():
    im=Image.new("RGBA",(820,520),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,819,519),56,fill=DARKBG)
    d.text((410,110),"Volunteers so far",font=F("Medium",56),fill=OFFW,anchor="mm")
    d.text((410,320),"0",font=F("Bold",300),fill=MINT,anchor="mm")
    return im
STAMP=stamp()
def scene2(t):
    im=canvas(OFFW); d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,330),fill=EMERALD)
    d.ellipse((70,205,170,305),fill=MINT); d.text((120,256),"Y4",font=F("Bold",40),fill=EMERALD,anchor="mm")
    d.text((200,236),"Year 4 Parents",font=F("Bold",50),fill=OFFW,anchor="lm")
    d.text((200,290),"31 members",font=F("Regular",32),fill=LIGHT,anchor="lm")
    y=390
    for st,mine,b in BUB:
        a=prog(t,st,0.35)
        x=W-60-b.width if mine else 60
        put(im,b,x,y+(1-a)*40,a); y+=b.height+30
    a=prog(t,4.6,0.3); put(im,SEEN,W-60-SEEN.width,y-14,a)
    a=prog(t,5.2,0.4)
    if a>0:
        ov=Image.new("RGBA",(W,H),DARKBG+(int(165*a),)); im.alpha_composite(ov)
        s=0.82+0.18*a; st=STAMP.resize((int(STAMP.width*s),int(STAMP.height*s)),Image.LANCZOS)
        put(im,st,(W-st.width)/2,(H-st.height)/2-60,a)
    return im

# ---------- Scene 3: turn ----------
T3A=text_layer("Nobody replied.",F("Bold",116),OFFW,960)
T3B=text_layer("Again.",F("Bold",116),MINT,960)
T3C=text_layer("There is an easier way.",F("Medium",60),LIGHT,960)
def scene3(t):
    im=canvas(DARKBG)
    a=prog(t,0.05); put(im,T3A,90,700+(1-a)*40,a)
    a=prog(t,0.7); put(im,T3B,90,840+(1-a)*40,a)
    a=prog(t,1.5); put(im,T3C,90,1060+(1-a)*30,a)
    return im

# ---------- Scene 4: product ----------
T4H=text_layer("Volunteers pick their own slots.",F("Bold",88),DARKBG,900)
T4F=text_layer("Reminders go out automatically.",F("Medium",54),DEEP,900,align="center")
ROWS=[("Setting up","9:00 to 10:00"),("Cake stall","10:00 to 12:00"),("Tombola","10:00 to 12:00"),("Clearing up","1:00 to 2:00")]
ORDER=[(0,0),(1,0),(2,0),(1,1),(3,0),(0,1),(2,1),(1,2),(3,1),(0,2),(2,2),(3,2)]
PIP_T={rc:0.9+i*0.2 for i,rc in enumerate(ORDER)}
def scene4(t):
    im=canvas(OFFW); d=ImageDraw.Draw(im)
    a=prog(t,0.05); put(im,T4H,90,290+(1-a)*40,a)
    a=prog(t,0.3,0.5)
    card=Image.new("RGBA",(960,830),(0,0,0,0)); cd=ImageDraw.Draw(card)
    cd.rounded_rectangle((0,0,959,829),48,fill=WHITE,outline=LIGHT,width=3)
    cd.text((50,78),"Christmas Fair",font=F("Bold",58),fill=DARKBG,anchor="lm")
    cd.text((50,142),"Saturday. Pick a slot.",font=F("Regular",36),fill=MID,anchor="lm")
    for r,(lab,tm) in enumerate(ROWS):
        y0=200+r*152
        cd.line((50,y0,910,y0),fill=LIGHT,width=3)
        cd.text((50,y0+58),lab,font=F("Medium",46),fill=DARKBG,anchor="lm")
        cd.text((50,y0+108),tm,font=F("Regular",32),fill=GREY,anchor="lm")
        for c in range(3):
            cx=710+c*84; cy=y0+78; p=prog(t,PIP_T[(r,c)],0.3); R=32
            cd.ellipse((cx-R,cy-R,cx+R,cy+R),fill=OFFW,outline=LIGHT,width=4)
            if p>0:
                rr=R*(0.4+0.6*p); cd.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=EMERALD)
                if p>0.6: tick(cd,cx,cy,R*0.8,WHITE,7)
    put(im,card,60,560+(1-a)*50,a)
    a=prog(t,3.4); put_c(im,T4F,1440,a,(1-a)*30)
    return im

# ---------- Scene 5: end card ----------
MARK=leaf_mark(260,MINT)
T5N=text_layer("JustBe",F("Bold",150),OFFW,960,align="center")
T5A=text_layer("No more WhatsApp chasing.",F("Medium",62),MINT,960,align="center")
T5B=text_layer("Free for schools and community groups. Forever.",F("Regular",46),LIGHT,820,align="center")
T5L=text_layer("Link in bio",F("Medium",44),MINT,960,align="center")
def scene5(t):
    im=canvas(EMERALD)
    a=prog(t,0.05,0.5); s=0.85+0.15*a
    m=MARK.resize((int(260*s),int(260*s)),Image.LANCZOS); put(im,m,(W-m.width)/2,430+(260-m.height)/2,a)
    a=prog(t,0.2); put_c(im,T5N,690,a,(1-a)*30)
    a=prog(t,0.55); put_c(im,T5A,920,a,(1-a)*30)
    a=prog(t,0.85); put_c(im,T5B,1030,a,(1-a)*30)
    a=prog(t,1.2)
    pill=Image.new("RGBA",(620,150),(0,0,0,0)); pd=ImageDraw.Draw(pill)
    pd.rounded_rectangle((0,0,619,149),75,fill=OFFW); pd.text((310,75),"justbe.app",font=F("Bold",68),fill=EMERALD,anchor="mm")
    put(im,pill,(W-620)/2,1230+(1-a)*30,a)
    a=prog(t,1.5); put_c(im,T5L,1420,a,(1-a)*20)
    return im

SCENES=[(scene1,2.8),(scene2,6.6),(scene3,2.8),(scene4,4.8),(scene5,3.4)]

if __name__=="__main__":
    out=sys.argv[2]
    if sys.argv[1]=="stills":
        picks=[(0,2.5),(1,4.9),(1,6.3),(2,2.5),(3,4.5),(4,3.2)]
        sheet=Image.new("RGB",(540*len(picks),960),(30,30,30))
        for i,(s,t) in enumerate(picks):
            sheet.paste(SCENES[s][0](t).convert("RGB").resize((540,960),Image.LANCZOS),(i*540,0))
        sheet.save(out)
    else:
        files=[]
        for i,(fn,dur) in enumerate(SCENES):
            tmp=f"{out}/s{i}.part.mp4"; fin=f"{out}/s{i}.mp4"
            p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-framerate",str(FPS),"-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",tmp],stdin=subprocess.PIPE)
            for f in range(int(dur*FPS)): p.stdin.write(fn(f/FPS).convert("RGB").tobytes())
            p.stdin.close()
            if p.wait()!=0: sys.exit("ffmpeg failed scene %d"%i)
            os.rename(tmp,fin); files.append(fin)
        with open(f"{out}/list.txt","w") as fh:
            for f in files: fh.write(f"file '{f}'\n")
