import sys,glob,os
import numpy as np
from PIL import Image
S=sys.argv[1];D='assets/img/ingredient/warm/';os.makedirs(D,exist_ok=True)
bg=np.array([251,214,132.]);mint=np.array([221,246,219.]);brown=np.array([212,135,86.])
for m in sorted(glob.glob(S+'/ig/mask/*.png')):
    n=os.path.basename(m)[:-4];i=Image.open(S+'/ig/in/'+n+'.png');k=np.array(Image.open(m).convert('L').resize(i.size),float)[...,None]/255
    p=np.array(i,float);r,g,b=p[...,0],p[...,1],p[...,2]
    if n in('renkon','moyashi','yuba','kikurage','enoki','pakuchi','tofu'):
        t=np.clip((g-np.maximum(r,b)-2)/18,0,1)*np.clip((np.minimum(r,b)-150)/40,0,1);p=p+t[...,None]*(bg-mint)
    if n in('bunmoja','harusame','itaharusame'):
        t=1-np.clip((b-(100 if n!='harusame' else 92))/(80 if n!='harusame' else 50),0,1);p=p+t[...,None]*(bg-np.where((p.sum(-1)>0)[...,None],np.maximum(p,brown),brown))
    o=np.clip(p*k+bg*(1-k),0,255).astype('uint8')
    Image.fromarray(o).resize((360,360),1).save(D+n+'.webp',quality=86,method=6)
