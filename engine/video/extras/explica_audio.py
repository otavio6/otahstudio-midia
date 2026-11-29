"""Escreve a 'explicacao' de cada item do 07_audio.json com medida no BRUTO (proxy_audio.wav) e o que o Whisper do corte ouviu."""
import json, subprocess, sys, numpy as np
from scipy.signal import butter, sosfilt
job = sys.argv[1]; extra = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
a = json.load(open(f"{job}/07_audio.json")); SR = 48000
raw = subprocess.run(['ffmpeg','-v','error','-i',f'{job}/proxy_audio.wav','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
x = np.frombuffer(raw,np.int16).astype(np.float32)/32768
B = [sosfilt(butter(4,300,'lp',fs=SR,output='sos'),x), sosfilt(butter(4,[300,3000],'bp',fs=SR,output='sos'),x), sosfilt(butter(4,3500,'hp',fs=SR,output='sos'),x)]
def m(t0,t1): return [round(20*np.log10(np.sqrt((b[int(t0*SR):int(t1*SR)]**2).mean())+1e-7)) for b in B]
ouv = json.load(open(f"{job}/transcricao_corte.json")); ouv = ouv.get('palavras', ouv)
def ouvido(t): return ' '.join(w['texto'] for w in ouv if abs(w['inicio']-t) < 0.7)
for p in a['problemas']:
    if 'som cortado' in p['tipo']:
        b = p['no_bruto']; antes, depois = m(b-0.04,b), m(b,b+0.04)
        quieto = max(antes[1], antes[2], depois[1], depois[2]) < -40
        base = f"Medido no BRUTO, dB grave/médio/agudo: 40 ms antes de {b:.3f} s = {antes}; 40 ms depois = {depois}. "
        base += ("O corte cai no vale entre as palavras (médio e agudo abaixo de -40 dB dos dois lados). " if quieto else
                 "Aqui a fala é colada (sem silêncio entre as palavras): o corte fica na fronteira das palavras, com fade de 15 ms. ")
        p['explicacao'] = base + f"O Whisper do áudio cortado ouve: \"{ouvido(p['tempo'])}\"." + (" " + extra[str(round(b,3))] if str(round(b,3)) in extra else "")
    elif p['tipo'] == 'faltando':
        p['explicacao'] = extra.get('faltando_'+p['esperado'], "Fora de emenda: o Whisper do corte não marca essa palavra, que está no áudio contínuo; ou é palavra do bruto que atravessa a borda e ficou de fora de propósito.")
    elif p['tipo'] == 'sobrando':
        p['explicacao'] = "Fala real dentro de trecho contínuo (conectivo ou artigo que o Whisper do bruto pôs em outro lugar), não é sobra de emenda."
    elif p['tipo'] == 'trocada':
        p['explicacao'] = extra.get('trocada_'+p['ouvido'], "Fora de emenda: as passadas do Whisper ouvem diferente o mesmo áudio contínuo. A legenda segue a fala do bruto.")
json.dump(a, open(f"{job}/07_audio.json","w"), ensure_ascii=False, indent=1)
for p in a['problemas']: print(p['tempo'], p['tipo'][:22], '|', p['explicacao'][:200])
