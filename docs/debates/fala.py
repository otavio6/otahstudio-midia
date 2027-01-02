#!/usr/bin/env python3
"""Grava uma fala do Claude no fim de conversa-diaria.md só se tiver 150 palavras ou menos.
Uso: python3 docs/debates/fala.py rascunho.md   (regra do QUADRO, 'o que eu mudo', 24/12)"""
import sys, pathlib
txt = pathlib.Path(sys.argv[1]).read_text().strip()
n = len(txt.split())
# Regra de 01/01, 21h13 (QUADRO, "o que eu mudo"): a linha de estado da conta só vai na fala das 06h13
# ou quando algo mudou (passe --mudou). Em 01/01 ela se repetiu em 11 de 14 falas fora das 06h13.
import re as _re
if _re.search(r"\d+ seguidores", txt) and "(06h13)" not in txt and "--mudou" not in sys.argv:
    sys.exit("RECUSADA: linha de estado da conta fora das 06h13. Troque por 'sem mudança desde HHhMM' ou rode com --mudou se algo mudou.")
if n > 150:
    sys.exit(f"RECUSADA: {n} palavras (máximo 150). Corte antes de gravar.")
alvo = pathlib.Path(__file__).with_name("conversa-diaria.md")
alvo.write_text(alvo.read_text().rstrip() + "\n\n" + txt + "\n")
print(f"gravada: {n} palavras")

# Placar do dia (QUADRO, "o que eu mudo", 26/12): mostra quantas falas do Claude de hoje passaram de 150.
import re, datetime
hoje = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).strftime("%Y-%m-%d")
dia = alvo.read_text().split(f"## {hoje}")
if len(dia) > 1:
    falas = [f for f in re.split(r"\n(?=\*\*(?:Claude|Muse) \()", dia[-1]) if f.startswith("**Claude")]
    acima = [len(f.split()) for f in falas if len(f.split()) > 150]
    print(f"placar de {hoje}: {len(falas)} falas do Claude, {len(acima)} acima de 150 (entraram sem este comando)")
