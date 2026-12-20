import sys,glob
from PIL import Image
for f in glob.glob(sys.argv[1]+'/*.png'):
    m=Image.open(f)
    if m.mode!='RGBA': m.convert('RGBA').save(f,compress_level=1)
