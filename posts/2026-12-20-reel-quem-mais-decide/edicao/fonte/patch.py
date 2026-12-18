import subprocess,numpy as np
from PIL import Image
V="/home/claude/otahstudio-midia/posts/2026-12-01-teste-02-vou-pensar/video.mp4"
raw=subprocess.run(['ffmpeg','-v','error','-i',V,'-vf',"trim=start_frame=1163:end_frame=1173,setpts=PTS-STARTPTS,crop=1080:400:0:420,scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24",'-frames:v','10','-f','rawvideo','-'],capture_output=True).stdout
f=np.frombuffer(raw,np.uint8).reshape(-1,400,1080,3)
ref=f[0].astype(np.float32)
x0,x1,y0,y1=164,916,68,240
def feather(h,w,m=10):
    a=np.ones((h,w)); r=np.linspace(0,1,m)
    a[:m]*=r[:,None]; a[-m:]*=r[::-1][:,None]; a[:,:m]*=r; a[:,-m:]*=r[::-1]; return a
for i in range(1,len(f)):
    cur=f[i].astype(np.float32); best=None
    for dy in range(-8,9):
        for dx in range(-8,9):
            e=((cur[14:66,120:960]-ref[14+dy:66+dy,120+dx:960+dx])**2).mean()
            if best is None or e<best[0]: best=(e,dy,dx)
    e,dy,dx=best; p=ref[y0+dy:y1+dy,x0+dx:x1+dx]
    Image.fromarray(np.dstack([p,feather(y1-y0,x1-x0)*255]).astype(np.uint8)).save(f'patch_{1163+i}.png'); print(1163+i,round(e,1),dy,dx)
