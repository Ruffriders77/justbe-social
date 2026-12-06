import sys, subprocess, os
import numpy as np
import reel
from common import *
MODE,OUT,V=sys.argv[1],os.path.abspath(sys.argv[2]),os.path.abspath(sys.argv[3])
def banner(lines, pill=None, w=960, fs=64):
    f=F("Bold",fs); pad=36; rows=[]
    for text,col in lines:
        for l in wrap(text,f,w-2*pad): rows.append((l,col))
    lh=int(fs*1.18); ph=92 if pill else 0
    h=pad*2+ph+lh*len(rows)
    im=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,w-1,h-1),44,fill=DARKBG+(238,)); y=pad
    if pill:
        pf=F("Bold",34); pw=int(d.textlength(pill,font=pf))+56
        d.rounded_rectangle((pad,y,pad+pw,y+68),34,fill=MINT); d.text((pad+pw/2,y+34),pill,font=pf,fill=DARKBG,anchor="mm"); y+=ph
    for l,col in rows: d.text((pad,y),l,font=f,fill=col); y+=lh
    return im
SEGS=[(0.3,2.5,banner([("The Planner.",OFFW)],pill="THE CREW",fs=88)),
      (2.7,4.9,banner([("The Baker.",OFFW)],pill="THE CREW",fs=88)),
      (5.1,7.9,banner([("The Tombola Guy.",MINT)],pill="THE CREW",fs=88))]
CLIP_END=7.95
def env(t,a,b,f=0.25): return max(0.0,min(prog(t,a,f),1-prog(t,b-f,f)))
reel.T4H=text_layer("One link. Everyone picks a job.",F("Bold",88),DARKBG,900)
reel.T4F=text_layer("Reminders go out automatically.",F("Medium",54),DEEP,900,align="center")
product=reel.scene4
def turn2(a_,b_,c_):
    A=text_layer(a_,F("Bold",116),OFFW,960); B=text_layer(b_,F("Bold",116),MINT,960); Cc=text_layer(c_,F("Medium",60),LIGHT,960)
    def fn(t):
        im=canvas(DARKBG)
        a=prog(t,0.05); put(im,A,90,700+(1-a)*40,a)
        a=prog(t,0.7); put(im,B,90,700+A.height+(1-a)*40,a)
        a=prog(t,1.5); put(im,Cc,90,700+A.height+B.height+70+(1-a)*30,a)
        return im
    return fn
TURN=turn2("Every event","needs a crew.","Assemble yours with one link."); END=endcard("Get your crew together.")
def clip_frames():
    p=subprocess.Popen(["ffmpeg","-loglevel","error","-i",V,"-vf","fps=30,scale=1080:1920:flags=lanczos","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
    n=W*H*3; i=0
    while True:
        buf=p.stdout.read(n)
        if len(buf)<n: break
        t=i/FPS; i+=1
        if t>=CLIP_END: continue
        im=Image.fromarray(np.frombuffer(buf,np.uint8).reshape(H,W,3),"RGB").convert("RGBA")
        for a,b,bn in SEGS:
            if a<=t<b:
                e=env(t,a+0.1,b); put(im,bn,60,1330-(1-e)*30,e)
        yield t,im.convert("RGB")
def enc(path):
    return subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-framerate",str(FPS),"-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",path],stdin=subprocess.PIPE)
if MODE=="stills":
    want=[1.5,3.8,6.5]; got=[]
    for t,im in clip_frames():
        if want and t>=want[0]: got.append(im); want.pop(0)
    got+=[TURN(2.5).convert("RGB"),product(4.5).convert("RGB"),END(3.2).convert("RGB")]
    sh=Image.new("RGB",(270*len(got),480))
    for i,g in enumerate(got): sh.paste(g.resize((270,480),Image.LANCZOS),(i*270,0))
    sh.save(OUT+"/sheet_hf4.jpg",quality=80)
else:
    files=[]; tmp=OUT+"/hg0.part.mp4"; p=enc(tmp)
    for t,im in clip_frames(): p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(tmp,OUT+"/hg0.mp4"); files.append(OUT+"/hg0.mp4")
    for i,(fn,dur) in enumerate([(TURN,2.6),(product,4.8),(END,3.4)],1):
        tmp=f"{OUT}/hg{i}.part.mp4"; p=enc(tmp)
        for f in range(int(dur*1.4*FPS)): p.stdin.write(fn(f/FPS/1.4).convert("RGB").tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename(tmp,f"{OUT}/hg{i}.mp4"); files.append(f"{OUT}/hg{i}.mp4")
    open(OUT+"/list_hg.txt","w").write("".join(f"file '{f}'\n" for f in files))
    r=subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",OUT+"/list_hg.txt","-i",V,"-filter_complex","[1:a]atrim=0:7.9,afade=t=out:st=7.4:d=0.5,apad[a]","-map","0:v","-map","[a]","-shortest","-c:v","copy","-c:a","aac","-b:a","160k","-movflags","+faststart",sys.argv[4]])
    sys.exit(r.returncode)
