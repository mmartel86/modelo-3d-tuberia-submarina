import numpy as np,glob,json
from PIL import Image
from scipy import ndimage as nd
raw=json.load(open('raw.json'));secs=[]
for f in sorted(glob.glob('pg/*.png')):
    a=np.asarray(Image.open(f).convert('L')).astype(int)
    m=(a>70)&(a<110); m=nd.binary_closing(m,iterations=3); m=nd.binary_fill_holes(m)
    lab,n=nd.label(m); sz=nd.sum(m,lab,range(1,n+1))
    comps=sorted([i+1 for i,s in enumerate(sz) if s>20000],key=lambda i:nd.center_of_mass(m,lab,i)[0])
    for i in comps:
        mk=nd.binary_opening(lab==i,structure=np.ones((9,9)))  # quita astillas delgadas
        l2,_=nd.label(mk); big=np.argmax(np.bincount(l2.ravel())[1:])+1; mk=l2==big
        secs.append(mk)
out=[]
for mk,(s,ft,A,o) in zip(secs,raw):
    cy,cx=nd.center_of_mass(mk); k=np.sqrt(A/mk.sum()); H,W=mk.shape
    rad=[]
    for j in range(72):
        t=-np.pi+(j+.5)/72*2*np.pi; d=0
        while True:
            y=int(round(cy-np.sin(t)*(d+1)));x=int(round(cx+np.cos(t)*(d+1)))
            if not(0<=y<H and 0<=x<W) or not mk[y,x]: break
            d+=1
        rad.append(d*k)
    rad=np.array(rad); rad=np.median(np.stack([np.roll(rad,-1),rad,np.roll(rad,1)]),0)
    rad=np.minimum(rad,59.05)
    out.append({'s':s,'ft':ft,'a':A,'o':o,'r':[round(float(x),1) for x in rad]})
json.dump(out,open('secs.json','w'))
R=np.array([x['r'] for x in out]);print(len(out),R.max(),R.min(),np.percentile(R,[5,50,95]))
