"""Corte manual de um Reel de Teste: trechos (tempo do bruto) tirados do base_cor.mp4 (cor aplicada, mesmo tempo do bruto)
e a voz do proxy_audio.wav. Gera base.mp4, base_audio.wav e 03_cortes.json (palavras remapeadas).
uso: VIDEO_FPS=24 python3 cortar_leve.py JOB '[[ini,fim],...]'"""
import json, os, sys, subprocess, tempfile, shutil
sys.path.insert(0, "/home/claude/otahstudio-midia/engine/video")
import cortar
from common import FPS
job, segs_b = sys.argv[1], json.loads(sys.argv[2])
q = lambda t: round(t * FPS) / FPS
import numpy as np
# revisor 30/11: emendas no silêncio medido. Envelope a cada 5 ms; cada borda vai para o ponto de silêncio mais perto.
_raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(job, "proxy_audio.wav"), "-ac", "1", "-ar", "16000", "-af", "highpass=f=120", "-f", "s16le", "-"], capture_output=True).stdout
_x = np.frombuffer(_raw, np.int16).astype(np.float32) / 32768; _n = 80
ENV = 20 * np.log10(np.sqrt(np.convolve(_x ** 2, np.ones(_n) / _n, "same")[::_n]) + 1e-9)  # dB a cada 5 ms
PISO = float(np.percentile(ENV, 8)); LIM = min(-38.0, PISO + 10)
import math
def _run(i, sinal):  # quantos passos seguidos abaixo do limite a partir de i, na direção sinal
    n = 0
    while 0 <= i < len(ENV) and ENV[i] < LIM: n += 1; i += sinal
    return n
def _fim(b, janela=0.45, folga=float(os.environ.get("FOLGA_FIM", 0.08))):
    """fim do trecho: primeiro ponto depois de b onde começa um silêncio de 80 ms ou mais; entra 'folga' no silêncio."""
    i0, i1 = int(b / 0.005), min(len(ENV) - 1, int((b + janela) / 0.005))
    for i in range(i0, i1):
        r = _run(i, 1)
        if r >= 16: return (i + min(r - 2, int(folga / 0.005))) * 0.005, True
    i2 = min(len(ENV) - 1, int((b + 0.15) / 0.005)); w = ENV[i0:i2 + 1]; return (i0 + int(np.argmin(w))) * 0.005, False
def _ini(a, janela=0.25, folga=float(os.environ.get("FOLGA_INI", 0.06))):
    """começo do trecho: último ponto antes de a onde termina um silêncio de 80 ms ou mais; recua 'folga' dentro dele."""
    i0, i1 = int(a / 0.005), max(0, int((a - janela) / 0.005))
    for i in range(i0, i1, -1):
        r = _run(i, -1)
        if r >= 16: return (i - min(r - 2, int(folga / 0.005))) * 0.005, True
    return a, False  # sem silêncio antes: entra na palavra com fade (não puxa a palavra anterior)
segs = []
for k, seg in enumerate(segs_b):
    a, b = seg[0], seg[1]; modo = seg[2] if len(seg) > 2 else ""
    a2, oka = (a, False) if "ini_exato" in modo else _ini(a)
    b2, okb = (b, False) if "fim_exato" in modo else _fim(b)
    if k == len(segs_b) - 1: b2, okb = _fim(b, folga=float(os.environ.get("CAUDA_FIM", 0.6)))
    ini = math.floor(a2 * FPS + 1e-6) / FPS; fim = math.ceil(b2 * FPS - 1e-6) / FPS  # arredonda para fora (não volta para dentro da palavra)
    import re as _re
    _p = _re.search(r"pausa=([\d.]+)", modo); _f = _re.search(r"fo=([\d.]+)", modo)
    _fi = _re.search(r"fi=([\d.]+)", modo)
    segs.append({"ini": ini, "fim": fim, "fi": float(_fi.group(1)) if _fi else (0.015 if oka else 0.03), "fo": float(_f.group(1)) if _f else (0.015 if okb else 0.03),
                 "pausa": float(_p.group(1)) if _p else 0.0,
                 "tom": float(_re.search(r"tom=([\d.]+)", modo).group(1)) if "tom=" in modo else None,
                 "ganho": float(_re.search(r"ganho=(-?[\d.]+)", modo).group(1)) if "ganho=" in modo else None})  # pedaços da mesma tomada: mesmo ganho
    print(f"trecho {k}: {a:.2f}-{b:.2f} -> {ini:.3f}-{fim:.3f}  silêncio {'ok' if oka else 'NÃO'} / {'ok' if okb else 'NÃO'}")
tmp = tempfile.mkdtemp(prefix="cl_", dir=job); lista = []
src, wav = os.path.join(job, "base_cor.mp4"), os.path.join(job, "proxy_audio.wav")
_mp = os.path.join(job, "mapa.json"); MAPA = json.load(open(_mp)) if os.path.exists(_mp) else None
def vtempo(t):  # tempo do bruto -> tempo no base_cor (quando a cor foi tratada só nos trechos)
    if not MAPA: return t
    for a, b, off in MAPA:
        if a - 1e-3 <= t <= b + 1e-3: return off + (t - a)
    raise SystemExit(f"tempo {t:.2f} fora dos trechos tratados (mapa.json)")
for k, s in enumerate(segs):
    n0 = max(1, round((s["fim"] - s["ini"]) * FPS)); d0 = n0 / FPS
    np_ = round(s.get("pausa", 0) * FPS); n = n0 + np_; d = n / FPS  # pausa: segura o último quadro e põe silêncio (respiro que não existia no bruto)
    out = os.path.join(tmp, f"{k:03d}.mkv")
    fi, fo = s["fi"], (float(os.environ.get("FO_FIM", 0.35)) if k == len(segs) - 1 else s["fo"])  # revisor: fim sem silêncio digital seco
    _af = f"atrim=end={d0:.5f},afade=t=in:d={fi},afade=t=out:st={max(0, d0 - fo):.5f}:d={fo}"
    if s.get("tom") is not None and np_:  # pausa com o ruído da sala (tirado de um silêncio do próprio bruto), sem silêncio digital
        _pad = d - d0
        _aud = ["-ss", f"{s['tom']:.5f}", "-t", f"{_pad + 0.05:.5f}", "-i", wav,
                "-filter_complex", f"[1:a]{_af},asetpts=PTS-STARTPTS[a0];[2:a]atrim=end={_pad:.5f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0, _pad - 0.01):.5f}:d=0.01[a1];[a0][a1]concat=n=2:v=0:a=1[a]",
                "-map", "0:v", "-map", "[a]", "-t", f"{d:.5f}"]
    else:
        _aud = ["-map", "0:v", "-map", "1:a", "-t", f"{d:.5f}", "-af", f"{_af},apad=whole_dur={d:.5f}"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, vtempo(s['ini']) - 0.25 / FPS):.5f}", "-i", src, "-ss", f"{s['ini']:.5f}", "-i", wav,
                    *_aud,
                    *(["-vf", f"tpad=stop_mode=clone:stop_duration={np_ / FPS:.5f}"] if np_ else []),
                    "-frames:v", str(n), "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p", "-r", str(FPS),
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "pcm_s24le", "-ar", "48000", out], check=True)
    if os.environ.get("NIVELAR"):  # tomadas com volume diferente (revisor 30/11): cada trecho vai a -16 LUFS antes do mix final
        import re as _r2
        o = subprocess.run(["ffmpeg", "-hide_banner", "-i", out, "-map", "0:a", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
        m = _r2.findall(r"I:\s+(-?[\d.]+) LUFS", o)
        if m and float(m[-1]) > -70:
            g = s["ganho"] if s.get("ganho") is not None else max(-8.0, min(8.0, -16.0 - float(m[-1]))); out2 = out.replace(".mkv", "_n.mkv")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-c:v", "copy", "-af", f"volume={g:.2f}dB", "-c:a", "pcm_s24le", out2], check=True)
            os.replace(out2, out); print(f"  trecho {k}: {float(m[-1]):.1f} LUFS, ganho {g:+.1f} dB")
    lista.append(f"file '{out}'")
lp = os.path.join(tmp, "lista.txt"); open(lp, "w").write("\n".join(lista) + "\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lp, "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", os.path.join(job, "base.mp4")], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lp, "-vn", "-c:a", "pcm_s24le", os.path.join(job, "base_audio.wav")], check=True)
shutil.rmtree(tmp, ignore_errors=True)
pal = json.load(open(os.path.join(job, "01_analise.json")))["palavras"]
for s in segs:
    s["palavras"] = [i for i, w in enumerate(pal) if s["ini"] <= (w["inicio"] + w["fim"]) / 2 < s["fim"]]
for s in segs: s["fim"] += s.get("pausa", 0)  # a pausa entra na conta do tempo (as palavras do trecho já foram escolhidas)
novas, dur = cortar.remapear(pal, segs)
res = {"segmentos": [{"ini": s["ini"], "fim": s["fim"]} for s in segs], "duracao_final": round(dur, 3), "palavras": novas, "mantidas": [], "manual": "corte leve à mão (Reel de Teste)"}
json.dump(res, open(os.path.join(job, "03_cortes.json"), "w"), ensure_ascii=False, indent=1)
print("ok", round(dur, 2), "s", len(novas), "palavras")
