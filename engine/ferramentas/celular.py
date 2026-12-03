import sys, json
from PIL import Image, ImageDraw
# uso: celular.py origem destino '[[y0,y1],...]' largura
# cada corte pode ser [y0,y1] (largura toda) ou [x0,y0,x1,y1] (zoom: o trecho é ampliado até a largura final)
src,dst,cortes,sw=sys.argv[1],sys.argv[2],json.loads(sys.argv[3]),int(sys.argv[4])
im=Image.open(src).convert('RGB')
partes=[]
for c in cortes:
    x0,y0,x1,y1=(0,c[0],im.width,c[1]) if len(c)==2 else c
    p=im.crop((x0,y0,x1,y1)); partes.append(p.resize((sw,round(p.height*sw/p.width)),Image.LANCZOS))
sh=sum(p.height for p in partes); shot=Image.new('RGB',(sw,sh)); y=0
for p in partes: shot.paste(p,(0,y)); y+=p.height
b=14; fw,fh=sw+2*b, sh+2*b
fr=Image.new('RGBA',(fw,fh),(0,0,0,0)); d=ImageDraw.Draw(fr)
d.rounded_rectangle((0,0,fw-1,fh-1),radius=58,fill=(28,28,30,255),outline=(60,60,64,255),width=2)
m=Image.new('L',(sw,sh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,sw-1,sh-1),radius=46,fill=255)
fr.paste(shot,(b,b),m); fr.save(dst); print(dst,fr.size)
