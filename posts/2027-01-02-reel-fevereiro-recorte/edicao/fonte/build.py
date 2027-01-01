#!/usr/bin/env python3
"""Recorte do 'fevereiro' (2027-01-02-reel-fevereiro-recorte).
Trechos do reel publicado em 28/11 (posts/2026-11-27-reel-fevereiro/reel.mp4), 24 fps:
  S1 [207,426)  'O desconto, muitas vezes, adianta...' ate 'e uma oportunidade'
  S2 [667,910)  'Ai chega, muitas vezes, fevereiro...' ate 'o movimento fica fraco'
  S3 [921,1572) 'E ai as pessoas ficam esperando...' ate 'percepcao de valor'
  + cartela nova (84 quadros) com a frase unica do seguir.
Camadas novas: titulo no quadro 0 (S1), etiqueta BLACK trocada por DESCONTO (S1 e S2), cartela.
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

V = "/home/claude/otahstudio-midia/posts/2026-11-27-reel-fevereiro/reel.mp4"
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
FPS, SR = 24, 48000
SEG = [(207, 426), (667, 910), (919, 1572)]
# r2 (diagnóstico r1, D4): áudio do trecho 1 adiantado 40 ms, mesma duração (o 'O' começa em 8,62 s)
AUD_OFF = [-0.040, 0.0, 0.0]
CART = 84
LIME = (212, 255, 58)
INK = (11, 11, 11)
FD = "/usr/share/fonts/opentype/inter/"
f = lambda n, s: ImageFont.truetype(FD + n, s)

TITULO = ["SEU DESCONTO COBRA", "EM FEVEREIRO."]  # r2: troca 1 do revisor de copy
CARTELA = ["Me segue que eu mostro", "como cobrar mais sem", "brigar por preço."]
os.makedirs(f"{OUT}/ov", exist_ok=True)


def sh(*a):
    subprocess.check_call(a)


def raw(a, b, box):
    y0, y1, x0, x1 = box
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', V, '-vf', f'select=between(n\\,{a}\\,{b-1}),crop={x1-x0}:{y1-y0}:{x0}:{y0}',
                        '-vsync', '0', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(p, np.uint8).reshape(-1, y1 - y0, x1 - x0, 3).astype(int)


# quando a etiqueta BLACK está na tela (ela entra de uma vez, sem animação)
r = raw(*SEG[0], (975, 1045, 95, 265)); tag1 = ((r[..., 1] > 180) & (r[..., 2] < 140)).mean((1, 2)) > 0.3
r = raw(*SEG[1], (330, 358, 154, 262)); tag2 = (r.sum(-1) < 300).mean((1, 2)) > 0.09


def centro(d, txt, fonte, cx, y, cor):
    w = d.textlength(txt, font=fonte); d.text((cx - w / 2, y), txt, font=fonte, fill=cor)


# r3 (diagnóstico r2, D1): o bloco 'ELE ADIANTA UMA PESSOA' entrava 0,26 a 0,35 s depois do 'ele' (atraso herdado do original).
# Nos quadros 34 a 38 do recorte, a faixa da legenda (y 1440 a 1590) vem dos quadros 39 a 43 do trecho.
# r4 (diagnóstico r3, D1): nos quadros 39 e 40 a animação de entrada rodava de novo; a faixa deles vem do quadro 41.
FAIXA = raw(SEG[0][0] + 39, SEG[0][0] + 44, (1440, 1590, 0, 1080)).astype(np.uint8)
# r4 (diagnóstico r3, D2): a etiqueta BLACK do original entra em fade de 6 quadros (trecho 1) e 5 (trecho 2), e o 'BLACK'
# aparecia nesses quadros. Neles o fundo limpo do quadro anterior à etiqueta cobre a antiga e a DESCONTO segue o fade medido.
FADE1 = {60: .24, 61: .54, 62: .74, 63: .88, 64: .95, 65: .99}
FADE2 = {18: .31, 19: .58, 20: .78, 21: .89, 22: .97}
LIMPO1 = raw(SEG[0][0] + 59, SEG[0][0] + 60, (970, 1050, 60, 300))[0].astype(np.uint8)
LIMPO2 = raw(SEG[1][0] + 17, SEG[1][0] + 18, (324, 364, 148, 268))[0].astype(np.uint8)


def etiqueta1(a):
    t = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    fe = f("Inter-Bold.otf", 34); txt = "DESCONTO"; w = d.textlength(txt, font=fe)
    x0, x1 = 180 - w / 2 - 22, 180 + w / 2 + 22; al = int(round(255 * a))
    d.rounded_rectangle((x0, 978, x1, 1041), 9, fill=LIME + (al,))
    bb = d.textbbox((0, 0), txt, font=fe); d.text((180 - w / 2, 1009.5 - (bb[1] + bb[3]) / 2), txt, font=fe, fill=INK + (al,))
    return t


def etiqueta2(a):
    t = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    fe = f("Inter-SemiBold.otf", 24); txt = "DESCONTO"; w = d.textlength(txt, font=fe); al = int(round(255 * a))
    bb = d.textbbox((0, 0), txt, font=fe); d.text((209 - w / 2, 344 - (bb[1] + bb[3]) / 2), txt, font=fe, fill=INK + (al,))
    return t


def quadro_s1(i):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if 34 <= i <= 38:
        im.paste(Image.fromarray(FAIXA[i - 34]).convert('RGBA'), (0, 1440))
    if i in (39, 40):
        im.paste(Image.fromarray(FAIXA[2]).convert('RGBA'), (0, 1440))
    ft = f("Inter-ExtraBold.otf", 80)
    # r2 (D1): título só de 0 a 1,50 s, some em fade até 1,75 s, quando entra o título do original
    t = i / FPS; at = 1.0 if t < 1.5 else max(0.0, 1 - (t - 1.5) / 0.25)
    if at > 0:
        for k, l in enumerate(TITULO):
            centro(d, l, ft, 540, 1190 + k * 96, LIME + (int(255 * at),))
    if i in FADE1:
        im.paste(Image.fromarray(LIMPO1).convert('RGBA'), (60, 970))
        im = Image.alpha_composite(im, etiqueta1(FADE1[i]))
    elif tag1[i]:
        # etiqueta nova no lugar da BLACK (caixa lima, texto preto, cantos de 9 px), centrada em x=180; cobre a antiga inteira
        im = Image.alpha_composite(im, etiqueta1(1.0))
    return im


def quadro_s2(i):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    if i in FADE2:
        im.paste(Image.fromarray(LIMPO2).convert('RGBA'), (148, 324))
        im = Image.alpha_composite(im, etiqueta2(FADE2[i]))
    elif tag2[i]:
        ImageDraw.Draw(im).rectangle((150, 326, 266, 362), fill=(242, 242, 237))
        im = Image.alpha_composite(im, etiqueta2(1.0))
    return im


def quadro_cart(i):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    t = i / FPS
    a = min(1, max(0, t / 0.25)); al = int(255 * a)
    fl = f("Inter-SemiBold.otf", 26); fb = f("Inter-Bold.otf", 64); fp = f("Inter-Bold.otf", 40)
    centro(d, "PERCEPÇÃO DE VALOR", fl, 540, 745, LIME + (al,))
    for k, l in enumerate(CARTELA):
        centro(d, l, fb, 540, 850 + k * 80 + (1 - a) * 18, LIME + (al,))
    # botão Seguir entra 0,45 s depois
    b = min(1, max(0, (t - 0.45) / 0.2)); s = 0.85 + 0.15 * b
    if b > 0:
        w, h = 250 * s, 96 * s; cy = 1165
        d.rounded_rectangle((540 - w / 2, cy - h / 2, 540 + w / 2, cy + h / 2), h / 2, fill=LIME + (int(255 * b),))
        txt = "Seguir"; tw = d.textlength(txt, font=fp); bb = d.textbbox((0, 0), txt, font=fp)
        d.text((540 - tw / 2, cy - (bb[1] + bb[3]) / 2), txt, font=fp, fill=INK + (int(255 * b),))
    return im


n = 0
for i in range(SEG[0][1] - SEG[0][0]): quadro_s1(i).save(f"{OUT}/ov/{n:04d}.png"); n += 1
for i in range(SEG[1][1] - SEG[1][0]): quadro_s2(i).save(f"{OUT}/ov/{n:04d}.png"); n += 1
vazio = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
# r2 (D5): trecho 3 começa 2 quadros antes; nesses 2 a legenda antiga 'O MOVIMENTO FICA FRACO' é coberta pelo fundo claro
# r3: sem tampa (revisor r2: nos quadros 919 e 920 a legenda já é 'E AÍ AS PESSOAS', 2 quadros antes do 'E', dentro dos 0,2 s)
for i in range(SEG[2][1] - SEG[2][0]): vazio.save(f"{OUT}/ov/{n:04d}.png"); n += 1
for i in range(CART): quadro_cart(i).save(f"{OUT}/ov/{n:04d}.png"); n += 1
total = n

# fundo da cartela: a grade do próprio vídeo (período de 108 px), tirada de uma faixa sem texto da cartela original
sh('ffmpeg', '-v', 'error', '-y', '-ss', '69.5', '-i', V, '-frames:v', '1', f'{OUT}/cart_src.png')
g = np.array(Image.open(f'{OUT}/cart_src.png').convert('RGB'))
fundo = np.concatenate([g[216:324]] * 18)[:1920]
Image.fromarray(fundo).save(f'{OUT}/cart_bg.png')

# vídeo base (sem perda) na ordem dos trechos + cartela
parts = []
for k, (a, b) in enumerate(SEG):
    sh('ffmpeg', '-v', 'error', '-y', '-i', V, '-vf', f'trim=start_frame={a}:end_frame={b},setpts=N/{FPS}/TB', '-r', str(FPS), '-an',
       '-c:v', 'libx264', '-qp', '0', '-preset', 'ultrafast', '-video_track_timescale', '24000', f'{OUT}/b{k}.mp4'); parts.append(f'b{k}.mp4')
sh('ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', str(FPS), '-i', f'{OUT}/cart_bg.png', '-frames:v', str(CART),
   '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-qp', '0', '-preset', 'ultrafast',
   '-video_track_timescale', '24000', f'{OUT}/b3.mp4'); parts.append('b3.mp4')
open(f'{OUT}/l.txt', 'w').write(''.join(f"file {p}\n" for p in parts))
sh('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/l.txt', '-vf', f'setpts=N/{FPS}/TB', '-r', str(FPS),
   '-c:v', 'libx264', '-qp', '0', '-preset', 'ultrafast', '-video_track_timescale', '24000', f'{OUT}/base.mp4')

# áudio: cada trecho com fade curto para o ruído de sala do próprio vídeo; cartela em ruído de sala
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', V, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'],
                                 capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
room = x[int(27.50 * SR):int(27.92 * SR)]
def sala(m):
    fr = int(.08 * SR); w = np.linspace(0, 1, fr)[:, None]; y = room.copy()
    while len(y) < m + fr:
        y = np.concatenate([y[:-fr], y[-fr:] * np.sqrt(1 - w) + room[:fr] * np.sqrt(w), room[fr:]])
    return y[:m].copy()
# r3 (diagnóstico r2, D2): emendas com cruzamento de 10 ms (cada trecho leva 5 ms a mais de cada lado e os dois se sobrepõem),
# sem mudar a duração nem a sincronia (desvio de no máximo 5 ms)
sp = SR // FPS; H = int(.005 * SR); X = 2 * H; au = []
for (a, b), off in zip(SEG, AUD_OFF):
    d0 = int(round(off * SR)); au.append(x[a * sp + d0 - H:b * sp + d0 + H].copy())
c = sala(CART * sp + 2 * H); fo = int(.4 * SR); c[-fo:] *= np.linspace(1, .02, fo)[:, None]; au.append(c)
w = np.linspace(0, 1, X)[:, None]; out = au[0]
for y in au[1:]:
    out = np.concatenate([out[:-X], out[-X:] * np.cos(w * np.pi / 2) + y[:X] * np.sin(w * np.pi / 2), y[X:]])
out = out[H:len(out) - H]; assert len(out) == (sum(b - a for a, b in SEG) + CART) * sp, len(out)
out.astype(np.float32).tofile(f'{OUT}/mix.f32')

sh('bash', '-c', f"""cd {OUT} && ffmpeg -v error -y -i base.mp4 -framerate {FPS} -i ov/%04d.png -f f32le -ar {SR} -ac 2 -i mix.f32 -filter_complex "[1:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva444p[ov];[0:v][ov]overlay=format=yuv420:shortest=1,format=yuv420p[v]" -map "[v]" -map 2:a -af alimiter=limit=0.708:attack=2:release=40:level=false -r {FPS} -c:v libx264 -preset slow -tune film -crf 8 -maxrate 24M -bufsize 36M -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart -shortest final.mp4""")

# 03_cortes.json no formato do checar.py (segmentos em segundos da origem; a cartela como último)
json.dump({"origem": "posts/2026-11-27-reel-fevereiro/reel.mp4",
           "segmentos": [{"ini": a / FPS, "fim": b / FPS} for a, b in SEG] + [{"ini": 0, "fim": CART / FPS, "obs": "cartela nova"}],
           "quadros": SEG, "cartela_quadros": CART, "total_quadros": total},
          open(f'{OUT}/03_cortes.json', 'w'), ensure_ascii=False, indent=1)
print("ok", total, total / FPS)
