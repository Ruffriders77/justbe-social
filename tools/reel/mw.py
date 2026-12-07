import sys, subprocess, os, json
import numpy as np
import reel
from common import *
PLAN=json.load(open(sys.argv[1])); V=os.path.abspath(sys.argv[2]); OUT=os.path.abspath(sys.argv[3]); MODE=sys.argv[4] if len(sys.argv)>4 else "render"
os.makedirs(OUT,exist_ok=True)
def banner(text, pill, col=OFFW, w=960, fs=70):
    f=F("Bold",fs); pad=36; rows=wrap(text,f,w-2*pad); lh=int(fs*1.18); ph=92
    h=pad*2+ph+lh*len(rows); im=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,w-1,h-1),44,fill=DARKBG+(238,)); y=pad
    pf=F("Bold",34); pw=int(d.textlength(pill,font=pf))+56
    d.rounded_rectangle((pad,y,pad+pw,y+68),34,fill=MINT); d.text((pad+pw/2,y+34),pill,font=pf,fill=DARKBG,anchor="mm"); y+=ph
    for l in rows: d.text((pad,y),l,font=f,fill=col); y+=lh
    return im
def env(t,a,b,f=0.25): return max(0.0,min(prog(t,a,f),1-prog(t,b-f,f)))
def card3(a_,b_,c_,pill=None):
    A=text_layer(a_,F("Bold",112),OFFW,960); B=text_layer(b_,F("Bold",92),MINT,960); Cc=text_layer(c_,F("Medium",58),LIGHT,960)
    def fn(t):
        im=canvas(DARKBG); y0=640
        if pill:
            pf=F("Bold",44); d=ImageDraw.Draw(im); pw=int(d.textlength(pill,font=pf))+80
            a=prog(t,0.02); p=Image.new("RGBA",(pw,96),(0,0,0,0)); pd=ImageDraw.Draw(p); pd.rounded_rectangle((0,0,pw-1,95),48,fill=MINT); pd.text((pw/2,48),pill,font=pf,fill=DARKBG,anchor="mm"); put(im,p,90,y0-150,a)
        a=prog(t,0.1); put(im,A,90,y0+(1-a)*40,a)
        a=prog(t,0.8); put(im,B,90,y0+A.height+30+(1-a)*40,a)
        a=prog(t,1.6); put(im,Cc,90,y0+A.height+B.height+100+(1-a)*30,a)
        return im
    return fn
W_=PLAN["warn"]; J=PLAN["join"]; P=PLAN["product"]; E=PLAN["end"]
WARN=card3(*W_["lines"],pill=W_.get("pill")); JOIN=card3(*J["lines"])
reel.T4H=text_layer(P["head"],F("Bold",88),DARKBG,900); reel.T4F=text_layer(P["foot"],F("Medium",54),DEEP,900,align="center")
END=endcard(E["line"])
def shot_frames(s):
    f=s["out"]/(s["b"]-s["a"])
    p=subprocess.Popen(["ffmpeg","-loglevel","error","-ss",str(s["a"]),"-to",str(s["b"]),"-i",V,"-vf",f"setpts={f:.4f}*PTS,fps=30,scale=1080:1920:flags=lanczos","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
    n=W*H*3; i=0; N=int(s["out"]*FPS); bn=banner(s["text"],s["pill"],MINT if s.get("mint") else OFFW); last=None
    while i<N:
        buf=p.stdout.read(n)
        if len(buf)<n:
            if last is None: break
            buf=last
        last=buf; t=i/FPS; i+=1
        im=Image.fromarray(np.frombuffer(buf,np.uint8).reshape(H,W,3),"RGB").convert("RGBA")
        e=env(t,s.get("in",0.35),s["out"]-0.1); put(im,bn,60,s["y"]-(1-e)*30,e); yield im.convert("RGB")
    p.stdout.close(); p.wait()
def enc(path):
    return subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-framerate",str(FPS),"-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",path],stdin=subprocess.PIPE)
def scene(fn,dur,slow=1.0):
    for f in range(int(dur*FPS)): yield fn(f/FPS/slow).convert("RGB")
if MODE=="stills":
    got=[WARN(3.0).convert("RGB")]
    for s in PLAN["shots"]:
        fr=list(shot_frames(dict(s,out=min(s["out"],1.6)))); got.append(fr[-8])
    got+=[JOIN(3.0).convert("RGB"),reel.scene4(4.5).convert("RGB"),END(3.2).convert("RGB")]
    sh=Image.new("RGB",(216*len(got),384))
    for i,g in enumerate(got): sh.paste(g.resize((216,384),Image.LANCZOS),(i*216,0))
    sh.save(OUT+"/sheet_mw.jpg",quality=78); sys.exit(0)
parts=[("w",scene(WARN,W_["dur"]))]+[(f"s{i}",shot_frames(s)) for i,s in enumerate(PLAN["shots"])]+[("j",scene(JOIN,J["dur"])),("p",scene(reel.scene4,P["dur"],P["dur"]/4.8)),("e",scene(END,E["dur"],E["dur"]/3.4))]
files=[]
for name,gen in parts:
    tmp=f"{OUT}/{name}.part.mp4"; p=enc(tmp)
    for im in gen: p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(tmp,f"{OUT}/{name}.mp4"); files.append(f"{OUT}/{name}.mp4")
open(OUT+"/list.txt","w").write("".join(f"file '{f}'\n" for f in files))
r=subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",OUT+"/list.txt","-c","copy","-movflags","+faststart",OUT+"/video.mp4"]); sys.exit(r.returncode)
