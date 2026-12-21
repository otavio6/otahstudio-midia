import subprocess,numpy as np,sys
V="/home/claude/otahstudio-midia/posts/2026-11-24-reel-concorrente/reel.mp4"; SR=48000; sp=SR//24
m=sys.argv[1]
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
room=x[int(33.95*SR):int(36.45*SR)]
def sala(n):
    f=int(.2*SR); w=np.linspace(0,1,f)[:,None]; y=room.copy()
    while len(y)<n+f: y=np.concatenate([y[:-f],y[-f:]*np.sqrt(1-w)+room[:f]*np.sqrt(w),room[f:]])
    return y[:n].copy()
def seg(a,b,fi,fo): 
    y=x[round(a*sp):round(b*sp)].copy(); n=len(y); i,o=int(fi*SR),int(fo*SR); r=sala(n)
    y[:i]=y[:i]*np.linspace(0,1,i)[:,None]+r[:i]*np.linspace(1,0,i)[:,None]; y[-o:]=y[-o:]*np.linspace(1,0,o)[:,None]+r[-o:]*np.linspace(0,1,o)[:,None]; return y
def vf(n,flt): subprocess.check_call(['ffmpeg','-v','error','-y','-i',V,'-vf',flt,'-r','24','-an','-c:v','libx264','-qp','0','-preset','ultrafast','-video_track_timescale','24000',n])
if m=='B':
    au=[seg(583,633,.004,.01),seg(106,572,.01,.012)]; c=sala(84*sp); f=int(.3*SR); c[-f:]*=np.linspace(1,.02,f)[:,None]; au.append(c)
    vf('b0.mp4',"trim=start_frame=583:end_frame=633,setpts=N/24/TB,crop=380:420:350:1120,scale=570:630:flags=lanczos,unsharp=5:5:0.5:3:3:0,pad=1080:1920:255:871:black")
    vf('b1.mp4',"trim=start_frame=106:end_frame=572,setpts=N/24/TB")
    open('l.txt','w').write("file b0.mp4\nfile b1.mp4\n"); tail=84
elif m=='C':
    a0,a1=int(4.585*SR),int(4.685*SR); n=a1-a0; g=1+.78*np.sin(np.pi*np.linspace(0,1,n))**.5; x[a0:a1]=x[a0:a1]*g[:,None]; au=[seg(0,634,.01,.012)]; c=sala(102*sp); f=int(.3*SR); c[-f:]*=np.linspace(1,.02,f)[:,None]; au.append(c)
    vf('b2.mp4',"trim=start_frame=0:end_frame=105,setpts=N/24/TB,crop=1080:1090:0:584,pad=1080:1920:0:0:black")
    vf('b1.mp4',"trim=start_frame=105:end_frame=412,setpts=N/24/TB")
    vf('b3.mp4',"trim=start_frame=412:end_frame=504,setpts=N/24/TB,crop=1080:1160:0:545,scale=760:816:flags=lanczos,pad=1080:1920:160:740:black")
    vf('b4.mp4',"trim=start_frame=504:end_frame=583,setpts=N/24/TB")
    vf('b0.mp4',"trim=start_frame=583:end_frame=633,setpts=N/24/TB,crop=380:420:350:1120,scale=400:442:flags=lanczos,pad=1080:1920:340:270:black")
    open('l.txt','w').write("file b2.mp4\nfile b1.mp4\nfile b3.mp4\nfile b4.mp4\nfile b0.mp4\n"); tail=103
else:
    q=x.copy(); a0,a1=int(4.585*SR),int(4.685*SR); n=a1-a0; g=1+.78*np.sin(np.pi*np.linspace(0,1,n))**.5; x[a0:a1]=x[a0:a1]*g[:,None]; au=[seg(106,634,.01,.012)]; c=sala(93*sp); f=int(.3*SR); c[-f:]*=np.linspace(1,.02,f)[:,None]; au.append(c)
    vf('b1.mp4',"trim=start_frame=106:end_frame=583,setpts=N/24/TB")
    vf('b0.mp4',"trim=start_frame=583:end_frame=633,setpts=N/24/TB,crop=380:420:350:1120,scale=400:442:flags=lanczos,pad=1080:1920:340:900:black")
    open('l.txt','w').write("file b1.mp4\nfile b0.mp4\n"); tail=94
y=np.concatenate(au)*(10**(-.4/20) if m=='C' else 1); y.astype(np.float32).tofile('mix.f32'); print(len(y)/SR)
subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-i','l.txt','-vf',f"tpad=stop={tail}:color=black,setpts=N/24/TB",'-r','24','-c:v','libx264','-qp','0','-preset','ultrafast','-video_track_timescale','24000','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','base.mp4'])
subprocess.check_call(f"""ffmpeg -v error -y -i base.mp4 -framerate 24 -i ov{m}/%04d.png -f f32le -ar 48000 -ac 2 -i mix.f32 -filter_complex "[1:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva444p[ov];[0:v][ov]overlay=format=yuv420,format=yuv420p[v]" -map "[v]" -map 2:a -r 24 -c:v libx264 -preset slow -crf 15 -maxrate 14M -bufsize 20M -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart -shortest final{m}.mp4""",shell=True)
