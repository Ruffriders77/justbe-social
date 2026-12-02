import sys, math, subprocess, os
from PIL import Image, ImageDraw
from reel import *
RED=(196,62,52); REDBG=(253,228,224); NGREY=(150,175,168)
def blend(a,b,p): p=max(0,min(1,p)); return tuple(int(a[i]+(b[i]-a[i])*p) for i in range(3))
def cross(d,cx,cy,r,col,w):
    d.line((cx-r,cy-r,cx+r,cy+r),fill=col,width=w); d.line((cx-r,cy+r,cx+r,cy-r),fill=col,width=w)
def tl(d,text,font): return d.textlength(text,font=font)
def chip(text,fs=42):
    f=F("Medium",fs); tw=int(ImageDraw.Draw(Image.new("RGB",(9,9))).textlength(text,font=f))
    im=Image.new("RGBA",(tw+90,104),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,tw+89,103),52,fill=EMERALD); d.text((45,52),text,font=f,fill=MINT,anchor="lm"); return im
def hook(text,deco):
    Hh=text_layer(text,F("Bold",104),OFFW,900)
    def fn(t):
        im=canvas(DARKBG)
        top=(H-(Hh.height+70+deco.height))//2-60
        a=prog(t,0.1); put(im,Hh,90,top+(1-a)*50,a)
        a=prog(t,0.9); put(im,deco,90,top+Hh.height+70+(1-a)*30,a)
        return im
    return fn
def turn(a_,b_):
    A=text_layer(a_,F("Bold",116),OFFW,960); B=text_layer(b_,F("Bold",116),MINT,960)
    C=text_layer("There is an easier way.",F("Medium",60),LIGHT,960)
    def fn(t):
        im=canvas(DARKBG)
        a=prog(t,0.05); put(im,A,90,700+(1-a)*40,a)
        a=prog(t,0.7); put(im,B,90,700+A.height+(1-a)*40,a)
        a=prog(t,1.5); put(im,C,90,700+A.height+B.height+70+(1-a)*30,a)
        return im
    return fn
def endcard(line):
    N=text_layer("JustBe",F("Bold",150),OFFW,960,align="center"); A=text_layer(line,F("Medium",62),MINT,960,align="center")
    B=text_layer("Free for schools and community groups.",F("Regular",46),LIGHT,820,align="center")
    L=text_layer("Link in bio",F("Medium",44),MINT,960,align="center")
    def fn(t):
        im=canvas(EMERALD); a=prog(t,0.05,0.5); s=0.85+0.15*a
        m=MARK.resize((int(260*s),int(260*s)),Image.LANCZOS); put(im,m,(W-m.width)/2,430+(260-m.height)/2,a)
        a=prog(t,0.2); put_c(im,N,690,a,(1-a)*30)
        a=prog(t,0.55); put_c(im,A,920,a,(1-a)*30)
        a=prog(t,0.85); put_c(im,B,1030,a,(1-a)*30)
        a=prog(t,1.2); pill=Image.new("RGBA",(620,150),(0,0,0,0)); pd=ImageDraw.Draw(pill)
        pd.rounded_rectangle((0,0,619,149),75,fill=OFFW); pd.text((310,75),"justbe.app",font=F("Bold",68),fill=EMERALD,anchor="mm")
        put(im,pill,(W-620)/2,1230+(1-a)*30,a)
        a=prog(t,1.5); put_c(im,L,1420,a,(1-a)*20)
        return im
    return fn
def stamp_card(rows,fill=DARKBG,w=900):
    ls=[text_layer(tx,F(wt,sz),col,w-100,align="center") for tx,wt,sz,col in rows]
    h=sum(l.height for l in ls)+24*(len(ls)-1)+130
    im=Image.new("RGBA",(w,h),(0,0,0,0)); ImageDraw.Draw(im).rounded_rectangle((0,0,w-1,h-1),56,fill=fill)
    y=65
    for l in ls: im.alpha_composite(l,((w-l.width)//2,y)); y+=l.height+24
    return im
def overlay(im,card,a,dim=175):
    if a<=0: return
    im.alpha_composite(Image.new("RGBA",(W,H),(2,30,25,int(dim*a))))
    s=0.82+0.18*a; g=card.resize((int(card.width*s),int(card.height*s)),Image.LANCZOS)
    put(im,g,(W-g.width)/2,(H-g.height)/2-60,a)
def header(im,title,sub,badge):
    d=ImageDraw.Draw(im); d.rectangle((0,0,W,330),fill=EMERALD)
    d.ellipse((70,205,170,305),fill=MINT); d.text((120,256),badge,font=F("Bold",36),fill=EMERALD,anchor="mm")
    d.text((200,236),title,font=F("Bold",50),fill=OFFW,anchor="lm"); d.text((200,290),sub,font=F("Regular",32),fill=LIGHT,anchor="lm")
    return d
def headline(text): return text_layer(text,F("Bold",88),DARKBG,900)
def footer(text): return text_layer(text,F("Medium",54),DEEP,900,align="center")
def run(SC,picks,tag):
    mode,out=sys.argv[1],sys.argv[2]
    if mode=="stills":
        sheet=Image.new("RGB",(540*len(picks),960),(30,30,30))
        for i,(s,t) in enumerate(picks): sheet.paste(SC[s][0](t).convert("RGB").resize((540,960),Image.LANCZOS),(i*540,0))
        sheet.save(f"{out}/sheet_{tag}.png"); return
    files=[]
    for i,(fn,dur) in enumerate(SC):
        tmp=f"{out}/{tag}{i}.part.mp4"; fin=f"{out}/{tag}{i}.mp4"
        p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-framerate",str(FPS),"-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",tmp],stdin=subprocess.PIPE)
        for f in range(int(dur*FPS)): p.stdin.write(fn(f/FPS).convert("RGB").tobytes())
        p.stdin.close()
        if p.wait()!=0: sys.exit("ffmpeg failed")
        os.rename(tmp,fin); files.append(fin)
    open(f"{out}/list_{tag}.txt","w").write("".join(f"file '{f}'\n" for f in files))
    r=subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",f"{out}/list_{tag}.txt","-c","copy","-movflags","+faststart",sys.argv[3]])
    sys.exit(r.returncode)
