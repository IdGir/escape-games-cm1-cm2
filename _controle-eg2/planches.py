import subprocess, io, sys, os
from PIL import Image, ImageDraw
L=[l.strip() for l in open('_controle-eg2/liste.txt') if l.strip()]
def frame(p):
    if p.endswith('.mp4'):
        d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]).decode().strip())
        b=subprocess.check_output(['ffmpeg','-v','error','-ss',str(d/2),'-i',p,'-frames:v','1','-f','image2pipe','-vcodec','png','-'])
        return Image.open(io.BytesIO(b)).convert('RGB')
    return Image.open(p).convert('RGB')
groups={}
for p in L:
    jeu=p.split('/')[1]; kind='video' if p.endswith('.mp4') else ('portrait' if 'personnages' in p else 'decor')
    groups.setdefault((jeu,kind),[]).append(p)
W=700
for (jeu,kind),ps in groups.items():
    ims=[]
    for p in ps:
        im=frame(p); h=int(im.height*W/im.width) if kind!='portrait' else None
        if kind=='portrait': im.thumbnail((420,560))
        else: im=im.resize((W,h))
        ImageDraw.Draw(im).rectangle([0,0,260,22],fill='black'); ImageDraw.Draw(im).text((4,4),os.path.basename(p),fill='yellow')
        ims.append(im)
    cols=3 if kind=='portrait' else 2
    cw=max(i.width for i in ims); ch=max(i.height for i in ims); rows=(len(ims)+cols-1)//cols
    sheet=Image.new('RGB',(cw*cols,ch*rows),'gray')
    for k,im in enumerate(ims): sheet.paste(im,((k%cols)*cw,(k//cols)*ch))
    sheet.save(f'_controle-eg2/{jeu}-{kind}.jpg',quality=85); print(jeu,kind,len(ims))
