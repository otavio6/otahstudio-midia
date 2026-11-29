"""Recorte fino sem refazer a cor: vídeo tirado do base.mp4 (já com cor), voz do proxy_audio.wav (tempo do bruto).
uso: VIDEO_FPS=24 python3 recortar_base.py JOB '[[ini,fim],...]'  (tempos do bruto)"""
import json, os, sys, subprocess, tempfile, shutil
sys.path.insert(0, "/home/claude/otahstudio-midia/engine/video")
import cortar
from common import FPS
job, segs_b = sys.argv[1], json.loads(sys.argv[2])
velho = json.load(open(os.path.join(job, "03_cortes.json")))
def b2v(b):  # bruto -> tempo no base.mp4 velho
    acc = 0.0
    for s in velho["segmentos"]:
        if s["ini"] - 0.05 <= b <= s["fim"] + 0.05: return acc + max(0.0, b - s["ini"])
        acc += s["fim"] - s["ini"]
    return None
SEG_FADEIN = json.loads(os.environ.get("SEG_FADEIN", "{}"))  # fade de entrada por trecho (s)
SEG_FADE = json.loads(os.environ.get("SEG_FADE", "{}"))  # fade de saída por trecho (s)
SEG_VF = json.loads(os.environ.get("SEG_VF", "{}"))  # filtro de imagem por trecho (ex.: tirar o laranja de um take)
EXTRAS = json.loads(os.environ.get("EXTRAS", "[]"))  # [[arquivo, inicio_no_bruto, fim_no_bruto]] trechos já com cor fora do corte velho
q = lambda t: round(t * FPS) / FPS
segs = [{"ini": q(a), "fim": q(b)} for a, b in segs_b]
tmp = tempfile.mkdtemp(prefix="rb_", dir=job); lista = []
src, wav = os.path.join(job, "base.mp4"), os.path.join(job, "proxy_audio.wav")
for k, s in enumerate(segs):
    n = max(1, round((s["fim"] - s["ini"]) * FPS)); d = n / FPS
    v = b2v(s["ini"]); fonte = src
    if v is None:
        ex = next((e for e in EXTRAS if e[1] - 0.05 <= s["ini"] <= e[2]), None)
        if ex is None: raise SystemExit(f"tempo {s['ini']} fora do corte velho e dos extras")
        fonte, v = os.path.join(job, ex[0]), max(0.0, s["ini"] - ex[1])
    tv = round(v * FPS) / FPS
    out = os.path.join(tmp, f"{k:03d}.mkv")
    fi = float(SEG_FADEIN.get(str(k), 0.015))
    fo = float(SEG_FADE.get(str(k), 0.05 if k == len(segs) - 1 else 0.015))  # fim do último trecho: fade mais longo (revisor 29/11)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, tv - 0.25 / FPS):.5f}", "-i", fonte, "-ss", f"{s['ini']:.5f}", "-i", wav,
                    "-map", "0:v", "-map", "1:a", "-t", f"{d:.5f}",
                    "-af", f"atrim=end={d:.5f},afade=t=in:d={fi},afade=t=out:st={max(0, d - fo):.5f}:d={fo},apad=whole_dur={d:.5f}",
                    *(["-vf", SEG_VF[str(k)]] if str(k) in SEG_VF else []), "-frames:v", str(n), "-c:v", "libx264", "-preset", "medium", "-crf", "10", "-pix_fmt", "yuv420p", "-r", str(FPS),
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "pcm_s24le", "-ar", "48000", out], check=True)
    lista.append(f"file '{out}'")
lp = os.path.join(tmp, "lista.txt"); open(lp, "w").write("\n".join(lista) + "\n")
shutil.copy(os.path.join(job, "03_cortes.json"), os.path.join(job, "03_cortes_auto.json"))
os.replace(src, os.path.join(job, "base_auto.mp4"))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lp, "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", src], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lp, "-vn", "-c:a", "pcm_s24le", os.path.join(job, "base_audio.wav")], check=True)
shutil.rmtree(tmp, ignore_errors=True)
pal = json.load(open(os.path.join(job, "01_analise.json")))["palavras"]
for s in segs:
    s["palavras"] = [i for i, w in enumerate(pal) if s["ini"] <= (w["inicio"] + w["fim"]) / 2 < s["fim"]]
novas, dur = cortar.remapear(pal, segs)
res = {**velho, "segmentos": [{"ini": s["ini"], "fim": s["fim"]} for s in segs], "duracao_final": round(dur, 3), "palavras": novas, "mantidas": [], "manual": "recorte fino à mão (29/11)"}
json.dump(res, open(os.path.join(job, "03_cortes.json"), "w"), ensure_ascii=False, indent=1)
print("duracao", round(dur, 3)); print(" ".join(w["texto"] for w in novas))
