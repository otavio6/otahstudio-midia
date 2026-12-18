set -e
V=/home/claude/otahstudio-midia/posts/2026-12-01-teste-02-vou-pensar/video.mp4
# audio: segmentos com fades curtos + som de sala na cartela
python3 - <<'P'
import subprocess,numpy as np
V="/home/claude/otahstudio-midia/posts/2026-12-01-teste-02-vou-pensar/video.mp4"
SR=48000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
import json
segs=json.load(open('segs.json'))
out=[]
def sala(n):
    r=x[int(55.95*SR):int(57.60*SR)]; f=int(.2*SR); w=np.linspace(0,1,f)[:,None]; y=r.copy()
    while len(y)<n+f: y=np.concatenate([y[:-f],y[-f:]*np.sqrt(1-w)+r[:f]*np.sqrt(w),r[f:]])
    return y[:n]
for s in segs:
    n=round((s['f1']-s['f0'])*SR/24); a=round(s['f0']*SR/24); y=x[a:a+n].copy()
    fi,fo=int((.02 if s['f0']==309 else .008)*SR),int(s.get('fo',.008)*SR); y[:fi]*=np.linspace(0,1,fi)[:,None]
    e=n-int(s.get('corta',0)*SR); y[e-fo:e]*=np.linspace(1,0,fo)[:,None]
    if e<n: y[e:]=0; y[e-fo:]+=sala(n-e+fo)*np.concatenate([np.linspace(0,1,fo),np.ones(n-e)])[:,None]
    out.append(y)
n=round(78*SR/24); c=sala(n); f=int(.05*SR); c[:f]*=np.linspace(.3,1,f)[:,None]; f=int(.25*SR); c[-f:]*=np.linspace(1,0.02,f)[:,None]; out.append(c)
y=np.concatenate(out); y.astype(np.float32).tofile('mix.f32'); print(len(y)/SR)
P
SEL=$(python3 -c "
import json
print('+'.join(f\"between(n,{q['f0']},{q['f1']-1})\" for q in json.load(open('segs.json'))))")
# os trechos sao extraidos um a um (ordem da montagem) e juntados sem perda
: > lista.txt; i=0
for q in $(python3 -c "import json;print(' '.join(f\"{q['f0']}:{q['f1']}\" for q in json.load(open('segs.json'))))"); do ffmpeg -v error -y -i $V -vf "trim=start_frame=${q%:*}:end_frame=${q#*:},setpts=N/24/TB" -r 24 -an -c:v libx264 -qp 0 -preset ultrafast -video_track_timescale 24000 b_$i.mp4; echo "file b_$i.mp4" >> lista.txt; i=$((i+1)); done
ffmpeg -v error -y -f concat -i lista.txt -vf "tpad=stop=78:color=black,setpts=N/24/TB" -r 24 -c:v libx264 -qp 0 -preset ultrafast -video_track_timescale 24000 -colorspace bt709 -color_trc bt709 -color_primaries bt709 base.mp4
ffmpeg -v error -y -i base.mp4 -framerate 24 -i ov3/%04d.png -f f32le -ar 48000 -ac 2 -i mix.f32 -filter_complex "[1:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva444p[ov];[0:v][ov]overlay=format=yuv420,format=yuv420p[v]" -map "[v]" -map 2:a -r 24 -c:v libx264 -preset slow -crf 15 -maxrate 14M -bufsize 20M -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart final.mp4
ffprobe -v error -show_entries format=duration,size:stream=nb_frames,codec_name -of compact final.mp4
