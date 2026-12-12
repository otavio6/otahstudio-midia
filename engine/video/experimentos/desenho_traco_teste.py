import math, subprocess, numpy as np, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont
F="/home/claude/otahstudio-midia/engine/remotion/public/fonts/"
W,H,FPS,DUR=1080,1920,30,4.6
BLUE=(31,79,255); WHITE=(255,255,255); LIME=(212,255,58)
rng=np.random.default_rng(3)
def ease(t): t=min(max(t,0),1); return 1-(1-t)**3
def circle_pts(cx,cy,r,start,turns=1.07,n=400,seed=0):
    ph=np.random.default_rng(seed).uniform(0,6.28,3)
    pts=[]
    for i in range(n):
        a=start+turns*2*math.pi*i/(n-1)
        rr=r*(1+0.025*math.sin(2*a+ph[0])+0.015*math.sin(3*a+ph[1]))+ (i/n)*10
        pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    return pts
def bez(p0,p1,p2,n=120):
    return [((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]) for t in np.linspace(0,1,n)]
strokes=[ # (pts, t0, t1, color)
 (circle_pts(410,960,235,-2.4,seed=1),0.35,1.45,WHITE),
 (circle_pts(670,960,235,-0.9,seed=2),0.85,1.95,WHITE),
 (bez((790,1390),(640,1330),(560,1030)),2.25,2.75,LIME),
 (bez((560,1030),(548,1075),(530,1088),20),2.75,2.85,LIME),
 (bez((560,1030),(585,1068),(604,1078),20),2.75,2.85,LIME),
]
def text_layer(txt,font,size,fill,center):
    ft=ImageFont.truetype(F+font,size); im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    b=d.textbbox((0,0),txt,font=ft); d.text((center[0]-(b[2]-b[0])/2-b[0],center[1]-(b[3]-b[1])/2-b[1]),txt,font=ft,fill=fill)
    return im
texts=[ # layer, t_in
 (text_layer("onde o cliente decide?","Inter-Medium.otf",58,WHITE,(540,560)),0.0),
 (text_layer("preço","Inter-Medium.otf",50,WHITE,(300,960)),1.45),
 (text_layer("confiança","Inter-Medium.otf",50,WHITE,(780,960)),1.95),
 (text_layer("é aqui que ele compra!","CoveredByYourGrace-Regular.ttf",78,LIME,(700,1460)),2.85),
]
grain=[np.clip(rng.normal(0,9,(H,W,1)),-30,30).astype(np.int16) for _ in range(3)]
out="/home/claude/teste_desenho/teste_desenho.mp4"
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",out],stdin=subprocess.PIPE)
nf=int(DUR*FPS)
for f in range(nf):
    t=f/FPS
    surf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(surf)
    c.set_source_rgb(*[v/255 for v in BLUE]); c.paint()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(6)
    for pts,t0,t1,col in strokes:
        k=ease((t-t0)/(t1-t0))
        m=int(len(pts)*k)
        if m<2: continue
        c.set_source_rgb(*[v/255 for v in col]); c.move_to(*pts[0])
        for q in pts[1:m]: c.line_to(*q)
        c.stroke()
    buf=np.frombuffer(surf.get_data(),np.uint8).reshape(H,W,4)[:,:,[2,1,0]]
    im=Image.fromarray(buf.copy())
    for layer,tin in texts:
        a=ease((t-tin)/0.25)
        if a<=0: continue
        L=layer if a>=1 else Image.fromarray((np.asarray(layer)*np.array([1,1,1,a])).astype(np.uint8))
        im.paste(L,(0,0),L)
    arr=np.clip(np.asarray(im).astype(np.int16)+grain[(f//2)%3],0,255).astype(np.uint8)
    p.stdin.write(arr.tobytes())
    if f==nf-1: Image.fromarray(arr).save("/home/claude/teste_desenho/teste_desenho_final.png")
p.stdin.close(); p.wait(); print("done")
