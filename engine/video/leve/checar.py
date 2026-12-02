#!/usr/bin/env python3
"""Checagem automática de um Reel de Teste (formato leve), antes de chamar o revisor.

Mede o que é número e não depende de julgamento (régua fixa em docs/REVISOR.md):
resolução, quadros, volume, pico, duração, gancho no quadro 0, tempo e leitura de cada
bloco de legenda, nível do som em cada emenda, silêncio digital, legenda do post e zona segura.

uso: checar.py <pasta do job> [pasta do post]
saída: <job>/checagem.json e um resumo no terminal. Código de saída 1 se algo reprovar.
"""
import json, os, re, subprocess, sys
import numpy as np

job = sys.argv[1]
post = sys.argv[2] if len(sys.argv) > 2 else None
video = os.path.join(job, "final.mp4")
itens = []


def item(nome, ok, valor, regra, onde=None, nivel=None):
    # nivel: "ok", "atencao" (vai para o revisor conferir, não reprova) ou "reprova"
    nivel = nivel or ("ok" if ok else "reprova")
    itens.append({"item": nome, "nivel": nivel, "ok": nivel != "reprova", "valor": valor, "regra": regra, **({"onde": onde} if onde else {})})


def sh(*a):
    return subprocess.run(a, capture_output=True, text=True)


# 1. resolução, quadros, duração
p = json.loads(sh("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration", "-of", "json", video).stdout)
st = p["streams"][0]; n, d = st["r_frame_rate"].split("/"); fps = float(n) / float(d); dur = float(p["format"]["duration"])
item("resolução", (st["width"], st["height"]) == (1080, 1920), f'{st["width"]}x{st["height"]}', "1080x1920")
item("quadros", abs(fps - 24) < 0.01, round(fps, 3), "24 fps")
_max = float(os.environ.get("MAX_DUR", 28))  # Reel de Teste: 28 s; reel normal com a ideia completa (regra do Otávio, 01/12): MAX_DUR=90
item("duração", dur <= _max, round(dur, 2), f"até {_max:g} s")

# 2. volume e pico real
r = sh("ffmpeg", "-nostats", "-i", video, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-").stderr
lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]); pico = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1])
item("volume", -15 <= lufs <= -13, lufs, "-15 a -13 LUFS")
item("pico real", pico <= -1.0, pico, "até -1 dBTP")

# áudio do final, mono 48 kHz
x = np.frombuffer(sh_b := subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vn", "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
SR = 48000


def dbfs(a, b):
    s = x[max(0, int(a * SR)):max(int(a * SR) + 1, int(b * SR))]
    return float(20 * np.log10(np.sqrt(np.mean(s.astype(np.float64) ** 2)) + 1e-12))


# 3. emendas: som nos 20 ms antes do fade de cada corte
cortes = json.load(open(os.path.join(job, "03_cortes.json")))
t = 0.0; emendas = []
for s in cortes["segmentos"][:-1]:
    t += s["fim"] - s["ini"]
    emendas.append(round(t, 3))
# ruído de sala do próprio vídeo (o volume final muda o nível absoluto, então a régua é relativa a ele)
jan = [dbfs(a / 50, a / 50 + 0.02) for a in range(int(dur * 50) - 1)]
piso = float(np.percentile(jan, 5))
med = [{"tempo": e, "dbfs": round(dbfs(e - 0.035, e - 0.015), 1)} for e in emendas]
suspeitas = [e for e in med if e["dbfs"] > piso + 12]
item("emendas", True, f"{len(emendas)} emendas; ruído de sala {piso:.0f} dBFS; {len(suspeitas)} com voz ainda soando no corte",
     "corte com som até 12 dB acima do ruído de sala; acima disso, confirmar na transcrição que o corte cai entre duas palavras",
     suspeitas or None, nivel="atencao" if suspeitas else "ok")

# 4. silêncio digital maior que 30 ms
z = np.abs(x) < 1e-5; buracos = []; i = 0; N = len(z)
while i < N:
    if z[i]:
        j = i
        while j < N and z[j]: j += 1
        if (j - i) / SR > 0.03 and i > 0 and j < N - 1: buracos.append({"de": round(i / SR, 3), "ate": round(j / SR, 3)})
        i = j
    else: i += 1
item("silêncio digital", not buracos, f"{len(buracos)} trechos", "nenhum silêncio absoluto > 30 ms no meio do vídeo", buracos or None)

# 5. blocos de legenda: tempo na tela e leitura
blocos = [b for b in cortes["palavras"] if not b.get("oculta")]
# revisor 02/12: conta só o tempo em que o bloco aparece (cena com "legenda": false esconde; bloco que começa nela nunca aparece)
_mp = os.path.join(job, "montagem.json")
_ocultas = [(c["de"], c["ate"]) for c in json.load(open(_mp))["cenas"] if c.get("legenda") is False] if os.path.exists(_mp) else []
def _visivel(a_, b_):
    if any(x - 0.05 <= a_ < y for x, y in _ocultas): return 0.0
    v = b_ - a_
    for x, y in _ocultas: v -= max(0.0, min(b_, y) - max(a_, x))
    return v
sem_tela = []
curtos, rapidos = [], []
for k, b in enumerate(blocos):
    fim = blocos[k + 1]["inicio"] if k + 1 < len(blocos) else min(dur, b["fim"] + 0.6)
    txt = b["texto"].replace("\n", " ")
    tela = _visivel(b["inicio"], fim)
    if tela <= 0:
        sem_tela.append({"tempo": round(b["inicio"], 2), "texto": txt}); continue
    tela = max(0.001, tela)
    cps = len(txt) / tela
    if tela < 0.8: curtos.append({"tempo": round(b["inicio"], 2), "texto": txt, "s": round(tela, 2), "reprova": tela < 0.6})
    if cps > 20: rapidos.append({"tempo": round(b["inicio"], 2), "texto": txt, "car_por_s": round(cps, 1), "reprova": cps > 30})
if sem_tela: item("fala sem legenda", True, f"{len(sem_tela)} blocos escondidos por cena (conferir se a cena mostra a frase)", "toda frase falada aparece em legenda ou na cena", sem_tela, nivel="atencao")
def niv(l): return "reprova" if any(i["reprova"] for i in l) else ("atencao" if l else "ok")
item("bloco mínimo", True, f"{len(curtos)} blocos abaixo de 0,8 s", "reprova abaixo de 0,6 s; atenção de 0,6 a 0,8 s", curtos or None, nivel=niv(curtos))
item("leitura", True, f"{len(rapidos)} blocos acima de 20 car/s", "reprova acima de 30 caracteres por segundo; atenção de 20 a 30", rapidos or None, nivel=niv(rapidos))

# 6. gancho: palavras e presença no quadro 0
gh = os.path.join(job, "cenas", "gancho.html")
if os.path.exists(gh):
    txt = " ".join(re.findall(r'class="etq"[^>]*>([^<]*)', open(gh).read()))
    npal = len([w for w in re.split(r"\s+", txt) if re.search(r"\w", w)])
    item("gancho: palavras", npal <= 6, f"{npal} ({txt.strip()})", "até 6 palavras")


def quadro(tq):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{tq:.3f}", "-i", video, "-frames:v", "1", "-vf", "scale=540:960", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(960, 540, 3).astype(int)


def lima(f):
    return (f[..., 0] > 170) & (f[..., 1] > 225) & (f[..., 2] < 120)


f0 = quadro(0.0)
item("gancho no quadro 0", lima(f0).sum() > 500, int(lima(f0).sum()), "texto/caixa da marca visível no quadro 0")

# 7. zona segura: nenhum lima acima de 250 px nem abaixo de 1580 px (amostra a cada 0,5 s)
fora = []
for tq in np.arange(0, dur - 0.05, 0.5):
    m = lima(quadro(float(tq))); linhas = np.where(m.sum(1) > 6)[0]
    if len(linhas):
        topo, base = int(linhas.min() * 2), int(linhas.max() * 2)
        if topo < 250 or base > 1580: fora.append({"tempo": round(float(tq), 1), "topo": topo, "base": base})
item("zona segura", not fora, f"{len(fora)} quadros fora", "texto entre 250 e 1580 px", fora or None)

# 8. legenda do post
if post:
    lg = os.path.join(post, "legenda.txt")
    tam = os.path.getsize(lg) if os.path.exists(lg) else 0
    item("legenda do post", tam > 20, f"{tam} bytes", "legenda.txt existe e não está vazia")

ok = all(i["ok"] for i in itens)
json.dump({"ok": ok, "itens": itens}, open(os.path.join(job, "checagem.json"), "w"), ensure_ascii=False, indent=1)
for i in itens:
    print({"ok": "OK      ", "atencao": "ATENÇÃO ", "reprova": "REPROVA "}[i["nivel"]], i["item"], "→", i["valor"], "|", i["regra"])
    for o in (i.get("onde") or [])[:6]: print("        ", o)
print("\nRESULTADO:", ("tudo verde" if all(i["nivel"] == "ok" for i in itens) else "sem reprovação; itens de atenção vão para o revisor") if ok else "corrigir antes de chamar o revisor")
sys.exit(0 if ok else 1)
