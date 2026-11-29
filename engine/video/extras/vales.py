"""Acha o vale de energia (grave+médio+agudo) perto de cada borda pedida, já no quadro de 24 fps.
uso: python3 vales.py proxy_audio.wav '[[ini,fim],...]'  -> imprime os trechos ajustados e as medidas"""
import sys, json, subprocess, numpy as np
from scipy.signal import butter, sosfilt
SR = 48000; FPS = 24
raw = subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
x = np.frombuffer(raw,np.int16).astype(np.float32)/32768
B = [sosfilt(butter(4,300,'lp',fs=SR,output='sos'),x), sosfilt(butter(4,[300,3000],'bp',fs=SR,output='sos'),x), sosfilt(butter(4,3500,'hp',fs=SR,output='sos'),x)]
def e(t, w=0.02):
    t = max(t, w)
    return [20*np.log10(np.sqrt((b[int((t-w/2)*SR):int((t+w/2)*SR)]**2).mean())+1e-7) for b in B]
def vale(t, lado, janela=0.09):
    cands = [k/FPS for k in range(int((t-janela)*FPS), int((t+janela)*FPS)+2)]
    return min(cands, key=lambda c: max(e(c)[1], e(c)[2]) + 0.3*e(c)[0])
segs = json.loads(sys.argv[2]); out = []
for a, b in segs:
    a2, b2 = vale(a, 'ini'), vale(b, 'fim'); out.append([round(a2,4), round(b2,4)])
    print(f"{a:.2f}->{a2:.3f} {[round(v) for v in e(a2)]}   {b:.2f}->{b2:.3f} {[round(v) for v in e(b2)]}", file=sys.stderr)
print(json.dumps(out))
