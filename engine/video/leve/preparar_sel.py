"""Preparo rápido de um Reel de Teste: em vez de tratar a cor do bruto inteiro, trata só os trechos que entram no corte
(com folga de 0,6 s). Gera proxy.mp4 (só os trechos, emendados), mapa.json (tempo do bruto -> tempo do proxy),
proxy_audio.wav (bruto inteiro), 01_analise.json (palavras) e base_cor.mp4.
uso: VIDEO_FPS=24 python3 preparar_sel.py BRUTO JOB palavras.json '[[ini,fim],...]'"""
import json, os, sys, subprocess, tempfile, shutil
sys.path.insert(0, "/home/claude/otahstudio-midia/engine/video")
from common import proxy_sdr, FPS
bruto, job, pal, segs = sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3], json.loads(sys.argv[4])
os.makedirs(job, exist_ok=True)
F = 1.0
blocos = []
for s in sorted(segs, key=lambda x: x[0]):
    a, b = max(0, s[0] - F), s[1] + F
    if blocos and a <= blocos[-1][1]: blocos[-1][1] = max(blocos[-1][1], b)
    else: blocos.append([a, b])
tmp = tempfile.mkdtemp(prefix="ps_", dir=job); lista = []; mapa = []; off = 0.0
for k, (a, b) in enumerate(blocos):
    n = round((b - a) * FPS); d = n / FPS; out = os.path.join(tmp, f"{k:02d}.mp4")
    proxy_sdr(bruto, out, ini=round(a * FPS) / FPS, dur=d)
    mapa.append([round(a * FPS) / FPS, round(a * FPS) / FPS + d, off]); off += d
    lista.append(f"file '{out}'")
open(os.path.join(tmp, "l.txt"), "w").write("\n".join(lista) + "\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "l.txt"), "-an", "-c:v", "copy", os.path.join(job, "proxy.mp4")], check=True)
shutil.rmtree(tmp, ignore_errors=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", bruto, "-vn", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s24le", os.path.join(job, "proxy_audio.wav")], check=True)
json.dump(mapa, open(os.path.join(job, "mapa.json"), "w"), indent=1)
ws = json.load(open(pal)); ws = ws.get("palavras", ws)
an = os.path.join(job, "01_analise.json")
if not os.path.exists(an):
    json.dump({"palavras": [{"texto": w["texto"], "inicio": w["inicio"], "fim": w["fim"]} for w in ws]}, open(an, "w"), ensure_ascii=False)
cv = "/home/claude/otahstudio-midia/engine/video"
subprocess.run([sys.executable, os.path.join(cv, "cor.py"), "diagnostico", job], check=True, cwd=cv)
subprocess.run([sys.executable, os.path.join(cv, "cor.py"), "aplicar", job], check=True, cwd=cv)
os.remove(os.path.join(job, "proxy.mp4"))
print("pronto", job, round(off, 2), "s de vídeo tratado")
