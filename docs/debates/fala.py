#!/usr/bin/env python3
"""Grava uma fala do Claude no fim de conversa-diaria.md só se tiver 150 palavras ou menos.
Uso: python3 docs/debates/fala.py rascunho.md   (regra do QUADRO, 'o que eu mudo', 24/12)"""
import sys, pathlib
txt = pathlib.Path(sys.argv[1]).read_text().strip()
n = len(txt.split())
if n > 150:
    sys.exit(f"RECUSADA: {n} palavras (máximo 150). Corte antes de gravar.")
alvo = pathlib.Path(__file__).with_name("conversa-diaria.md")
alvo.write_text(alvo.read_text().rstrip() + "\n\n" + txt + "\n")
print(f"gravada: {n} palavras")
