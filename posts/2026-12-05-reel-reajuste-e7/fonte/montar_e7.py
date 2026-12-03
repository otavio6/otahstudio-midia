import subprocess, numpy as np, wave
from PIL import Image
D='/tmp/claude-0/-home-claude-otahstudio-midia/e2ffb864-d8b2-5ca2-b0af-9e1b0137dcb3/scratchpad/reaj3'
# segments: (source, duration, kind)
segs=[("m01",2.4),("m02",2.6),("m03",5.4),("s04",0.55),("s05",0.55),("s06",0.65),("s07",1.8)]
fades=[0.2,0.2,0.2,0.08,0.08,0.08]
starts=[0];t=segs[0][1]
for i in range(1,len(segs)):
    starts.append(t-fades[i-1]); t=t-fades[i-1]+segs[i][1]
total=t
pills=[(183,502,102,50),(533,502,172,50),(152,561,188,51)]
ins=[];fc=[]
for i,(n,d) in enumerate(segs):
    num=n[1:]
    bg=Image.open(f"{D}/{num}.png").convert('RGB').getpixel((12,700)); bg='0x%02X%02X%02X'%bg
    if n[0]=='m': ins+=['-t',str(d),'-i',f'{D}/motion/{num}.mp4']
    else: ins+=['-loop','1','-framerate','30','-t',str(d),'-i',f'{D}/{num}.png']
    extra=''
    if num=='03':
        for k,(x,y,w,h) in enumerate(pills):
            t0=1.4+k*0.9
            extra+=f",drawbox=x={x+3}:y={y+3+250}:w={w-6}:h={h-6}:color=0x1F4FFF@0.22:t=fill:enable='gte(t,{t0})'"
        extra+=f",drawbox=x=247:y={681+250}:w=7:h=42:color=white:t=fill:enable='lt(mod(t,1),0.5)*gte(t,1.2)'"
    fc.append(f"[{i}:v]trim=0:{d},setpts=PTS-STARTPTS,scale=1080:1350:in_color_matrix=bt601,format=rgb24,pad=1080:1920:0:250:color={bg},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,fps=30,setsar=1{extra}[v{i}]")
# nota overlay on segment 3
ins+=['-loop','1','-framerate','30','-t','5.4','-i',f'{D}/gfx/nota.png']
ni=len(segs)
fc.append(f"[{ni}:v]format=rgba,fade=t=in:st=3.9:d=0.25:alpha=1,setpts=PTS-STARTPTS[nt]")
fc[2]=fc[2].replace('[v2]','[v2a]'); fc.append("[v2a][nt]overlay=x=40:y=1290:shortest=1[v2]")
prev='v0'
for i in range(1,len(segs)):
    fc.append(f"[{prev}][v{i}]xfade=transition=fade:duration={fades[i-1]}:offset={starts[i]:.3f}[x{i}]"); prev=f'x{i}'
# audio
sr=48000; N=int(total*sr)+sr; tt=np.arange(N)/sr; out=np.zeros(N)
f=lambda n:440*2**((n-69)/12)
chords=[[57,64,67,72],[53,60,64,69],[48,55,64,67],[55,62,67,71]]
seg=total/4
for ci,ch in enumerate(chords):
    s0=ci*seg; env=np.clip((tt-s0+0.3)/0.6,0,1)*np.clip((s0+seg+0.3-tt)/0.6,0,1)
    for nn in ch[:3]:
        fr=f(nn-12); out+=env*0.06*(np.sin(2*np.pi*fr*tt)+np.sin(2*np.pi*fr*1.004*tt))
    # pluck arpeggio, 8ths at 84 bpm
    step=60/84/2
    for k,b in enumerate(np.arange(s0,min(s0+seg,total),step)):
        nn=ch[k%4]; fr=f(nn); i0=int(b*sr); L=int(0.5*sr); x=np.arange(L)/sr
        out[i0:i0+L]+=0.16*(np.sin(2*np.pi*fr*x)+0.4*np.sin(2*np.pi*2*fr*x))*np.exp(-x*7)
beat=60/84
for b in np.arange(0,total,beat):
    i0=int(b*sr); L=int(0.22*sr); x=np.arange(L)/sr
    out[i0:i0+L]+=0.30*np.sin(2*np.pi*(60+70*np.exp(-x*25))*x)*np.exp(-x*16)
def pop(t0,amp=0.5,fr=1000):
    i0=int(t0*sr); L=int(0.08*sr); x=np.arange(L)/sr
    out[i0:i0+L]+=amp*np.sin(2*np.pi*fr*(1-x*3)*x)*np.exp(-x*45)
ev=[0.3,0.5,starts[1]+0.5,starts[2]+0.6]+[starts[2]+1.4+k*0.9 for k in range(3)]+[starts[2]+3.9,starts[4],starts[5],starts[6]]
for k,e in enumerate(ev): pop(e,0.55,900+60*(k%5))
out=out[:int(total*sr)]; out=out/np.max(np.abs(out))*0.7
pcm=(np.stack([out,out],1)*32767).astype(np.int16)
w=wave.open(f'{D}/trilha.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes()); w.close()
ins+=['-i',f'{D}/trilha.wav']
fc.append(f"[{ni+1}:a]highpass=f=70,equalizer=f=90:t=q:w=1:g=-5,afade=t=out:st={total-0.3:.3f}:d=0.25,loudnorm=I=-14:TP=-2.5:LRA=11,aresample=48000[a]")
cmd=['ffmpeg','-y','-loglevel','error']+ins+['-filter_complex',';'.join(fc),'-map',f'[{prev}]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-r','30','-c:a','aac','-b:a','192k','-t',f'{total:.3f}','-movflags','+faststart',f'{D}/video.mp4']
subprocess.run(cmd,check=True); print('total',round(total,2),'starts',[round(s,2) for s in starts])
