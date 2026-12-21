import subprocess,numpy as np,sys
V="/home/claude/otahstudio-midia/posts/2026-12-01-teste-07-termina-a-conversa-com-uma-data/video.mp4"; SR=48000; sp=SR//24
m=sys.argv[1]; S={'B1':[(371,464),(648,1176)],'B2':[(432,464),(648,1176)],'A':[(6,93),(648,1176)]}[m]; tail=138
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
room=x[int(61.3*SR):int(63.55*SR)]
def sala(n):
    f=int(.2*SR); w=np.linspace(0,1,f)[:,None]; y=room.copy()
    while len(y)<n+f: y=np.concatenate([y[:-f],y[-f:]*np.sqrt(1-w)+room[:f]*np.sqrt(w),room[f:]])
    return y[:n].copy()
def seg(a,b,fi=.008,fo=.012):
    y=x[round(a*sp):round(b*sp)].copy(); n=len(y); i,o=int(fi*SR),int(fo*SR); r=sala(n)
    y[:i]=y[:i]*np.linspace(0,1,i)[:,None]+r[:i]*np.linspace(1,0,i)[:,None]; y[-o:]=y[-o:]*np.linspace(1,0,o)[:,None]+r[-o:]*np.linspace(0,1,o)[:,None]; return y
S2=[(a,b+(.6 if b==1176 else 0)) for a,b in S]; au=[seg(*s) for s in S2]; c=sala((sum(b-a for a,b in S)+tail)*sp-sum(len(q) for q in au)); f=int(.3*SR); c[-f:]*=np.linspace(1,.02,f)[:,None]; au.append(c)
y=np.concatenate(au); y.astype(np.float32).tofile('mix.f32'); print(len(y)/SR, len(y)//sp)
open('l.txt','w').write(''.join(f"file b{i}.mp4\n" for i in range(len(S))))
for i,(a,b) in enumerate(S): subprocess.check_call(['ffmpeg','-v','error','-y','-i',V,'-vf',f"trim=start_frame={a}:end_frame={b},setpts=N/24/TB",'-r','24','-an','-c:v','libx264','-qp','0','-preset','ultrafast','-video_track_timescale','24000',f'b{i}.mp4'])
subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-i','l.txt','-vf',f"tpad=stop={tail}:stop_mode=clone,setpts=N/24/TB",'-r','24','-c:v','libx264','-qp','0','-preset','ultrafast','-video_track_timescale','24000','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','base.mp4'])
subprocess.check_call(f"""ffmpeg -v error -y -i base.mp4 -framerate 24 -i ov{m}/%04d.png -f f32le -ar 48000 -ac 2 -i mix.f32 -filter_complex "[1:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva444p[ov];[0:v][ov]overlay=format=yuv420:shortest=1,format=yuv420p[v]" -map "[v]" -map 2:a -r 24 -c:v libx264 -preset slow -crf 15 -maxrate 14M -bufsize 20M -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart -shortest final{m}.mp4""",shell=True)
