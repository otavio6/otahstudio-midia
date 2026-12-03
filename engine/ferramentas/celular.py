import sys, json
from PIL import Image, ImageDraw
# uso: celular.py origem destino '[[y0,y1],...]' largura
src,dst,cortes,sw=sys.argv[1],sys.argv[2],json.loads(sys.argv[3]),int(sys.argv[4])
im=Image.open(src).convert('RGB')
partes=[im.crop((0,a,im.width,b)) for a,b in cortes]
h=sum(p.height for p in partes); shot=Image.new('RGB',(im.width,h)); y=0
for p in partes: shot.paste(p,(0,y)); y+=p.height
sh=int(shot.height*sw/shot.width); shot=shot.resize((sw,sh),Image.LANCZOS)
b=14; fw,fh=sw+2*b, sh+2*b
fr=Image.new('RGBA',(fw,fh),(0,0,0,0)); d=ImageDraw.Draw(fr)
d.rounded_rectangle((0,0,fw-1,fh-1),radius=58,fill=(28,28,30,255),outline=(60,60,64,255),width=2)
m=Image.new('L',(sw,sh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,sw-1,sh-1),radius=46,fill=255)
fr.paste(shot,(b,b),m); fr.save(dst); print(dst,fr.size)
