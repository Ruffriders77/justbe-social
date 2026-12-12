import random, math
POLY=[(50,4),(36,6),(25,13),(19,24),(18,33),(13,43),(8,51),(15,54),(15,58),(12,61),(16,64),(15,68),(18,75),(27,80),(37,81),(39,90),(35,100),(82,100),(77,85),(85,72),(91,55),(90,38),(83,20),(68,8)]
def inside(x,y):
    c=False; n=len(POLY)
    for i in range(n):
        x1,y1=POLY[i]; x2,y2=POLY[(i+1)%n]
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
def figure(size,uid,step=4.3,seed=7,lines=True,glow=True,r=(0.7,1.45)):
    rnd=random.Random(seed); pts=[]
    y=3; row=0
    while y<101:
        x=4+(step/2 if row%2 else 0)
        while x<96:
            px=x+rnd.uniform(-1.3,1.3); py=y+rnd.uniform(-1.3,1.3)
            if inside(px,py): pts.append((px,py))
            x+=step
        y+=step*0.87; row+=1
    def col(x,y):
        t=min(1,max(0,(y-5)/93*0.75+(x-10)/80*0.25))
        a=(34,211,238); b=(47,107,255); c=(139,92,246)
        if t<.5: u=t/.5; p,q=a,b
        else: u=(t-.5)/.5; p,q=b,c
        return "#%02x%02x%02x"%tuple(int(p[i]+(q[i]-p[i])*u) for i in range(3))
    out=[f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">']
    if glow: out.append(f'<defs><radialGradient id="{uid}g"><stop offset="0" stop-color="#3b6dff" stop-opacity=".45"/><stop offset="1" stop-color="#3b6dff" stop-opacity="0"/></radialGradient></defs><circle cx="50" cy="48" r="50" fill="url(#{uid}g)"/>')
    if lines:
        for i,(x1,y1) in enumerate(pts):
            for (x2,y2) in pts[i+1:]:
                d=math.hypot(x1-x2,y1-y2)
                if d<step*1.25: out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col((x1+x2)/2,(y1+y2)/2)}" stroke-opacity=".5" stroke-width=".28"/>')
    for (x,y) in pts:
        rr=rnd.uniform(*r); big=rnd.random()<.09
        if big: out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr*2.1:.2f}" fill="{col(x,y)}" fill-opacity=".25"/>')
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr*(1.25 if big else 1):.2f}" fill="{"#ffffff" if big else col(x,y)}"/>')
    out.append('</svg>'); return "".join(out)
