"""Legenda em blocos escritos à mão: cada bloco vira uma 'palavra' só (com o tempo do bloco) e abre legenda nova.
uso: python3 grupos.py JOB 'BLOCO 1|BLOCO 2|...'  (os blocos, juntos, têm de cobrir as palavras do 03_cortes.json na ordem)"""
import json, os, re, sys
job, spec = sys.argv[1], sys.argv[2]
p = os.path.join(job, "03_cortes.json"); c = json.load(open(p))
ws = c.get("palavras_originais") or c["palavras"]; c["palavras_originais"] = ws
norm = lambda s: re.sub(r"[^\wà-ú]", "", s.lower())
blocos = [b.strip() for b in spec.split("|") if b.strip()]
out, i = [], 0
for b in blocos:
    pal_b = b.replace(" / ", " ").split(); n = len(pal_b); grupo = ws[i:i + n]
    if [norm(w["texto"]) for w in grupo] != [norm(x) for x in pal_b]:
        sys.exit(f"bloco '{b}' não bate com: {' '.join(w['texto'] for w in grupo)}")
    ini = grupo[0]["inicio"] - float(os.environ.get("ADIANTA", 0.1))  # a legenda entra um pouco antes da fala (a transcrição marca a palavra tarde)
    if out: ini = max(ini, out[-1]["inicio"] + 0.2)
    out.append({"texto": b.replace(" / ", "\n"), "inicio": round(max(0, ini), 3), "fim": grupo[-1]["fim"], "quebra": True}); i += n
if i != len(ws): sys.exit(f"sobraram palavras: {' '.join(w['texto'] for w in ws[i:])}")
c["palavras"] = out; json.dump(c, open(p, "w"), ensure_ascii=False, indent=1); print(len(out), "blocos")
