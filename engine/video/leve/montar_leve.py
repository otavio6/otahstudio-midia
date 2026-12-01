"""Monta um Reel de Teste leve: pessoa + gancho na tela (até 2 linhas, etiqueta lima) nos primeiros segundos + legenda.
uso: python3 montar_leve.py JOB 'LINHA 1|LINHA 2' [fim_gancho_s] [topo_px]"""
import json, os, sys, shutil
job, txt = sys.argv[1], sys.argv[2]
fim = float(sys.argv[3]) if len(sys.argv) > 3 else 2.8
topo = int(sys.argv[4]) if len(sys.argv) > 4 else 330
cen = os.path.join(job, "cenas"); os.makedirs(cen, exist_ok=True)
mot = os.path.join(job, "motion")
if not os.path.exists(mot): shutil.copytree("/home/claude/otahstudio-midia/engine/video/motion", mot)
shutil.copy("/home/claude/video/maio/job/cenas/comum.css", os.path.join(cen, "comum.css"))
linhas = txt.split("|")
divs = "".join(f'<div id="t{i}" class="etq" style="left:540px;top:{topo + i * int(os.environ.get("PASSO_GANCHO", 112))}px;background:var(--ink);color:var(--lima);font-size:{int(os.environ.get("FONTE_GANCHO", 76 if len(l) <= 22 else 64))}px">{l}</div>' for i, l in enumerate(linhas))
js = "".join(f'mostra("#t{i}",f,0,1+0.03*p(t,0,{fim:.2f}));' for i in range(len(linhas)))  # gancho inteiro já no quadro 0
open(os.path.join(cen, "gancho.html"), "w").write(f'''<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="../motion/base.css"><link rel="stylesheet" href="comum.css">
<script src="../motion/base.js"></script></head><body><div class="palco">{divs}</div><script>
function cena(t){{ const f=1-p(t,{fim - 0.15:.2f},0.15); {js} }}
</script></body></html>''')
dur = json.load(open(os.path.join(job, "03_cortes.json")))["duracao_final"]
plano = {"base": "base.mp4", "audio": "mix.wav", "escala_salto": 1.04, "zoom": [],
         "cenas": [{"de": 0, "ate": fim, "modo": "pessoa", "html": "cenas/gancho.html", "transparente": True, "disfarca_saltos": False, "legenda": False},
                   {"de": fim, "ate": dur, "modo": "pessoa", "disfarca_saltos": False}],
         "duracao": dur, "legenda_max_chars": 16, "legenda_max_juntos": 16}
if os.environ.get("LEGENDA_Y"): plano["legenda_y"] = int(os.environ["LEGENDA_Y"])
# revisores 30/11 (rodada 7): a 1ª frase não pode ficar sem legenda enquanto o gancho está na tela. A legenda aparece
# junto com o gancho, logo abaixo dele, e fica nessa mesma altura no vídeo inteiro (sem pular quando o gancho sai).
_tam = int(os.environ.get("LEGENDA_TAM", 58)); _fg = int(os.environ.get("FONTE_GANCHO", 76 if max(len(l) for l in linhas) <= 22 else 64))
_fundo_gancho = topo + (len(linhas) - 1) * int(os.environ.get("PASSO_GANCHO", 112)) + int(_fg * 0.8)
_y_min = _fundo_gancho + 30 + int(_tam * 2.0)  # centro da legenda com folga para um bloco de 3 linhas
plano["legenda_y"] = max(plano.get("legenda_y", 0), _y_min)
plano["cenas"][0]["legenda"] = True
print("legenda_y", plano["legenda_y"], "(fundo do gancho", _fundo_gancho, ")")
plano["legenda_tam"] = int(os.environ.get("LEGENDA_TAM", 58)); plano["legenda_altura_fixa"] = True; plano["legenda_interrogacao"] = True
if os.environ.get("CARTAO"):  # cartão de texto em tela cheia (cobre gesto ou destaca a frase): "de,ate,LINHA 1|LINHA 2"
    de_, ate_, tx = os.environ["CARTAO"].split(",", 2); de_, ate_ = float(de_), float(ate_)
    ls = tx.split("|"); dv = "".join(f'<div class="etq" style="left:540px;top:{900 + (i - (len(ls) - 1) / 2) * 120:.0f}px;font-size:{int(os.environ.get("CARTAO_TAM", 74))}px">{l}</div>' for i, l in enumerate(ls))
    open(os.path.join(cen, "cartao.html"), "w").write(f'''<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="../motion/base.css"><link rel="stylesheet" href="comum.css">
<script src="../motion/base.js"></script></head><body><div class="palco" style="background:#0B0B0C">{dv}</div><script>function cena(t){{}}</script></body></html>''')
    novas = []
    for c in plano["cenas"]:
        if c["ate"] <= de_ or c["de"] >= ate_: novas.append(c); continue
        if c["de"] < de_: novas.append({**c, "ate": de_})
        novas.append({"de": de_, "ate": ate_, "modo": "cheia", "html": "cenas/cartao.html", "legenda": False})
        if c["ate"] > ate_: novas.append({**c, "de": ate_, "html": None} if False else {k: v for k, v in {**c, "de": ate_}.items() if k not in ("html", "transparente")})
    plano["cenas"] = novas
if os.environ.get("ROTULO"):  # etiqueta com o nome de quem fala (revisor: convidado não apresentado): "de,ate,NOME;de,ate,NOME"
    for k, item in enumerate(os.environ["ROTULO"].split(";")):
        de_, ate_, tx = item.split(",", 2); de_, ate_ = float(de_), float(ate_)
        open(os.path.join(cen, f"rotulo{k}.html"), "w").write(f'''<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="../motion/base.css"><link rel="stylesheet" href="comum.css">
<script src="../motion/base.js"></script></head><body><div class="palco"><div id="r" class="etq" style="left:540px;top:1470px;background:var(--ink);color:var(--lima);font-size:{int(os.environ.get("ROTULO_TAM", 62))}px">{tx}</div></div><script>
function cena(t){{ mostra("#r",1,0,1); }}
</script></body></html>''')
        novas = []
        for c in plano["cenas"]:
            if c["ate"] <= de_ or c["de"] >= ate_ or c.get("modo") == "cheia": novas.append(c); continue
            if c["de"] < de_: novas.append({**c, "ate": de_})
            novas.append({**{x: v for x, v in c.items() if x not in ("html", "transparente")}, "de": max(c["de"], de_), "ate": min(c["ate"], ate_), "html": f"cenas/rotulo{k}.html", "transparente": True})
            if c["ate"] > ate_: novas.append({x: v for x, v in {**c, "de": ate_}.items() if x not in ("html", "transparente")})
        plano["cenas"] = novas
if os.environ.get("ZOOM"):  # "de,ate,escala;de,ate,escala" (punch-in leve para tirar mancha da borda)
    plano["zoom"] = [{"de": float(a), "ate": float(b), "escala": float(e), "segura": True} for a, b, e in (z.split(",") for z in os.environ["ZOOM"].split(";"))]
plano["legenda_max_chars"] = 40; plano["legenda_max_juntos"] = 40
json.dump(plano, open(os.path.join(job, "montagem.json"), "w"), ensure_ascii=False, indent=1)
print("montagem ok", dur)
