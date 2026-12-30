# Láminas v8 en formato único 1080x760 (cabe en una pantalla). Uso: python -X utf8 v8/laminas.py [nombres]
import sys,json,math; sys.path.insert(0,'v8'); from afiche import *
from shapely.geometry import shape,box,LineString,Polygon
from shapely.ops import polygonize,unary_union
from concurrent.futures import ThreadPoolExecutor
W,H=1080,760; S='#e2c68f'; Q='#7a6d57'; RS='#c4402d'; OS='#d9a03c'
SEL=sys.argv[1:]
NE=[(f['properties'].get('ADM0_A3'),shape(f['geometry'])) for f in json.load(open('fuentes/ne10.geojson',encoding='utf8'))['features']]
def rc(x,y,w,h,c): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}"/>'
def t(x,y,s,z=27,c=N,an='start',w=600): return TX(x,y,s,z,c,an,'f',w)
def n(x,y,s,z=46,c=N,an='start'): return TX(x,y,s,z,c,an)
def marco(tit,s): return f'<rect width="{W}" height="{H}" fill="{P}"/>'+s+n(48,84,tit,54)
m=lambda la:math.log(math.tan(math.pi/4+math.radians(la)/2))
def vista(l0,l1,lac,x0=0,x1=W,yc=430,tol=.03):
    k=(x1-x0)/math.radians(l1-l0); X=lambda l:x0+math.radians(l-l0)*k; Y=lambda la:yc-(m(la)-m(lac))*k; return X,Y,k,tol
def tierra(V,quien,l0,l1,a0,a1):
    X,Y,k,tol=V; B=box(l0,a0,l1,a1); d=''
    for c,g in NE:
        if quien(c) and g.intersects(B):
            q=g.intersection(B).simplify(tol)
            for p in getattr(q,'geoms',[q]):
                if p.geom_type=='Polygon' and p.area>tol*tol: d+='M'+'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a,b in p.exterior.coords)+'Z'
    return d
CU=lambda c:c in('CUB','USG')
def ubicacion():
    V=vista(-101,-59,18.9,yc=460); X,Y=V[:2]; s=rc(0,0,W,H,'#cfd6c4')+f'<path d="{tierra(V,lambda c:not CU(c),-103,-57,4,40)}" fill="{S}"/><path d="{tierra(V,CU,-86,-73,19,24)}" fill="{RS}"/>'+rc(0,0,W,116,P)
    s+=n(X(-89.5),158,'Estados Unidos',32,N,'middle')+n(X(-100.4),Y(20.2),'México',32)+n(X(-65),Y(8.1),'Venezuela',32,N,'middle')+n(X(-79.8),Y(19.2),'Cuba',52,RS,'middle')
    a=(X(-81.8),Y(24.55)); b=(X(-82.35),Y(23.15)); s+=f'<path d="M{a[0]:.0f},{a[1]:.0f}L{b[0]:.0f},{b[1]:.0f}" stroke="{N}" stroke-width="6"/>'+n(X(-79.2),Y(25.6),'150 km',36)
    return 'A 150 kilómetros de Estados Unidos',s
def socialismo():
    F=[('Propiedad de todo el pueblo','Nadie revisa a los militares'),('A cada cual según su trabajo','Nueve dólares al mes'),('Los trabajadores participan','“Huelga” no aparece en ella'),('El pueblo está representado','470 candidatos para 470 escaños')]
    s=rc(540,116,540,H-116,RS)+t(48,176,'Lo que dice su Constitución',27,Q)+t(582,176,'Lo que ocurre',27,P)
    for i,(a,b) in enumerate(F):
        y=262+i*132; s+=n(48,y,a,35)+n(582,y,b,35,P)+(rc(48,y+46,984,2,'#1b171355') if i<3 else '')
    return 'Se llama socialismo',s
def duenos1959():
    s=''
    for i,(v,a,b) in enumerate(((90,'Minas','y concesiones'),(80,'Servicios','públicos'),(40,'Tierras','azucareras'))):
        x=72+i*336; h=360; s+=rc(x,190,264,h,S)+rc(x,190+h*(1-v/100),264,h*v/100,RS)+n(x+132,190+h-26,f'{v} %',82,P,'middle')+n(x+132,612,a,38,N,'middle')+t(x+132,650,b,27,Q,'middle')
    return 'De quién era Cuba en 1959',s+t(48,712,'En rojo, la parte en manos de empresas de Estados Unidos.',26,Q)
def clases():
    G_=[(1958,.57),(1965,.28),(1986,.22),(1989,.25),(1996,.39),(1999,.407),(2018,.45)]; X=lambda a:90+(a-1956)*13.9; Y=lambda v:650-(v-.12)*1010; L=[(X(a),Y(v)) for a,v in G_]
    s=f'<path d="M{L[0][0]:.0f},664'+''.join(f'L{x:.0f},{y:.0f}' for x,y in L)+f'V664Z" fill="{S}"/><path d="M'+'L'.join(f'{x:.0f},{y:.0f}' for x,y in L[:6])+f'" fill="none" stroke="{RS}" stroke-width="11" stroke-linejoin="round"/><path d="M{L[5][0]:.0f},{L[5][1]:.0f}L{L[6][0]:.0f},{L[6][1]:.0f}" stroke="{RS}" stroke-width="11" stroke-dasharray="16 12"/>'
    s+=''.join(f'<circle cx="{L[i][0]:.0f}" cy="{L[i][1]:.0f}" r="13" fill="{P}" stroke="{RS}" stroke-width="7"/>' for i in(0,1,2,5,6))
    for i,tx,dx,dy,an in((0,'0,57',28,12,'start'),(1,'0,28',10,-26,'start'),(2,'0,22',0,-34,'middle'),(5,'0,41',-6,-32,'middle'),(6,'más de 0,45',34,-34,'end')): s+=n(L[i][0]+dx,L[i][1]+dy,tx,44,N,an)
    s+=''.join(t(X(a),706,str(a),27,Q,'middle') for a in(1958,1986,1999,2018))
    return 'La desigualdad bajó y volvió a subir',s
def social():
    s=''
    for ox,an,v,tx in((72,'2008',42,'42 %'),(588,'2024',19.5,'19,5 %')):
        for i in range(100):
            y,x=divmod(i,10); r=rc(ox+x*42,250+y*42,35,35,S)
            if i<int(v): r=rc(ox+x*42,250+y*42,35,35,RS)
            elif i<v: r+=rc(ox+x*42,250+y*42,17.5,35,RS)
            s+=r
        s+=n(ox,212,tx,72,RS)+t(ox+412,212,an,34,Q,'end')
    return 'Lo que dejó de gastar en su gente',s+t(72,718,'De cada cien pesos que produce el país.',26,Q)
Z=[('Varadero',16,-81.2,23.16),('La Habana',30,-82.37,23.1),('Cayo Santa María',18,-79.05,22.62),('Cayo Coco',9,-78.3,22.5),('Trinidad',3,-80.02,21.92),('Holguín',8,-75.65,21.02),('Baracoa',7,-74.5,20.36),('Cabo San Antonio',1,-84.94,21.9)]
def isla(yc=440): return vista(-85.4,-73.6,21.6,30,1050,yc,.008)
def empresas():
    D=json.load(open('puntos-mapa.json',encoding='utf8')); assert sum(z[1] for z in Z)==len(D['hoteles'])
    V=isla(470); X,Y=V[:2]; s=f'<path d="{tierra(V,CU,-86,-73,19,24)}" fill="{S}"/>'
    for k in('bfi','fincimex','logistica'): s+=''.join(f'<circle cx="{X(lo):.0f}" cy="{Y(la):.0f}" r="7" fill="{N}"/>' for la,lo in D[k])
    for nm,v,lo,la in Z: 
        r=11*math.sqrt(v); s+=f'<circle cx="{X(lo):.0f}" cy="{Y(la):.0f}" r="{r:.0f}" fill="{RS}" fill-opacity=".92"/>'+(n(X(lo),Y(la)+r*.33,str(v),max(26,r*.95),P,'middle') if v>2 else '')
    for nm,dx,dy,an in(('La Habana',-20,-78,'middle'),('Varadero',62,-46,'start'),('Cayo Santa María',-30,-58,'start'),('Cayo Coco',42,10,'start'),('Holguín',28,-42,'middle'),('Baracoa',10,58,'middle')):
        z=[q for q in Z if q[0]==nm][0]; s+=n(X(z[2])+dx,Y(z[3])+dy,nm,29,N,an)
    s+=f'<circle cx="68" cy="640" r="16" fill="{RS}"/>'+t(98,650,'Hoteles por zona, 92 en total',27)+f'<circle cx="68" cy="694" r="8" fill="{N}"/>'+t(98,703,'Bancos, oficinas de remesas y puertos',27)
    return 'El emporio de los militares',s
def circuito():
    s=''
    def flujo(x0,y0,x1,y1,w,c): return f'<path d="M{x0},{y0}C{(x0+x1)/2},{y0} {(x0+x1)/2},{y1} {x1},{y1}" fill="none" stroke="{c}" stroke-width="{w}"/>'
    A=[('Médicos y servicios','5.391 millones',212,56),('Níquel, tabaco, ron','1.474 millones',372,16),('Turismo y remesas','Sin cifra completa',532,24)]
    B=[('Hoteles','37 de cada 100 pesos',212,56),('Importaciones','8.071 millones',372,24),('El trabajador','9 dólares al mes',532,6)]
    for i,(a,b,y,w) in enumerate(A): s+=flujo(330,y,440,330+i*62,w,OS)
    for i,(a,b,y,w) in enumerate(B): s+=flujo(640,330+i*62,752,y,w,OS)
    for a,b,y,w in A: s+=n(48,y-2,a,33)+t(48,y+34,b,25,Q)
    for a,b,y,w in B: s+=n(770,y-2,a,33)+t(770,y+34,b,25,Q)
    s+=rc(418,212,244,360,RS)+n(540,330,'GAESA',56,P,'middle')+n(540,382,'y el Estado',34,P,'middle')+''.join(t(540,448+i*32,l,24,P,'middle') for i,l in enumerate(('Nadie de afuera','puede revisar','estas cuentas')))
    return 'El camino de los dólares',s+t(48,712,'El grosor de las líneas es ilustrativo.',24,Q)
def inversion():
    k=430/37.4; b=640; s=rc(0,b,W,H-b,N); h=37.4*k; s+=rc(90,b-h,300,h,RS)+''.join(rc(112+i*48,b-h+20+j*45,26,26,P) for i in range(6) for j in range(9))
    s+=rc(520,b-2.7*k,200,2.7*k,'#6a6540')+rc(800,b-2*k,200,2*k,OS)+n(420,300,'37,4 %',92,RS)+n(620,b-60,'2,7 %',62,N,'middle')+n(900,b-54,'2 %',62,N,'middle')
    s+=n(240,706,'Inmuebles y hoteles',33,P,'middle')+n(620,706,'El campo',33,P,'middle')+n(900,706,'La salud',33,P,'middle')
    return 'En qué invirtió Cuba en 2024',s
def creditos():
    s=''; k=930/65
    for i,(a,b,v,tx,c) in enumerate((('Ayuda de la Unión Soviética','1960 a 1990',65,'65.000 millones de dólares',RS),('Deuda que perdonó Rusia','2014',31.68,'31.700 millones',OS),('Ayuda e inversión de Venezuela','solo en 2012',14,'14.000 millones',RS),('Deuda que perdonó el Club de París','2015',8.5,'8.500 millones',OS))):
        y=176+i*144; s+=n(48,y,a,33)+t(1032,y,b,26,Q,'end')+rc(48,y+18,v*k,62,c)+(n(68,y+61,tx,33,P if c==RS else N) if v>30 else n(48+v*k+18,y+61,tx,33))
    return 'Vivir del crédito ajeno',s+f''
def carestia():
    k=984/7354; a,b=3800*k,2400*k; s=t(48,170,'Un mes de trabajo: 7.354 pesos',30,Q)
    s+=rc(48,200,a-6,300,OS)+rc(48+a,200,b-6,300,RS)+rc(48+a+b,200,984-a-b,300,S)
    s+=''.join(f'<ellipse cx="{84+i%10*48}" cy="{366+i//10*46}" rx="14" ry="18" fill="{P}"/>' for i in range(30))+n(68,272,'30 huevos',46)+t(68,312,'3.800 pesos',27)
    s+=n(48+a+20,272,'Una botella de aceite' if 0 else 'Aceite',46,P)+t(48+a+20,312,'2.400 pesos',27,P)+n(48+a+b+14,272,'Sobran',38)+t(48+a+b+14,312,'1.154',27)
    bx=48+a+b/2-10; s+=f'<path d="M{bx-14},360h28v26q26,14 26,44v56h-80v-56q0,-30 26,-44z" fill="{P}"/>'
    s+=n(48,590,'Con lo que sobra no alcanza',44)+n(48,646,'para una libra de cerdo',44)+t(48,700,'La libra llegó a 2.200 pesos en noviembre.',27,Q)
    return 'El sueldo se va en huevos y aceite',s
PR={'Playa':75000,'Plaza de la Revolución':40000,'Boyeros':26250,'Diez de Octubre':25000,'Habana del Este':18500,'La Habana Vieja':16000,'Centro Habana':15625,'Cerro':15250,'Marianao':15000,'Arroyo Naranjo':14000,'Cotorro':11000,'La Lisa':10500,'Guanabacoa':10000,'San Miguel del Padrón':9000,'Regla':7500}
def barrios():
    pol={}
    for q in json.load(open('fuentes/v4/muni.json',encoding='utf8'))['elements']:
        nm=q['tags'].get('name')
        if q['tags'].get('admin_level')!='6' or nm not in PR: continue
        L=[LineString([(p['lon'],p['lat']) for p in g['geometry']]) for g in q['members'] if g.get('geometry') and g['type']=='way' and g.get('role')!='inner' and len(g['geometry'])>1]
        pol[nm]=max(polygonize(unary_union(L)),key=lambda g:g.area).simplify(.0014)
    assert len(pol)==15; a0,b0,a1,b1=unary_union(list(pol.values())).bounds; K=800/(a1-a0); X=lambda x:140+(x-a0)*K; Y=lambda y:300+(b1-y)*K*.62; HZ=lambda v:v/75000*150
    def mez(v,f=1):
        u=(math.log(v)-math.log(7500))/math.log(10); A=((226,198,143),(217,160,60),(196,64,45)); u*=2; i=min(1,int(u)); u-=i; return '#%02x%02x%02x'%tuple(int((A[i][j]+(A[i+1][j]-A[i][j])*u)*f) for j in range(3))
    s=''; C={}
    for nm,g in sorted(pol.items(),key=lambda z:-z[1].centroid.y):
        v=PR[nm]; h=HZ(v); p=[(X(x),Y(y)) for x,y in g.exterior.coords]
        for (ax,ay),(bx,by) in sorted(zip(p,p[1:]),key=lambda z:z[0][1]+z[1][1]): s+=f'<path d="M{ax:.1f} {ay:.1f}L{bx:.1f} {by:.1f}V{by-h:.1f}L{ax:.1f} {ay-h:.1f}Z" fill="{mez(v,.55)}"/>'
        s+='<path d="M'+'L'.join(f'{x:.1f} {y-h:.1f}' for x,y in p)+f'Z" fill="{mez(v)}" stroke="{N}" stroke-width="2"/>'; c=g.representative_point(); C[nm]=(X(c.x),Y(c.y)-h)
    for nm,tx,x,y,an in(('Playa','75.000 dólares',48,190,'start'),('Plaza de la Revolución','40.000',470,196,'start'),('Regla','7.500',800,196,'start'),('San Miguel del Padrón','9.000',690,690,'start')):
        cx,cy=C[nm]; ex,ey=(x+60,y+48) if y<400 else (x+60,y-36); s+=f'<path d="M{cx:.0f} {cy:.0f}L{ex} {ey}" stroke="{N}" stroke-width="3"/><circle cx="{cx:.0f}" cy="{cy:.0f}" r="7" fill="{N}"/>'+n(x,y,{'Plaza de la Revolución':'El Vedado'}.get(nm,nm),32)+t(x,y+33,tx,27,Q)
    return 'Barrios altos y bajos en La Habana',s
def embargo():
    V=vista(-126,126,16,yc=500,tol=.4); X,Y=V[:2]; s=f'<path d="{tierra(V,lambda c:c not in("USA","ATA"),-130,130,-48,68)}" fill="{S}"/><path d="{tierra(V,lambda c:c=="USA",-130,-60,20,52)}" fill="{RS}"/>'
    cx,cy=X(-79.5),Y(22)
    for nm,lo,la,v,al,dx,dy,an in(('China',104,35,1554,170,4,44,'middle'),('España',-4,40,1254,60,6,42,'start'),('Rusia',45,57,298,60,14,10,'start'),('Canadá',-100,56,454,0,14,-14,'start'),('México',-102,23,361,20,-20,10,'end'),('Brasil',-50,-14,386,0,16,12,'start')):
        x,y=X(lo),Y(la); d=f'M{x:.0f},{y:.0f}Q{(x+cx)/2+(0 if al else 24):.0f},{(min(y,cy)-al) if al else (y+cy)/2:.0f} {cx:.0f},{cy:.0f}'; s+=f'<path d="{d}" fill="none" stroke="{N}" stroke-width="{3+v/130:.1f}" stroke-linecap="round"/><circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="{N}"/>'+n(x+dx,y+dy,nm,29,N,an)
    s+=f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="14" fill="{P}" stroke="{N}" stroke-width="7"/>'+rc(0,0,W,150,P)+t(48,130,'Hasta 2025 Cuba comerciaba con medio mundo.',28,Q)
    return 'El embargo no es un bloqueo',s
def cerco():
    V=vista(-103,-59,19.4,yc=455); X,Y=V[:2]; o=lambda c:c not in('USA','MEX','VEN') and not CU(c); B=(-105,-57,3,40)
    s=rc(0,0,W,H,'#2a251f')+f'<path d="{tierra(V,o,*B)}" fill="#4d4536"/><path d="{tierra(V,lambda c:c in("MEX","VEN"),*B)}" fill="{OS}"/><path d="{tierra(V,lambda c:c=="USA",*B)}" fill="{RS}"/>'
    cx,cy=X(-79.4),Y(21.7); rx,ry=172,104; s+=f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rx}" ry="{ry}" fill="{RS}" fill-opacity=".22" stroke="{RS}" stroke-width="8" stroke-dasharray="24 13"/><path d="{tierra(V,CU,-86,-73,19,24)}" fill="{P}"/>'
    for (x0,y0),(x1,y1) in(((X(-67),Y(10.4)),(cx+rx*.62,cy+ry*.8)),((X(-94.4),Y(18.2)),(cx-rx*.97,cy+ry*.3))): s+=f'<path d="M{x0:.0f},{y0:.0f}L{x1:.0f},{y1:.0f}" stroke="{P}" stroke-width="7" stroke-dasharray="3 15" stroke-linecap="round"/><path d="M{x1-15:.0f},{y1-15:.0f}l30,30m0,-30l-30,30" stroke="{P}" stroke-width="10"/>'
    x=X(-80.3); s+=f'<path d="M{x:.0f},{Y(26.6):.0f}V{Y(24):.0f}" stroke="{OS}" stroke-width="20"/><path d="M{x-24:.0f},{Y(24)-4:.0f}h48l-24,32z" fill="{OS}"/>'
    s+=rc(0,0,W,112,P)+n(cx-30,cy+66,'Cuba',42,P,'middle')+n(X(-102.2)+10,Y(21.2),'México',32)+n(X(-65.4),Y(7.8),'Venezuela',32,N,'middle')+n(X(-91),162,'Estados Unidos',34,P,'middle')+n(X(-78.4),Y(29.6),'231,7 millones de dólares',34,OS)+t(X(-78.4),Y(29.6)+36,'en combustible vendió Estados Unidos',24,P)
    return 'En 2026 le cerraron el petróleo',s
def recursos():
    V=isla(440); X,Y=V[:2]; s=f'<path d="{tierra(V,CU,-86,-73,19,24)}" fill="{S}"/>'
    for a,b,lo,la,x,y,c,an in(('Zinc y plomo','Con Trafigura, cerrada',-83.95,22.72,48,200,OS,'start'),('Puerto de Mariel','De los militares',-82.75,23.0,370,176,RS,'start'),('Playas y cayos','Hoteles militares',-78.4,22.5,700,230,RS,'start'),('Tabaco','Con socio extranjero',-83.72,22.2,48,560,OS,'start'),('Guantánamo','Base de Estados Unidos',-75.13,19.95,560,690,N,'start'),('Níquel y cobalto','Mitad de Sherritt',-74.93,20.63,800,380,OS,'start')):
        px,py=X(lo),Y(la); ly=y+46 if y<py else y-42; s+=f'<path d="M{px:.0f},{py:.0f}L{x+50},{ly}" stroke="{N}" stroke-width="3"/><circle cx="{px:.0f}" cy="{py:.0f}" r="17" fill="{c}" stroke="{N}" stroke-width="4"/>'+n(x,y,a,32)+t(x,y+32,b,24,Q)
    return 'Lo que está en disputa',s
FN=[ubicacion,socialismo,duenos1959,clases,social,empresas,circuito,inversion,creditos,carestia,barrios,embargo,cerco,recursos]
def hace(f):
    tit,s=f(); im=foto(f.__name__,f'<svg width={W} height={H} viewBox="0 0 {W} {H}" style="display:block">{FILT}<g filter="url(#ink2)">{marco(tit,s)}</g></svg>',W,H,grano=False); a=papel(im); Image.blend(im,a,.62).resize((1620,1140),Image.LANCZOS).save(f'figuras-v8/{f.__name__}.jpg',quality=89)
if __name__=='__main__':
    L=[f for f in FN if not SEL or f.__name__ in SEL]
    with ThreadPoolExecutor(3) as x: list(x.map(hace,L))
    for q in range(0,len(L),6):
        o=Image.new('RGB',(1640,1120*1),'white')
        for i,f in enumerate(L[q:q+6]): o.paste(Image.open(f'figuras-v8/{f.__name__}.jpg').resize((810,570)).resize((530,373)),(i%3*545,i//3*385))
        o.crop((0,0,1640,770)).save(f'v8/m{q//6}.jpg',quality=88)
