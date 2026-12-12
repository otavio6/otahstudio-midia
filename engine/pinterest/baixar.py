#!/usr/bin/env python3
"""Baixa imagens do Pinterest no maior tamanho disponível.

Uso:
  python3 engine/pinterest/baixar.py <pasta-destino> <url-ou-caminho> [...]

Aceita URLs de imagem do Pinterest (https://i.pinimg.com/236x/ab/cd/ef/hash.jpg),
só o caminho (/736x/ab/cd/ef/hash.jpg) ou "hash|link-do-pin". Tenta, nessa ordem:
originals .jpg, originals .png, 1200x, 736x. Grava ao lado de cada imagem um .json
com a origem (link do pin quando houver, URL baixada, tamanho, data).

As imagens vão para o repositório privado otahstudio-brutos (imagens/<id-do-post>/),
nunca para o público. Como achar as URLs: busca no Pinterest pelo Chrome e leitura
dos <img> da página (ver docs/SERVIDOR-pinterest.md, "Como usar hoje").
"""
import json, re, subprocess, sys, datetime, pathlib

TAMANHOS = ["originals/{h}.jpg", "originals/{h}.png", "1200x/{h}.jpg", "736x/{h}.jpg"]


def hash_de(entrada):
    m = re.search(r"/([0-9a-f]{2}/[0-9a-f]{2}/[0-9a-f]{2}/[0-9a-f]{32})\.(?:jpg|png|webp|gif)", entrada)
    return m.group(1) if m else None


def baixar(destino, entrada):
    pin = ""
    if "|" in entrada:
        entrada, pin = entrada.split("|", 1)
    h = hash_de(entrada)
    if not h:
        print("ignorado (não é imagem do Pinterest):", entrada)
        return
    nome = h.split("/")[-1]
    for t in TAMANHOS:
        url = "https://i.pinimg.com/" + t.format(h=h)
        arq = destino / (nome + "." + url.rsplit(".", 1)[1])
        r = subprocess.run(["curl", "-sSf", "--max-time", "60", "-o", str(arq), url], capture_output=True)
        if r.returncode == 0:
            try:
                from PIL import Image
                tam = list(Image.open(arq).size)
            except Exception:
                tam = None
            meta = {"fonte": "pinterest", "pin": pin, "url": url, "tamanho": tam,
                    "baixado_em": datetime.datetime.now().isoformat(timespec="seconds")}
            arq.with_suffix(".json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
            print("ok", arq.name, tam)
            return
        arq.unlink(missing_ok=True)
    print("falhou:", h)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    d = pathlib.Path(sys.argv[1]); d.mkdir(parents=True, exist_ok=True)
    for e in sys.argv[2:]:
        baixar(d, e)
