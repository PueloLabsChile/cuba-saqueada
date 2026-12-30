import sys,json; sys.path.insert(0,'v8'); from afiche import *; from portada import persona,rayos,random
from shapely.geometry import shape,Point
from shapely.affinity import affine_transform
from shapely import transform
W,H=1600,900; NO='#17130f'; OS='#b5771a'
def isla():
    g=next(shape(f['geometry']) for f in json.load(open('fuentes/ne10.geojson',encoding='utf8'))['features'] if f['properties'].get('ADM0_A3')=='CUB')
    a,b,c,d=g.bounds; k=1500/(c-a); q=[p for p in g.geoms if p.area>.02]
    f=lambda A: np.c_[50+(A[:,0]-a)*k, 455-(A[:,1]-(b+d)/2)*k*1.42]
    return [transform(p,f).simplify(1.6) for p in q]
def dd(p): return 'M'+'L'.join(f'{x:.0f},{y:.0f}' for x,y in p.exterior.coords)+'Z'
def dedo(d,z,c,b=7): return f'<path d="{d}" stroke="{N}" stroke-width="{z+2*b}" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" stroke="{c}" stroke-width="{z}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
def una(x,y,g,k=1): return f'<path transform="translate({x},{y}) rotate({g}) scale({k})" d="M-30,-8C-34,34 -20,84 14,122C18,80 34,40 31,-8C14,-24 -14,-24 -30,-8Z" fill="{N}" stroke="{P}" stroke-width="5" stroke-linejoin="round"/>'
def arrugas(L): return ''.join(f'<path d="M{x-w/2:.0f},{y}q{w/2},16 {w},0" transform="rotate({g} {x} {y})" stroke="{N}" stroke-width="5" fill="none"/>' for x,y,w,g in L)
def garra():
    s=f'<path d="M985,-20H1225C1232,60 1212,120 1176,170H1040C1002,120 980,60 985,-20Z" fill="{P}" stroke="{N}" stroke-width="7"/>'
    s+=''.join(f'<path d="M{x},{y}l18,46l18,-46" stroke="{N}" stroke-width="5" fill="none" stroke-linejoin="round"/>' for y,xs in((20,(1010,1062,1114,1166)),(78,(1026,1078,1130)),(128,(1054,1106))) for x in xs)
    s+=una(884,352,10,.95)+una(1112,462,0,1.15)+una(1352,520,-8,1.05)
    s+=dedo('M1106,176C1010,186 910,220 886,344',64,O)+dedo('M1110,176C1216,190 1330,290 1352,512',64,O)+dedo('M1108,160L1112,450',72,O)
    return s+arrugas([(1108,y,66,0) for y in(235,280,325,370,415)]+[(970,232,58,44),(922,270,58,30),(896,312,58,14),(1250,254,58,-42),(1300,318,58,-26),(1330,384,58,-15),(1344,450,58,-8)])
def mano():
    # el brazo es un hotel encendido
    s=f'<path d="M322,950V760H606V950Z" fill="{G}" stroke="{N}" stroke-width="7"/>'
    random.seed(4); s+=''.join(f'<rect x="{342+i*42}" y="{808+j*42}" width="25" height="28" fill="{O if random.random()<.8 else N}"/>' for i in range(6) for j in range(3))
    s+=f'<path d="M296,716H632V782H296Z" fill="{O}" stroke="{N}" stroke-width="7"/>'+''.join(est(x,749,20,R) for x in(372,464,556))
    # palma y dorso, detrás de la isla
    s+=f'<path d="M304,720C262,650 262,560 292,470C312,400 318,300 330,200C420,130 600,130 672,210C690,330 680,420 668,500C664,590 660,660 624,720Z" fill="{P}" stroke="{N}" stroke-width="7"/>'
    s+=''.join(f'<path d="{d}" stroke="{N}" stroke-width="6" fill="none" stroke-linecap="round"/>' for d in('M520,690C524,640 540,600 572,560','M580,692C586,650 598,620 622,590'))
    return s
def dedos():
    s=''
    for x,a,b,g in((640,170,276,-7),(560,140,262,-3),(478,130,250,2),(398,146,246,8)):
        s+=f'<g transform="rotate({g} {x} {a})">'+dedo(f'M{x},{a}V{b}',66,P)+arrugas([(x,a+8,48,0),(x,a+50,44,0)])+'</g>'
    # pulgar por delante
    return s+dedo('M372,640C352,560 366,470 424,392',78,P)+f'<path d="M330,640C336,690 350,712 372,716H440C420,690 412,664 410,630Z" fill="{P}"/>'+arrugas([(372,524,56,14),(394,450,50,26)])
def pueblo(I):
    from shapely.ops import unary_union
    g=max(I,key=lambda p:p.area); s=''; random.seed(7)
    for x in range(200,1530,66):
        ys=[y for y in range(200,760,4) if g.contains(Point(x,y))]
        if len(ys)<24: continue
        k=min(.66,len(ys)*4/300)*random.choice((1,.94,.86)); y=round(ys[-1]-40*k); s+=persona(x,y,k,random.choice((0,1,2,3)),N,False)+f'<ellipse cx="{x+92*k:.0f}" cy="{y-76*k:.0f}" rx="{30*k:.0f}" ry="{11*k:.0f}" fill="{P}"/>'
    return f'<clipPath id="i"><path d="{dd(g)}"/></clipPath><g clip-path="url(#i)">{s}</g>'
def escena():
    I=isla(); s=f'<rect x="-40" y="-40" width="{W+80}" height="{H+80}" fill="{NO}"/>'+rayos(800,455,20,1500,'#30251b')
    for x,y,k,g in((96,110,1.2,150),(262,70,.9,150),(760,80,1.05,165),(1500,130,1.2,205),(1390,60,.85,200)): s+=jet(x,y,k,g,'#8a7350')
    g=max(I,key=lambda p:p.area); chicas=[p for p in I if p is not g]
    def capa(L): return ''.join(f'<path d="{dd(p)}" transform="translate(12,16)" fill="#000"/>' for p in L)+''.join(f'<path d="{dd(p)}" fill="{N}" stroke="{N}" stroke-width="18" stroke-linejoin="round"/><path d="{dd(p)}" fill="{R}" stroke="{P}" stroke-width="6" stroke-linejoin="round"/>' for p in L)
    s+=capa(chicas)+mano()+capa([g])
    s+=pueblo(I)
    for x,y,g in((1116,612,6),(1362,655,-10)): s+=f'<path transform="translate({x},{y}) rotate({g})" d="M-6,-24L8,4L-10,22L6,60L20,24L6,8L22,-16Z" fill="{NO}"/>'
    return s+dedos()+garra()
if __name__=='__main__':
    im=foto('portada2',f'<svg width={W} height={H} viewBox="0 0 {W} {H}" style="display:block">{FILT}<g filter="url(#ink)">{escena()}</g></svg>',W,H); im.resize((2000,1125),Image.LANCZOS).save('figuras-v8/portada.jpg',quality=88)
