"""Ajusta as palavras do 03_cortes.json para a legenda: troca palavras mal transcritas, divide, tira palavra solta nas
emendas e marca 'quebra' (legenda nova) em fim de frase, na primeira palavra de cada trecho e onde for pedido.
uso: python3 legenda_prep.py JOB 'json de ajustes'  ex.: '{"troca":{"desvou":"diz vou"},"quebra_antes":["tem"],"sem_quebra":["uma"]}'"""
import json, os, sys
job = sys.argv[1]; aj = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
p = os.path.join(job, "03_cortes.json"); c = json.load(open(p)); ws = c["palavras"]
for w in ws: w.pop("quebra", None)
# trocas e divisões ("a b" vira duas palavras com o tempo repartido)
out = []
for w in ws:
    t = w["texto"]; base = t.rstrip(",.?!"); pont = t[len(base):]
    novo = aj.get("troca", {}).get(base.lower())
    if novo:
        partes = novo.split(); d = (w["fim"] - w["inicio"]) / len(partes)
        for k, pa in enumerate(partes):
            out.append({**w, "texto": pa + (pont if k == len(partes) - 1 else ""), "inicio": w["inicio"] + k * d, "fim": w["inicio"] + (k + 1) * d})
    else: out.append(w)
ws = out
acc = 0; bounds = []
for sg in c["segmentos"]: bounds.append(acc); acc += sg["fim"] - sg["ini"]
ends = bounds[1:] + [acc]
ws = [w for w in ws if not (any(0 <= e - w["inicio"] < 0.3 for e in ends) and w["texto"].lower().strip(",.") in ("e", "para", "do", "a", "o"))]
for i, w in enumerate(ws):
    prev = ws[i - 1]["texto"] if i else ""
    if i and prev[-1:] in ".?!": w["quebra"] = True
    if i and prev[-1:] == "," and w["texto"].lower().strip(",.") not in aj.get("sem_quebra", []): w["quebra"] = True
for b in bounds[1:]:
    cand = [i for i in range(len(ws)) if ws[i]["inicio"] >= b - 0.1]
    if cand: ws[cand[0]]["quebra"] = True
for i, w in enumerate(ws):
    if w["texto"].lower().strip(",.?!") in aj.get("quebra_antes", []): w["quebra"] = True
    if w["texto"].lower().strip(",.?!") in aj.get("sem_quebra", []) and not any(abs(w["inicio"] - b) < 0.12 for b in bounds[1:]): w.pop("quebra", None)
c["palavras"] = ws; json.dump(c, open(p, "w"), ensure_ascii=False, indent=1)
print(" | ".join(("/" if w.get("quebra") else "") + w["texto"] for w in ws))
