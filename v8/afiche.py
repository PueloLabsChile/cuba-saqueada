# Lenguaje de afiche serigráfico para Kitus: cuatro tintas, papel gastado, borde irregular
import os,subprocess,math,numpy as np
from PIL import Image,ImageFilter
AQ=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(AQ)
P,R,O,N,G='#efe1c4','#c62f1d','#dc9b2c','#1b1713','#5f5a35'  # papel, rojo, ocre, negro, oliva
FILT='<defs><filter id="ink" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="7"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter><filter id="ink2"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="2.4"/></filter></defs>'
CSS="@import url('https://fonts.googleapis.com/css2?family=Anton&family=Libre+Franklin:ital,wght@0,500;0,600;0,700;0,800;1,500&display=swap');*{box-sizing:border-box}body{margin:0;background:"+P+";color:"+N+";font-family:'Libre Franklin',Arial}.a{font-family:Anton,Impact;font-weight:400}"
def est(x,y,r,c,g=0): return f'<path transform="translate({x},{y}) rotate({g})" d="M'+'L'.join(f'{(r if k%2==0 else r*.40)*math.sin(k*math.pi/5):.1f} {-(r if k%2==0 else r*.40)*math.cos(k*math.pi/5):.1f}' for k in range(10))+f'Z" fill="{c}"/>'
JET='M0,-60L7,-34L12,-14L50,14V24L14,20L12,36L28,50V57L4,52L0,58L-4,52L-28,57V50L-12,36L-14,20L-50,24V14L-12,-14L-7,-34Z'
def jet(x,y,k,g,c): return f'<path d="{JET}" transform="translate({x},{y}) rotate({g}) scale({k})" fill="{c}"/>'
def TX(x,y,t,z,c=N,an='start',f='a',w=700,r=0): 
    fam="Anton,Impact" if f=='a' else "'Libre Franklin',Arial"; tr=f' transform="rotate({r} {x} {y})"' if r else ''
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{z}" font-weight="{400 if f=="a" else w}" fill="{c}" text-anchor="{an}"{tr}>{t}</text>'
def papel(im,s=1):
    a=np.asarray(im.convert('RGB')).astype(float); H,W=a.shape[:2]; g=np.random.default_rng(s)
    def ruido(q): return np.asarray(Image.fromarray((g.random((H//q+2,W//q+2))*255).astype('uint8')).resize((W,H),Image.BICUBIC)).astype(float)/255-.5
    fib=ruido(2)*9+ruido(9)*7+ruido(160)*12+ruido(500)*10
    lum=a.mean(-1); tinta=np.clip((200-lum)/90,0,1)            # donde hay tinta, el papel asoma en motas
    mot=(ruido(3)+.55*ruido(7)+.5*ruido(60))>.56; pap=np.array([239,225,196.])
    k=(mot*tinta*.62)[...,None]; a=a*(1-k)+pap*k
    y,x=np.mgrid[0:H,0:W]; v=np.maximum(abs(x/W-.5),abs(y/H-.5))*2; a=a*(1-np.clip(v-.93,0,1)*1.1)[...,None]
    return Image.fromarray(np.clip(a+fib[...,None]*np.array([1,.97,.85]),0,255).astype('uint8'))
def foto(n,html,W,H,grano=True,e=2,recorta=False):
    h=os.path.abspath(f'v8/_{n}.html'); open(h,'w',encoding='utf8').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style>{html}')
    subprocess.run([r"C:\Program Files\Google\Chrome\Application\chrome.exe","--headless=new","--disable-gpu","--hide-scrollbars",f"--user-data-dir={os.environ['TEMP']}\\kp8{n}",f"--force-device-scale-factor={e}",f"--window-size={W},{H}","--virtual-time-budget=6000",f"--screenshot={h[:-5]}.png","file:///"+h.replace(chr(92),'/')],capture_output=True,timeout=55)
    im=Image.open(h[:-5]+'.png').convert('RGB'); 
    if recorta:
        a=np.asarray(im).astype(int); f=np.where(np.abs(a-np.array([239,225,196])).sum(-1).max(1)>60)[0].max(); im=im.crop((0,0,im.width,min(im.height,f+22*e)))
    return papel(im) if grano else im
