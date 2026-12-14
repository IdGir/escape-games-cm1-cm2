import sys
from PIL import Image, ImageDraw
jeu=sys.argv[1]; ds=sys.argv[2:]; suf=ds[0]
W=800; ims=[]
for d in ds:
    im=Image.open(f'immersifs/{jeu}/assets/images/decors/{d}.webp').convert('RGB')
    im=im.resize((W,int(im.height*W/im.width))); dr=ImageDraw.Draw(im)
    for k in range(1,10):
        x=W*k//10; y=im.height*k//10
        dr.line([(x,0),(x,im.height)],fill=(255,255,0),width=1); dr.line([(0,y),(W,y)],fill=(255,255,0),width=1)
        dr.text((x+2,2),str(k*10),fill='yellow'); dr.text((2,y+2),str(k*10),fill='yellow')
    dr.rectangle([0,im.height-16,120,im.height],fill='black'); dr.text((3,im.height-14),d,fill='white')
    ims.append(im)
h=sum(i.height for i in ims); s=Image.new('RGB',(W,h)); y=0
for i in ims: s.paste(i,(0,y)); y+=i.height
s.save(f'_controle-eg2/grille-{jeu}-{suf}.jpg',quality=82); print(s.size)
