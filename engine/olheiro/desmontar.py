"""Olheiro · assistir e desmontar um reel que performou (nosso ou de fora).
Uso: python desmontar.py VIDEO PASTA [--transcricao palavras.json] [--rotulo "@conta · 2,1M views"]

Gera na PASTA:
- medidas.json: duração, mudanças na tela (corte forte ou outra) com o tempo, de quanto em quanto tempo há novidade, 1ª mudança, 1ª palavra, palavras por segundo,
  pausas, picos graves (batida, impacto, entrada de trilha), se há música por baixo da fala, onde a fala acaba.
- linha_do_tempo.md: segundo a segundo, o que é falado, quantos cortes, volume e picos. É o que o agente lê junto com as folhas.
- folha_gancho.jpg: 0 / 0,5 / 1 / 1,5 / 2 / 3 s (o gancho em detalhe).
- folha_cortes.jpg: um quadro logo depois de cada corte (a montagem inteira numa imagem).
A interpretação (batidas, mecanismo do hype, molde) é do agente, olhando as folhas: veja docs/OLHEIRO.md.
Vídeo de terceiro só para análise, guardado no repositório privado otahstudio-brutos. Nunca no público."""
import argparse, json, os, re, subprocess
import numpy as np
import cv2


def probe(v):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", v],
                                  capture_output=True, text=True).stdout)
    vs = next(s for s in j["streams"] if s["codec_type"] == "video")
    n, d = vs.get("avg_frame_rate", "30/1").split("/")
    return float(j["format"]["duration"]), float(n) / max(1.0, float(d)), int(vs["width"]), int(vs["height"]), any(s["codec_type"] == "audio" for s in j["streams"])


def cortes(v, fps):
    """Mudanças na tela pela diferença entre quadros seguidos (90x160, cinza), comparada com a mediana local.
    forte = troca de plano ou de cena (diferença >= 30); mudança = corte seco com zoom, elemento que entra, troca de motion.
    Testado no nosso reel do WhatsApp (28/11): achou todos os cortes visíveis da montagem."""
    from scipy.ndimage import median_filter
    cap, prev, d = cv2.VideoCapture(v), None, []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        g = cv2.cvtColor(cv2.resize(f, (90, 160)), cv2.COLOR_BGR2GRAY).astype(np.float32)
        if prev is not None:
            d.append(float(np.abs(g - prev).mean()))
        prev = g
    d = np.array(d) if d else np.zeros(1)
    m = median_filter(d, 25)
    ev = []
    for k in np.where((d > 3 * m) & (d > 4))[0]:
        t = round((k + 1) / fps, 3)
        if ev and t - ev[-1]["t"] < 0.3:
            if d[k] > ev[-1]["forca"]:
                ev[-1] = {"t": ev[-1]["t"], "forca": round(float(d[k]), 1)}
            continue
        ev.append({"t": t, "forca": round(float(d[k]), 1)})
    for e in ev:
        e["tipo"] = "forte" if e["forca"] >= 30 else "mudanca"
    return ev


def picos_graves(v, passo=0.05, sr=16000):
    """Batidas, impactos e entrada de trilha: subida de energia abaixo de 150 Hz (a voz quase não tem energia ali)."""
    from scipy.signal import butter, sosfilt
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-vn", "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    if len(x) < sr:
        return []
    lo = sosfilt(butter(4, 150, "lp", fs=sr, output="sos"), x)
    n = int(sr * passo)
    e = 20 * np.log10(np.sqrt((lo[: len(lo) // n * n].reshape(-1, n) ** 2).mean(1)) + 1e-6)
    base = np.median(e)
    out, ult = [], -9
    for i in range(2, len(e)):
        if e[i] - e[i - 2] >= 10 and e[i] > base + 12 and i * passo - ult > 0.4:
            out.append(round(i * passo, 2)); ult = i * passo
    return out


def envelope(v, passo=0.05, sr=16000):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-vn", "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    n = int(sr * passo)
    x = x[: len(x) // n * n].reshape(-1, n)
    return 20 * np.log10(np.sqrt((x ** 2).mean(1)) + 1e-6)


def medir_voz(v, pal, sr=16000, passo=0.02):
    """Jeito de falar: tom (F0 por autocorrelação nos trechos de fala), variação de tom em semitons,
    ritmo por janela de 3 s (onde acelera e desacelera), ênfase (palavras 4 dB acima da mediana)
    e efeitos sonoros (transientes fora da fala)."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-vn", "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    if len(x) < sr or not pal:
        return {}
    n = int(sr * passo); w = 2 * n
    f0 = []
    for p in pal:
        a, b = int(p["inicio"] * sr), int(p["fim"] * sr)
        for i in range(a, max(a + 1, b - w), n):
            seg = x[i:i + w]
            if len(seg) < w or np.sqrt((seg ** 2).mean()) < 0.01:
                continue
            seg = seg - seg.mean(); ac = np.correlate(seg, seg, "full")[w - 1:]
            lo, hi = int(sr / 400), int(sr / 70)  # 70 a 400 Hz
            k = lo + int(np.argmax(ac[lo:hi]))
            if ac[k] > 0.35 * ac[0]:
                f0.append(sr / k)
    tom = {}
    if len(f0) > 20:
        f = np.array(f0); st = 12 * np.log2(f / np.median(f))
        tom = {"f0_mediana_hz": round(float(np.median(f)), 1),
               "variacao_semitons_p10_p90": round(float(np.percentile(st, 90) - np.percentile(st, 10)), 1),
               "leitura": "entonação viva" if np.percentile(st, 90) - np.percentile(st, 10) >= 6 else ("média" if np.percentile(st, 90) - np.percentile(st, 10) >= 4 else "monótona")}
    # ritmo por janela de 3 s
    fim = pal[-1]["fim"]; ritmo = []
    for t in np.arange(0, fim, 3.0):
        k = sum(1 for p in pal if t <= p["inicio"] < t + 3)
        ritmo.append({"de": round(float(t), 1), "palavras_s": round(k / 3, 2)})
    pps = [r["palavras_s"] for r in ritmo if r["palavras_s"] > 0]
    # ênfase: palavra 6 dB acima da mediana das palavras
    def db(a, b):
        s = x[int(a * sr):max(int(a * sr) + 1, int(b * sr))]
        return 20 * np.log10(np.sqrt((s ** 2).mean()) + 1e-6)
    niveis = [db(p["inicio"], p["fim"]) for p in pal]
    m = float(np.median(niveis))
    enfase = [{"t": round(p["inicio"], 2), "palavra": p["texto"]} for p, l in zip(pal, niveis) if l > m + 4][:20]
    # efeitos: transiente forte (sobe 12 dB em 40 ms) fora das palavras
    e = 20 * np.log10(np.sqrt((x[: len(x) // n * n].reshape(-1, n) ** 2).mean(1)) + 1e-6)
    em_fala = np.zeros(len(e), bool)
    for p in pal:
        em_fala[int(p["inicio"] / passo):int(p["fim"] / passo) + 1] = True
    sfx = [round(i * passo, 2) for i in range(2, len(e)) if not em_fala[i] and e[i] - e[i - 2] >= 12 and e[i] > np.median(e) + 6]
    sfx = [t for j, t in enumerate(sfx) if j == 0 or t - sfx[j - 1] > 0.3]
    return {"tom": tom, "ritmo_por_3s": ritmo,
            "acelera_em_s": [r["de"] for r in ritmo if pps and r["palavras_s"] >= np.percentile(pps, 85)],
            "desacelera_em_s": [r["de"] for r in ritmo if pps and 0 < r["palavras_s"] <= np.percentile(pps, 15)],
            "enfase": enfase, "efeitos_fora_da_fala_s": sfx[:30]}


def ler_transcricao(p):
    j = json.load(open(p))
    ws = j.get("palavras") or j.get("words") or j if isinstance(j, dict) else j
    out = []
    for w in ws:
        if isinstance(w, dict) and w.get("type", "word") != "word":
            continue
        t = str(w.get("texto", w.get("text", w.get("word", "")))).strip()
        a, b = w.get("inicio", w.get("start")), w.get("fim", w.get("end"))
        if t and a is not None:
            out.append({"texto": t, "inicio": float(a), "fim": float(b if b is not None else a)})
    return out


def quadro(cap, fps, t, w=270, h=480, rotulo=""):
    cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, int(round(t * fps))))
    ok, f = cap.read()
    f = cv2.resize(f, (w, h)) if ok else np.zeros((h, w, 3), np.uint8)
    cv2.rectangle(f, (0, 0), (w, 30), (12, 11, 11), -1)
    cv2.putText(f, rotulo or f"{t:.2f}s", (8, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (58, 255, 212), 1, cv2.LINE_AA)
    return f


def folha(quadros, colunas=6):
    h, w = quadros[0].shape[:2]
    linhas = (len(quadros) + colunas - 1) // colunas
    img = np.full((linhas * h, colunas * w, 3), 20, np.uint8)
    for i, q in enumerate(quadros):
        img[(i // colunas) * h:(i // colunas + 1) * h, (i % colunas) * w:(i % colunas + 1) * w] = q
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("pasta"); ap.add_argument("--transcricao"); ap.add_argument("--rotulo", default="")
    a = ap.parse_args()
    os.makedirs(a.pasta, exist_ok=True)
    dur, fps, W, H, tem_audio = probe(a.video)
    ev = cortes(a.video, fps)
    cs = [e["t"] for e in ev]
    fortes = [e["t"] for e in ev if e["tipo"] == "forte"]
    passo = 0.05
    db = envelope(a.video, passo) if tem_audio else np.full(int(dur / passo), -90.0)
    pal = ler_transcricao(a.transcricao) if a.transcricao else []

    picos = picos_graves(a.video) if tem_audio else []
    ref = float(np.median(db[db > -70])) if (db > -70).any() else -40.0

    fala = {}
    if pal:
        ini, fim = pal[0]["inicio"], pal[-1]["fim"]
        pausas = [{"t": round(p["fim"], 2), "dur": round(q["inicio"] - p["fim"], 2), "antes_de": q["texto"]}
                  for p, q in zip(pal, pal[1:]) if q["inicio"] - p["fim"] >= 0.35]
        # música por baixo: o volume nos buracos entre palavras continua alto (mais de -12 dB abaixo da fala não cai)
        em_fala = np.zeros(len(db), bool)
        for p in pal:
            em_fala[int(p["inicio"] / passo):int(p["fim"] / passo) + 1] = True
        jan = (np.arange(len(db)) * passo >= ini) & (np.arange(len(db)) * passo <= fim)
        buraco, voz = db[jan & ~em_fala], db[jan & em_fala]
        queda = float(np.median(voz) - np.median(buraco)) if len(buraco) > 5 and len(voz) else None
        fala = {"primeira_palavra": round(ini, 2), "fim_da_fala": round(fim, 2), "palavras": len(pal),
                "palavras_por_segundo": round(len(pal) / max(0.1, fim - ini), 2), "pausas": pausas,
                "queda_voz_para_buraco_db": round(queda, 1) if queda is not None else None,
                "musica_por_baixo_provavel": bool(queda is not None and queda < 12),
                "gancho_falado_0_3s": " ".join(p["texto"] for p in pal if p["inicio"] < 3.0)}

    planos = np.diff([0.0] + cs + [dur])
    med = {"rotulo": a.rotulo, "arquivo": os.path.basename(a.video), "duracao": round(dur, 2), "fps": round(fps, 2), "resolucao": f"{W}x{H}",
           "mudancas_na_tela": ev, "n_mudancas": len(cs), "novidade_a_cada_s": round(dur / max(1, len(cs)), 2), "cortes_fortes": fortes,
           "n_cortes_fortes": len(fortes), "primeira_mudanca": cs[0] if cs else None,
           "plano_medio_s": round(float(np.mean(planos)), 2), "plano_mais_longo_s": round(float(planos.max()), 2),
           "trecho_mais_parado": round(float(([0.0] + cs)[int(np.argmax(planos))]), 2),
           "picos_de_som": picos, "loudness_mediana_db": round(float(ref), 1), "fala": fala,
           "voz": medir_voz(a.video, pal) if (tem_audio and pal) else {}}
    json.dump(med, open(os.path.join(a.pasta, "medidas.json"), "w"), indent=1, ensure_ascii=False)

    # linha do tempo segundo a segundo
    L = [f"# Linha do tempo · {a.rotulo or os.path.basename(a.video)}", "",
         f"{dur:.1f} s · {len(cs)} mudanças na tela (uma a cada {med['novidade_a_cada_s']} s), {len(fortes)} cortes fortes · 1ª mudança {med['primeira_mudanca']} s · trecho parado mais longo {med['plano_mais_longo_s']} s a partir de {med['trecho_mais_parado']} s", "",
         "| s | fala | mudanças (■ forte, ● outra) | volume dB | picos graves |", "|---|---|---|---|---|"]
    for s in range(int(np.ceil(dur))):
        txt = " ".join(p["texto"] for p in pal if s <= p["inicio"] < s + 1)
        nc = "".join("■" if e["tipo"] == "forte" else "●" for e in ev if s <= e["t"] < s + 1)
        v = db[int(s / passo):int((s + 1) / passo)]
        pk = ", ".join(f"{p:.2f}" for p in picos if s <= p < s + 1)
        L.append(f"| {s} | {txt} | {nc} | {np.mean(v):.0f} | {pk} |" if len(v) else f"| {s} | {txt} | {nc} | | {pk} |")
    if fala.get("pausas"):
        L += ["", "Pausas na fala (≥ 0,35 s): " + "; ".join(f"{p['t']} s ({p['dur']} s) antes de \"{p['antes_de']}\"" for p in fala["pausas"])]
    vz = med["voz"]
    if vz:
        L += ["", f"Voz: tom {vz.get('tom', {}).get('leitura', '?')} (variação {vz.get('tom', {}).get('variacao_semitons_p10_p90', '?')} semitons) · acelera em {vz['acelera_em_s']} s · desacelera em {vz['desacelera_em_s']} s",
              "Ênfase: " + ", ".join(f"{e['t']} s \"{e['palavra']}\"" for e in vz["enfase"]),
              f"Efeitos fora da fala: {vz['efeitos_fora_da_fala_s']}"]
    open(os.path.join(a.pasta, "linha_do_tempo.md"), "w").write("\n".join(L) + "\n")

    cap = cv2.VideoCapture(a.video)
    cv2.imwrite(os.path.join(a.pasta, "folha_gancho.jpg"), folha([quadro(cap, fps, t) for t in (0, 0.5, 1, 1.5, 2, 3) if t < dur]), [cv2.IMWRITE_JPEG_QUALITY, 85])
    ts = [0.0] + [c for c in cs]
    qs = [quadro(cap, fps, min(dur - 0.05, t + 0.3), rotulo=f"{t:.2f}s") for t in ts[:60]]
    cv2.imwrite(os.path.join(a.pasta, "folha_cortes.jpg"), folha(qs, 8), [cv2.IMWRITE_JPEG_QUALITY, 82])
    print(json.dumps({k: med[k] for k in ("duracao", "n_mudancas", "novidade_a_cada_s", "n_cortes_fortes", "primeira_mudanca", "plano_mais_longo_s")} |
                     {"picos": len(picos), "musica": fala.get("musica_por_baixo_provavel"), "pps": fala.get("palavras_por_segundo")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
