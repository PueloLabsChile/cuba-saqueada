# Figuras académicas 1080x760, fondo blanco. Uso: python -X utf8 v8/academicas.py [nombres]
import sys,json,math,os,subprocess; ARG=sys.argv[1:]; sys.argv=sys.argv[:1]; sys.path.insert(0,'v8')
from laminas import NE,CU,Z,PR,vista,tierra,m,Image,ThreadPoolExecutor,LineString,polygonize,unary_union
from shapely.ops import polylabel
W,H=1080,760; RJ,AZ,OC='#a8322d','#2f6f9f','#c98a1b'; TI,GR,LI,TE,MAR='#1c1c1c','#5d5d5d','#dcdcdc','#e4e1da','#f3f6f8'
def T(x,y,s,z=25,c=TI,an='start',w=400,f='F'): return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{"Newsreader,Georgia,serif" if f=="N" else "Libre Franklin,Arial"}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{an}">{s}</text>'
def rc(x,y,w,h,c,e=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {e}/>'
def ln(a,b,c,d,col=LI,w=1.5,e=''): return f'<path d="M{a:.1f},{b:.1f}L{c:.1f},{d:.1f}" stroke="{col}" stroke-width="{w}" fill="none" {e}/>'
def pt(x,y,r,c,hueco=False): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{"#fff" if hueco else c}" stroke="{c if hueco else "#fff"}" stroke-width="{4 if hueco else 2}"/>'
def mil(v): return f'{v:,.0f}'.replace(',','.')
def dec(v): return f'{v:.1f}'.replace('.',',')
def ejex(X,vals,y0,y1,fmt=str): return ''.join(ln(X(v),y0,X(v),y1,'#8a8a8a' if v==0 else LI)+T(X(v),y1+34,fmt(v),24,GR,'middle') for v in vals)
def halo(s): return f'<g paint-order="stroke" stroke="#fff" stroke-width="4.5" stroke-linejoin="round">{s}</g>'
def mapa(V,y0,y1,capas,lons,lats,lat,km,ex=48,ey=None,der=False):
    X,Y,k,_=V; px=k/(6371*math.cos(math.radians(lat)))*km; x0,x1=48,1032; ey=ey or y1-30
    s=rc(x0,y0,x1-x0,y1-y0,MAR)+f'<clipPath id="c"><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}"/></clipPath><g clip-path="url(#c)">'+''.join(ln(X(l),y0,X(l),y1,'#d3dce2',1.2) for l in lons)+''.join(ln(x0,Y(a),x1,Y(a),'#d3dce2',1.2) for a in lats)+capas+'</g>'
    s+=rc(x0,y0,x1-x0,y1-y0,'none','stroke="#8a8a8a" stroke-width="1.5"')+''.join(T(X(l),y1+30,f'{abs(l)}° O' if l<0 else '0°' if l==0 else f'{l}° E',22,GR,'middle') for l in lons)
    s+=''.join(T(x1-8 if der else x0+8,Y(a)-6,f'{abs(a)}° {"N" if a>0 else "S"}' if a else '0°',22,GR,'end' if der else 'start') for a in lats)
    if km: s+=ln(ex,ey,ex+px,ey,TI,4)+ln(ex,ey-8,ex,ey+8,TI,3)+ln(ex+px,ey-8,ex+px,ey+8,TI,3)+T(ex+px/2,ey-14,f'{km} km',23,TI,'middle')
    return s
def P(d,c,e='stroke="#fff" stroke-width="1"'): return f'<path d="{d}" fill="{c}" {e}/>'
def ubicacion():
    V=vista(-104,-56,20.4,48,1032,410); X,Y=V[:2]; B=(-108,-52,2,42)
    c=P(tierra(V,lambda c:not CU(c),*B),TE)+P(tierra(V,CU,-86,-73,19,24),RJ)
    s=mapa(V,124,690,c,(-95,-85,-75,-65),(10,15,20,25,30),20,500,780,170)
    a,b=(X(-81.8),Y(24.55)),(X(-82.35),Y(23.15)); s+=ln(*a,*b,TI,4)+halo(T(X(-81.2),Y(23.75),'150 km',25,TI,'start',700))
    for t_,lo,la,an in(('Estados Unidos',-90,31.2,'middle'),('México',-101,23,'middle'),('Venezuela',-65.5,8,'middle'),('Golfo de México',-91,25.8,'middle'),('Mar Caribe',-75.5,14.6,'middle')): s+=T(X(lo),Y(la),t_,25,GR if t_[0] in'GM' and t_!='México' else TI,an)
    return 'Localización de Cuba en la cuenca del Caribe','Distancia mínima aproximada a la costa de Florida. Proyección Mercator.',s+halo(T(X(-79),Y(20),'Cuba',30,RJ,'end',700))
def socialismo():
    F=[('Art. 18',('Propiedad de todo el pueblo','sobre los medios fundamentales'),('La Contraloría no supervisa','a GAESA')),('Art. 20',('Los trabajadores participan en la','planificación, la gestión y el control'),('La Constitución no menciona','la huelga')),('Art. 65',('“A cada cual según','su trabajo”'),('Salario estatal medio de unos','9 dólares al mes')),('Art. 102',('La Asamblea Nacional','“representa a todo el pueblo”'),('470 candidatos para','470 escaños, 2023'))]
    s=ln(48,132,1032,132,TI,3)+T(48,172,'Norma',25,TI,w=700)+T(170,172,'Lo que establece',25,TI,w=700)+T(650,172,'Lo que se constata',25,RJ,w=700)+ln(48,192,1032,192,TI,1.5)
    for i,(a,b,c) in enumerate(F):
        y=242+i*122; s+=T(48,y,a,25,GR)+''.join(T(170,y+j*34,q,26) for j,q in enumerate(b))+''.join(T(650,y+j*34,q,26,TI,w=600) for j,q in enumerate(c))+(ln(48,y+70,1032,y+70) if i<3 else '')
    return 'La Constitución cubana de 2019 frente a los hechos','Disposiciones sobre propiedad, trabajo y representación.',s+ln(48,690,1032,690,TI,3)
def duenos1959():
    X=lambda v:400+v*6.1; s=ejex(X,(0,25,50,75,100),140,640,lambda v:f'{v} %')
    for i,(a,b,v) in enumerate((('Minas y','concesiones mineras',90),('Servicios','públicos',80),('Tierras','azucareras',40))):
        y=180+i*160; s+=rc(400,y,610,90,'#efefef')+rc(400,y,v*6.1,90,RJ)+T(380,y+40,a,27,an='end')+T(380,y+72,b,27,an='end')+T(X(v)-16,y+57,f'{v} %',32,'#fff','end',700)
    return 'Propiedad estadounidense en la economía cubana','Porcentaje aproximado en manos de empresas de Estados Unidos, inicios de 1959.',s
def clases():
    X=lambda a:110+(a-1955)*13.6; Y=lambda v:640-v*760
    s=''.join(ln(110,Y(v),1032,Y(v),'#8a8a8a' if v==0 else LI)+T(96,Y(v)+8,f'{v:.1f}'.replace('.',','),24,GR,'end') for v in(0,.1,.2,.3,.4,.5,.6))+''.join(T(X(a),676,a,24,GR,'middle') for a in(1960,1970,1980,1990,2000,2010,2020))
    A=[(1958,.57),(1965,.28)]; B=[(1986,.22),(1989,.25),(1996,.39),(1999,.407)]
    pl=lambda L,c:'<path d="M'+'L'.join(f'{X(a):.1f},{Y(v):.1f}' for a,v in L)+f'" fill="none" stroke="{c}" stroke-width="3"/>'
    s+=pl(A,AZ)+pl(B,RJ)+''.join(pt(X(a),Y(v),10,AZ) for a,v in A)+''.join(pt(X(a),Y(v),10,RJ) for a,v in B)+pt(X(1995),Y(.55),9,GR,True)+pt(X(2018),Y(.45),9,OC,True)+ln(X(2018),Y(.45)-14,X(2018),Y(.45)-44,OC,4)+f'<path d="M{X(2018)-9:.0f},{Y(.45)-42:.0f}h18l-9,-15z" fill="{OC}"/>'
    for a,v,t_,dx,dy,an in((1958,.57,'0,57',18,6,'start'),(1965,.28,'0,28',16,-6,'start'),(1986,.22,'0,22',0,38,'middle'),(1999,.407,'0,41',18,10,'start'),(1995,.55,'0,55',-18,8,'end'),(2018,.45,'más de 0,45',36,40,'end')): s+=halo(T(X(a)+dx,Y(v)+dy,t_,26,TI,an,700))
    for i,(c,h,t_) in enumerate(((AZ,0,'Ranis y Kosack, 2004'),(RJ,0,'Brundenius, 2002'),(GR,1,'Fabienke, 2001'),(OC,1,'Torres, 2026'))): x=110+[0,285,520,730][i]; s+=pt(x+10,726,9,c,bool(h))+T(x+28,734,t_,22,GR)
    return 'Desigualdad de ingresos en Cuba, 1958-2018','Índice de Gini (0 = igualdad completa; 1 = concentración absoluta), por autor.',s
def social():
    X=lambda v:330+v*15.4; s=ejex(X,(0,10,20,30,40),170,650,lambda v:f'{v} %'); D=[('Gasto social total',42,19.5),('Educación',14.2,6.1),('Salud y asistencia',12.4,7),('Seguridad social',7.1,4.4)]
    for i,(a,p,q) in enumerate(D):
        y=226+i*122; s+=T(310,y+9,a,27,an='end',w=700 if i==0 else 400)+ln(X(q),y,X(p),y,'#9a9a9a',5)+pt(X(p),y,13,AZ)+pt(X(q),y,13,RJ)+halo(T(X(p)+22,y+9,dec(p).replace(',0',''),26,TI,w=700)+T(X(q)-22,y+9,dec(q).replace(',0',''),26,TI,'end',700))
    s+=pt(345,140,11,AZ)+T(364,149,'2008',25)+pt(465,140,11,RJ)+T(484,149,'2024',25)
    return 'Gasto social del Estado cubano, 2008 y 2024','Porcentaje del producto interno bruto (PIB).',s
def isla(yc): return vista(-85.6,-73.6,21.6,48,1032,yc,.008)
LO,LA=(-84,-82,-80,-78,-76,-74),(20,21,22,23)
from shapely.geometry import shape,Point,box
h4=lambda q,c='#fff',w=4:f'<g paint-order="stroke" stroke="{c}" stroke-width="{w}" stroke-linejoin="round">{q}</g>'
def mar(x,y,q,z=25): return f'<text x="{x}" y="{y}" font-family="Newsreader,Georgia,serif" font-style="italic" font-size="{z}" letter-spacing="1.5" fill="#5f7f95" text-anchor="middle">{q}</text>'
def dpol(g,X,Y): return ''.join('M'+'L'.join(f'{X(a):.1f},{Y(b):.1f}' for a,b in q.exterior.coords)+'Z' for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon')
def estrella(x,y,r,c=TI): return '<path d="M'+'L'.join(f'{x+(r if k%2==0 else r*.42)*math.sin(k*math.pi/5):.1f},{y-(r if k%2==0 else r*.42)*math.cos(k*math.pi/5):.1f}' for k in range(10))+f'Z" fill="{c}" stroke="#fff" stroke-width="2" paint-order="stroke"/>'
import re as _re,html as _h
def ico(n,x,y,z,c,halo='#fff',w=1.9):
    """Pictograma Maki/Temaki (CC0) centrado en x,y, en silueta con halo fino."""
    d=''.join(f'<path d="{" ".join(_h.unescape(q).split())}"/>' for q in _re.findall(r'\sd="([^"]+)"',open(f'fuentes/simbolos/{n}.svg',encoding='utf8').read())); assert d,n
    k=z/15; return f'<g transform="translate({x-z/2:.1f},{y-z/2:.1f}) scale({k:.3f})" fill="{c}" stroke="{halo}" stroke-width="{w}" stroke-linejoin="round" paint-order="stroke">{d}</g>'
def grupos(L,R):
    G=[]
    for x,y in sorted(L):
        q=min(G,key=lambda g:math.dist(g[0],(x,y)),default=None)
        if q and math.dist(q[0],(x,y))<R: q[1].append((x,y)); q[0]=(sum(a for a,_ in q[1])/len(q[1]),sum(b for _,b in q[1])/len(q[1]))
        else: G.append([(x,y),[(x,y)]])
    return [(g[0],len(g[1])) for g in G]
def empresas():
    D=json.load(open('puntos-mapa.json',encoding='utf8')); G={f['properties']['shapeName']:shape(f['geometry']) for f in json.load(open('fuentes/prov/adm1.geojson',encoding='utf8'))['features']}
    C={n:[0,0] for n in G}
    for k,v in [('h',v) for v in D['hoteles'].values()]+[(k,v) for k in('bfi','fincimex','logistica') for v in D[k]]: q=Point(v[1],v[0]); C[min(G,key=lambda n:G[n].distance(q))][k!='h']+=1
    assert sum(map(sum,C.values()))==158 and sum(v[0] for v in C.values())==92
    CL=[(3,'#ebe5d8','1 a 3'),(9,'#ecc9c3','6 a 9'),(22,'#d58f87','13 a 22'),(99,'#a8322d','48')]; col=lambda v:[c for t_,c,_ in CL if v<=t_][0]
    V=isla(420); X,Y=V[:2]; tier=unary_union([g for c,g in NE if CU(c)])
    c=P(dpol(tier.buffer(0),X,Y),'#ebe5d8','stroke="#a9a498" stroke-width="2"')+''.join(P(dpol(g.intersection(tier.buffer(.012)).simplify(.004),X,Y),col(sum(C[n])),'stroke="#8d8677" stroke-width="1.2"') for n,g in G.items())
    s=mapa(V,124,664,c,LO,LA,21.6,200,800,176)+mar(170,170,'Golfo de México')+mar(870,262,'Océano Atlántico')+mar(330,600,'Mar Caribe')
    fila=lambda x,y,nm,tot,an,c:h4(T(x,y,f'{nm}<tspan dx="7" font-weight="700">{tot}</tspan>',24,TI,an),c)
    for n,nm,lo,la in(('Pinar del Rio','Pinar del Río',-83.93,22.42),('Matanzas','Matanzas',-81.14,22.72),('Villa Clara','Villa Clara',-79.92,22.5),('Camagüey','Camagüey',-77.95,21.35),('Las Tunas','Las Tunas',-76.98,20.99),('Holguín','Holguín',-76.05,20.8),('Granma','Granma',-76.8,20.33)):
        k_=col(sum(C[n])); s+=h4(T(X(lo),Y(la),nm,23,TI,'middle')+T(X(lo),Y(la)+25,sum(C[n]),24,TI,'middle',700),k_,3)
    for n,nm,lo,la,x,y,an in(('Artemisa','Artemisa',-83.0,22.85,206,236,'middle'),('Havana','La Habana',-82.3,23.08,330,196,'middle'),('Mayabeque','Mayabeque',-81.95,22.85,480,236,'middle'),('Isle of Youth','Isla de la Juventud',-82.85,21.5,220,500,'middle'),('Cienfuegos','Cienfuegos',-80.45,22.0,404,470,'middle'),('Sancti Spiritus','Sancti Spíritus',-79.5,21.68,500,530,'middle'),('Ciego de Avila','Ciego de Ávila',-78.55,22.2,760,330,'middle'),('Santiago de Cuba','Santiago de Cuba',-75.95,20.05,800,626,'middle'),('Guantánamo','Guantánamo',-74.75,20.3,948,462,'middle')):
        px,py=X(lo),Y(la); s+=ln(px,py,x,y-24 if y>py else y+10,'#6d6d6d',1.4)+fila(x,y,nm,sum(C[n]),an,MAR)
    s+=ico('maki-town-hall',X(-82.46),Y(23.13)-17,27,TI,MAR)
    s+=T(60,731,'Establecimientos',23,TI,w=600)
    for i,(_,c,t_) in enumerate(CL): s+=rc(244+i*124,712,26,22,c,'stroke="#999" stroke-width="1"')+T(278+i*124,731,t_,23)
    s+=ico('maki-town-hall',758,722,26,TI)+T(780,731,'Palacio de la Revolución',23)
    return 'Establecimientos vinculados a GAESA por provincia','158 establecimientos ubicados: 92 hoteles y 66 bancos, oficinas de remesas y centros logísticos.',s
def habana():
    D=json.load(open('puntos-mapa.json',encoding='utf8')); V=vista(-82.452,-82.336,23.1255,48,1032,382); X,Y=V[:2]; B=box(-82.47,23.08,-82.32,23.17)
    E=[e for e in json.load(open('fuentes/prov/hab.json',encoding='utf8'))['elements'] if e.get('tags',{}).get('natural')=='coastline' and e.get('geometry')]
    cost=unary_union([LineString([(p['lon'],p['lat']) for p in e['geometry']]) for e in E]).intersection(box(-82.6,22.99,-82.1,23.22)); piezas=list(polygonize(unary_union([cost,box(-82.6,22.99,-82.1,23.22).exterior])))
    tie=[g for g in piezas if g.contains(Point(-82.387,23.1)) or g.contains(Point(-82.335,23.12))]; assert tie and not any(g.contains(Point(-82.40,23.165)) for g in tie); tie=unary_union(tie)
    K=json.load(open('fuentes/prov/calles.json',encoding='utf8'))['elements']; c=P(dpol(tie,X,Y),'#f1ede6','stroke="#a9a498" stroke-width="1.5"')
    pl=lambda e:'M'+'L'.join(f'{X(p["lon"]):.1f},{Y(p["lat"]):.1f}' for p in e['geometry'])
    c+=''.join(f'<path d="{pl(e)}Z" fill="#dfe6d3"/>' for e in K if e['tags'].get('leisure') and e.get('geometry'))
    for tp,w in((('tertiary',),1.6),(('secondary',),2.6),(('primary','trunk','motorway'),4)): c+=f'<path d="{"".join(pl(e) for e in K if e["tags"].get("highway") in tp)}" fill="none" stroke="#fff" stroke-width="{w+1}"/><path d="{"".join(pl(e) for e in K if e["tags"].get("highway") in tp)}" fill="none" stroke="#cfc8ba" stroke-width="{w-.6}"/>'
    for q in json.load(open('fuentes/v4/muni.json',encoding='utf8'))['elements']:
        if q['tags'].get('admin_level')=='6' and q['tags'].get('name') in PR: c+=''.join(f'<path d="{pl(g)}" fill="none" stroke="#8d8677" stroke-width="1.8" stroke-dasharray="9 5"/>' for g in q['members'] if g.get('geometry') and g['type']=='way')
    vis=lambda L:[(X(lo),Y(la)) for la,lo in L if 48<X(lo)<1032 and 124<Y(la)<640]; IT=[]
    for k,n,co in(('logistica','maki-warehouse','#6b4a1f'),('fincimex','tem-money_hand','#1f6b52'),('bfi','maki-bank',AZ),('hoteles','maki-lodging',RJ)):
        L=vis(D[k].values() if k=='hoteles' else D[k])
        IT+=[[x,y,n,co,q] for (x,y),q in grupos(L,38)]
    FIJ=[(X(-82.3871)-5,Y(23.121)),(X(-82.384)+5,Y(23.1219)),(X(-82.3924),Y(23.1323)),(X(-82.3597),Y(23.1352)),(X(-82.3878),Y(23.1459))]; OR=[(a[0],a[1]) for a in IT]
    for _ in range(200):
        for a in IT:
            for b in [(o[0],o[1],o[4]) for o in IT if o is not a]+[(x,y,1) for x,y in FIJ]:
                dx,dy=a[0]-b[0],a[1]-b[1]; mx=48 if (b[2]>1 and dx>0) or (a[4]>1 and dx<0) else 34; u=max(abs(dx)/mx,abs(dy)/27)
                if u<1: a[1]+=(1.0 if dy>=0 else -1.0)
    print('desplazamiento máximo px',round(max(math.dist(o,(a[0],a[1])) for o,a in zip(OR,IT)),1),'hoteles',sum(a[4] for a in IT if a[2]=='maki-lodging'))
    for x,y,n,co,q in IT: c+=ico(n,min(max(x,64),1016),min(y,622),27,co)+(h4(T(x+17,y+9,q,25,co,'start',700),'#fff',4) if q>1 else '')
    s=mapa(V,124,640,c,(-82.44,-82.4,-82.36),(),23.12,1,900,618).replace('82.44°','82,44°').replace('82.4°','82,40°').replace('82.36°','82,36°')
    s+=mar(X(-82.425),Y(23.1475),'Estrecho de Florida')+mar(X(-82.3438),Y(23.1255),'Bahía',21)
    for nm,lo,la in(('Playa',-82.424,23.1185),('Plaza de la Revolución',-82.4045,23.1385),('Centro Habana',-82.3705,23.1385),('Cerro',-82.376,23.1105),('La Habana Vieja',-82.3515,23.1185)): s+=h4(T(X(lo),Y(la),nm,22,'#6b6455','middle',600),'#f1ede6')
    for a,b,lo,la,dx,dy,an in(('Palacio de la Revolución','Presidencia y Comité Central',-82.3871,23.121,-22,2,'end'),('Ministerio de las','Fuerzas Armadas',-82.384,23.1219,22,4,'start'),('Contraloría General','No supervisa a GAESA',-82.3924,23.1323,0,40,'middle'),('Capitolio','Asamblea Nacional',-82.3597,23.1352,-2,38,'middle'),('Embajada de','Estados Unidos',-82.3878,23.1459,-10,-46,'middle')):
        px,py=X(lo)+(5 if 'Min' in a else -5 if 'Pal' in a else 0),Y(la); s+=ico('tem-military' if 'Min' in a else 'maki-embassy' if 'Emb' in a else 'maki-town-hall',px,py,30,TI)+h4(T(px+dx,py+dy,a,23,TI,an,700)+T(px+dx,py+dy+25,b,21,TI,an),'#fff',5)
    for x,y,n,co,t_ in((64,704,'maki-lodging',RJ,'Hotel (con cantidad)'),(330,704,'maki-bank',AZ,'Banco'),(480,704,'tem-money_hand','#1f6b52','Oficina de remesas'),(740,704,'maki-warehouse','#6b4a1f','Almacén o logística'),(64,740,'maki-town-hall',TI,'Sede de gobierno'),(330,740,'tem-military',TI,'Mando militar'),(530,740,'maki-embassy',TI,'Embajada')): s+=ico(n,x,y-8,25,co)+T(x+22,y,t_,23)
    s+=ln(726,732,772,732,'#8d8677',2.4,'stroke-dasharray="9 5"')+T(786,740,'Límite municipal',23)
    return 'El centro del poder en La Habana','Hoteles e instalaciones vinculados a GAESA y sedes políticas en la zona central de la ciudad.',s
def circuito():
    X=lambda v:300+v*.073; s=ejex(X,(0,2000,4000,6000,8000,10000),160,560,mil)
    for y,a,L in((200,'Ingresos',((5391,RJ,'Servicios personales*'),(2377,'#cc8480','Otros servicios'),(1474,OC,'Bienes'))),(390,'Pagos',((8071,AZ,'Importación de bienes'),(847,'#8fb3cd','Servicios')))):
        x=0; s+=T(280,y+50,a,28,an='end',w=700)+T(280,y+82,mil(sum(q[0] for q in L)),25,GR,'end')
        for v,c,n in L: s+=rc(X(x),y,v*.073-3,100,c)+T(X(x)+(v*.073)/2,y+60,mil(v),27 if v>1000 else 22,'#fff' if c in(RJ,AZ) else TI,'middle',700); x+=v
    for x,y,c,n in((60,640,RJ,'Servicios personales, sobre todo misiones médicas'),(60,680,'#cc8480','Otros servicios exportados'),(60,720,OC,'Bienes exportados'),(720,640,AZ,'Bienes importados'),(720,680,'#8fb3cd','Servicios importados')): s+=rc(x,y-17,22,20,c)+T(x+34,y,n,24,TI)
    return 'Divisas por comercio exterior de Cuba, 2024','Millones de dólares. No incluye remesas, crédito ni inversión extranjera.',s.replace('personales*','personales')
def inversion():
    X=lambda v:330+v*13.4; s=ejex(X,(0,10,20,30,40,50),170,640,lambda v:f'{v} %')
    for i,(a,b,v,p,an) in enumerate((('Inmobiliario,','hoteles y restaurantes',37.4,47.6,2020),('Agricultura','',2.7,8.1,2014),('Salud y','asistencia social',2,None,0))):
        y=205+i*150; s+=(T(312,y+34,a,26,an='end')+T(312,y+66,b,26,an='end') if b else T(312,y+50,a,26,an='end'))+rc(X(0),y,v*13.4,84,RJ)
        if p: s+=ln(X(p),y-8,X(p),y+92,TI,5)+T(X(p)+12,y+(98 if i==0 else 53),f'{dec(p)} % en {an}',24,GR,'end' if i==0 and 0 else 'start') if i else ln(X(p),y-8,X(p),y+92,TI,5)+halo(T(1036,y+124,f'{dec(p)} % en {an}',24,GR,'end'))
        s+=T(X(v)-14,y+53,f'{dec(v)} %',30,'#fff','end',700) if v>9 else T(X(p)+190 if p else X(v)+14,y+53,f'{dec(v).replace(",0","")} %',30,RJ,'start',700) if not p else ''
        if p and v<9: s+=T(X(v)+6,y+51,f'{dec(v)} %',22,RJ,w=700)
    s+=rc(345,130,24,20,RJ)+T(380,148,'2024',25)+ln(478,126,478,154,TI,5)+T(492,148,'Año anterior disponible',25)
    return 'Destino de la inversión en Cuba, 2024','Porcentaje de la inversión total, rubros seleccionados.',s
def creditos():
    k=9.2; X=lambda v:400+v*k; s=ejex(X,(0,20,40,60),160,640,lambda v:mil(v*1000))
    s+=T(48,146,'A. Ayuda recibida',27,TI,w=700)
    for i,(a,b,v) in enumerate((('Unión Soviética','1960-1990, acumulado',65),('Venezuela','solo 2012',14))):
        y=170+i*92; s+=T(380,y+28,a,26,an='end')+T(380,y+58,b,23,GR,'end')+rc(400,y,v*k,62,AZ)+T(X(v)-14 if v>20 else X(v)+14,y+41,mil(v*1000),27,'#fff' if v>20 else TI,'end' if v>20 else 'start',700)
    s+=T(48,410,'B. Deuda condonada',27,TI,w=700)
    for i,(a,b,v,q,t_) in enumerate((('Rusia','2014',35.2,31.68,'31.680 de 35.200'),('Club de París','2015',11.1,8.5,'8.500 de 11.100'))):
        y=434+i*92; s+=T(380,y+28,a,26,an='end')+T(380,y+58,b,23,GR,'end')+rc(400,y,v*k,62,'#e3e3e3')+rc(400,y,q*k,62,RJ)+T(X(v)+14,y+41,t_,27,w=700)
    s+=rc(410,708,24,20,RJ)+T(444,726,'Condonado',24)+rc(610,708,24,20,'#e3e3e3')+T(644,726,'Deuda total negociada',24)
    return 'Financiamiento externo y deuda condonada','Millones de dólares corrientes. Períodos distintos: las barras no deben sumarse.',s
def carestia():
    X=lambda v:400+v*10; s=ejex(X,(0,20,40,60),150,600,lambda v:f'{v} %')
    for i,(a,b,v) in enumerate((('Cartón de 30 huevos','3.800 pesos',3800),('Botella de aceite','2.400 pesos',2400),('Libra de cerdo','2.200 pesos, noviembre',2200))):
        p=v/73.54; y=180+i*140; s+=T(380,y+34,a,27,an='end')+T(380,y+68,b,24,GR,'end')+rc(400,y,p*10,86,RJ)+T(X(p)+16,y+54,f'{p:.0f} %',32,w=700)
    return 'Precio de tres alimentos frente al salario medio','Porcentaje del salario estatal medio mensual (7.354 pesos, agosto de 2026).',s+T(48,700,'Huevos y aceite suman el 84 % del salario de un mes.',27,TI,w=600)
def barrios():
    pol={}
    for q in json.load(open('fuentes/v4/muni.json',encoding='utf8'))['elements']:
        nm=q['tags'].get('name')
        if q['tags'].get('admin_level')!='6' or nm not in PR: continue
        L=[LineString([(p['lon'],p['lat']) for p in g['geometry']]) for g in q['members'] if g.get('geometry') and g['type']=='way' and g.get('role')!='inner' and len(g['geometry'])>1]
        pol[nm]=max(polygonize(unary_union(L)),key=lambda g:g.area).simplify(.0008)
    assert len(pol)==15; a0,b0,a1,b1=unary_union(list(pol.values())).bounds; X,Y,k,_=vista(a0,a1,(b0+b1)/2,48,560,310)
    CL=[(10000,'#f4dcd8','7.500 a 10.000'),(15000,'#dfa49d','10.500 a 15.000'),(26250,'#c4625a','15.250 a 26.250'),(1e9,'#8f231f','40.000 a 75.000')]; col=lambda v:[c for t_,c,_ in CL if v<=t_][0]
    ab={n:i+1 for i,n in enumerate(sorted(PR,key=lambda n:-PR[n]))}; s=''
    for nm,g in pol.items(): s+='<path d="M'+'L'.join(f'{X(x):.1f},{Y(y):.1f}' for x,y in g.exterior.coords)+f'Z" fill="{col(PR[nm])}" stroke="#fff" stroke-width="2.5"/>'
    MIN=('Centro Habana','La Habana Vieja','Cerro','Diez de Octubre','Regla','Plaza de la Revolución'); C={n:polylabel(g,.001) for n,g in pol.items()}
    num=lambda n,x,y:T(x,y+9,ab[n],25,'#fff' if PR[n]>15000 else TI,'middle',700)
    s+=''.join(num(n,X(C[n].x),Y(C[n].y)) for n in pol if n not in MIN)
    u=unary_union([pol[n] for n in MIN]).bounds; F=1.95; ox,oy,ow,oh=330,468,235,175; mx,my=(X(u[0])+X(u[2]))/2,(Y(u[1])+Y(u[3]))/2; IX=lambda l:ox+ow/2+(X(l)-mx)*F; IY=lambda a:oy+oh/2+(Y(a)-my)*F
    s+=f'<clipPath id="i"><rect x="{ox}" y="{oy}" width="{ow}" height="{oh}"/></clipPath>'+rc(ox,oy,ow,oh,'#fff')+'<g clip-path="url(#i)">'+''.join('<path d="M'+'L'.join(f'{IX(x):.1f},{IY(y):.1f}' for x,y in g.exterior.coords)+f'Z" fill="{col(PR[nm])}" stroke="#fff" stroke-width="2.5"/>' for nm,g in pol.items())+'</g>'+''.join(num(n,IX(C[n].x),IY(C[n].y)) for n in MIN)
    rw,rh=ow/F,oh/F; s+=rc(mx-rw/2,my-rh/2,rw,rh,'none',f'stroke="{TI}" stroke-width="2"')+rc(ox,oy,ow,oh,'none',f'stroke="{TI}" stroke-width="2"')+ln(mx-rw/2,my+rh/2,ox,oy,'#7a7a7a',1.5)+ln(mx+rw/2,my+rh/2,ox+ow,oy,'#7a7a7a',1.5)
    s+=''.join(rc(60,560+i*34,30,24,c)+T(102,580+i*34,t_,23) for i,(_,c,t_) in enumerate(CL)); px=k/(6371*math.cos(math.radians(23.1)))*10; s+=ln(400,712,400+px,712,TI,4)+T(400+px/2,698,'10 km',23,TI,'middle')
    Q=lambda v:868+v/75000*150; s+=''.join(ln(Q(v),140,Q(v),690,'#8a8a8a' if v==0 else LI)+T(Q(v),720,'0' if v==0 else f'{v//1000} mil',22,GR,'middle') for v in(0,40000,75000))
    for i,(nm,v) in enumerate(sorted(PR.items(),key=lambda z:-z[1])): y=160+i*36.5; s+=T(600,y+8,i+1,22,GR,'middle',700)+T(856,y+8,{'Plaza de la Revolución':'Plaza (El Vedado)','San Miguel del Padrón':'San Miguel del P.'}.get(nm,nm),23,an='end')+ln(Q(0),y,Q(v),y,'#b5b5b5',3)+pt(Q(v),y,8.5,'#8f231f')
    return 'Precio de la vivienda en La Habana, 2026','Mediana del precio pedido por municipio, en dólares, noviembre.',s
def embargo():
    D=[('China',104,35,1279,275,-6,40,'middle',150),('España',-4,40,1068,186,16,34,'start',62),('Venezuela',-66,7,901,0,22,12,'start',0),('Canadá',-100,56,0,454,16,-14,'start',0),('Brasil',-50,-12,386,0,20,10,'start',0),('México',-102,23,309,52,-14,-16,'middle',14),('Rusia',45,57,298,0,20,8,'start',60)]
    V=vista(-126,126,16,48,1032,410,.4); X,Y=V[:2]; cx,cy=X(-79.5),Y(22)
    c=P(tierra(V,lambda c:c not in('USA','ATA'),-130,130,-48,68),TE)+P(tierra(V,lambda c:c=='USA',-130,-60,20,52),'#c9ccd0')
    for nm,lo,la,i,e,dx,dy,an,al in D:
        x,y=X(lo),Y(la); q=((x+cx)/2+(0 if al else 14),(min(y,cy)-al) if al else (y+cy)/2); c+=f'<path d="M{x:.0f},{y:.0f}Q{q[0]:.0f},{q[1]:.0f} {cx:.0f},{cy:.0f}" fill="none" stroke="{AZ}" stroke-opacity=".75" stroke-width="{(i+e)/110:.1f}" stroke-linecap="round"/>'
    s=mapa(V,124,672,c+P(tierra(V,CU,-86,-73,19,24) or dpol(unary_union([g for q,g in NE if CU(q)]),X,Y),RJ,f'stroke="{RJ}" stroke-width="3"'),(-120,-60,0,60,120),(-30,0,30,60),0,0,der=True)
    for nm,lo,la,i,e,dx,dy,an,al in D: s+=halo(T(X(lo)+dx,Y(la)+dy,f'{nm} {mil(i+e)}',24,TI,an,600))
    s+=halo(T(cx-14,cy+36,'Cuba',25,RJ,'end',700)+T(X(-100),Y(39),'EE. UU.',24,GR,'middle'))
    s+=''.join(ln(80,y,150,y,AZ,v/110,'stroke-opacity=".75"')+T(164,y+8,mil(v),23) for v,y in((1500,560),(750,600),(300,636)))+T(80,530,'Millones de dólares',23,TI,w=600)
    return 'Principales socios comerciales de Cuba, 2024','Suma de importaciones y exportaciones de bienes registradas con cada país.',s
def cerco():
    V=vista(-104,-56,20.4,48,1032,392); X,Y=V[:2]; B=(-108,-52,2,42); c=P(tierra(V,lambda c:c not in('USA','MEX','VEN') and not CU(c),*B),TE)+P(tierra(V,lambda c:c in('MEX','VEN'),*B),'#b9cfde')+P(tierra(V,lambda c:c=='USA',*B),'#e3b7b3')+P(tierra(V,CU,-86,-73,19,24),TI)
    s=mapa(V,124,660,c,(-95,-85,-75,-65),(10,15,20,25,30),20,500,790,170)
    for a,b in(((-67,10.4),(-75.6,18.9)),((-94.4,18.2),(-85.8,21.6))):
        x,y=X(b[0]),Y(b[1]); s+=ln(X(a[0]),Y(a[1]),x,y,AZ,5,'stroke-dasharray="14 9"')+ln(x-13,y-13,x+13,y+13,AZ,6)+ln(x+13,y-13,x-13,y+13,AZ,6)
    x=X(-80.3); s+=ln(x,Y(26),x,Y(24),RJ,9)+f'<path d="M{x-16:.0f},{Y(24)-3:.0f}h32l-16,24z" fill="{RJ}"/>'
    s+=T(X(-90),Y(30.9),'Estados Unidos',26,TI,'middle',600)+T(X(-101),Y(22.8),'México',26,TI,'middle',600)+T(X(-65.6),Y(8),'Venezuela',26,TI,'middle',600)+halo(T(X(-79.6),Y(20.1),'Cuba',28,TI,'end',700)+T(X(-78.4),Y(27.6),'231,7 millones de dólares',26,RJ,w=700)+T(X(-78.4),Y(26.2),'enero a agosto de 2026',24,GR))
    s+=ln(60,716,120,716,AZ,5,'stroke-dasharray="14 9"')+T(134,724,'Suministro interrumpido',24)+ln(480,716,540,716,RJ,9)+T(554,724,'Venta de combustible de Estados Unidos',24)
    return 'Abastecimiento de combustible a Cuba en 2026','Envíos interrumpidos y ventas estadounidenses. Trazado esquemático, no son rutas.',s
def recursos():
    V=isla(400); X,Y=V[:2]; s=mapa(V,124,660,P(tierra(V,CU,-86,-73,19,24),TE,'stroke="#b9b4a8" stroke-width="1.5"'),LO,LA,21.6,200,800,170)
    IC={'Zinc y plomo':'tem-pick_hammer','Níquel y cobalto':'tem-pick_hammer','Puerto de Mariel':'maki-harbor','Playas y cayos':'maki-lodging','Tabaco':'maki-farm','Bahía de Guantánamo':'tem-military'}
    for a,b,lo,la,dx,dy,an,c in(('Zinc y plomo','Trafigura, cerrada',-83.95,22.72,-58,-78,'start',OC),('Puerto de Mariel','GAESA',-82.75,23.0,28,-34,'start',RJ),('Playas y cayos','Hoteles de GAESA',-78.4,22.5,34,-22,'start',RJ),('Tabaco','Socio extranjero',-83.72,22.2,-14,46,'middle',OC),('Bahía de Guantánamo','Base de EE. UU.',-75.13,19.95,-10,54,'middle',AZ),('Níquel y cobalto','Sherritt, 50 %',-74.93,20.63,6,-62,'middle',OC)):
        px,py=X(lo),Y(la); s+=ico(IC[a],px,py,36,'#8a5c0a' if c==OC else c)+h4(T(px+dx,py+dy,a,25,TI,an,700)+T(px+dx,py+dy+27,b,23,GR,an),MAR)
    for x,c,n in((48,RJ,'Conglomerado militar'),(370,'#8a5c0a','Con participación extranjera'),(780,AZ,'Estados Unidos')): s+=rc(x,707,34,20,c)+T(x+46,726,n,24)
    return 'Recursos e instalaciones estratégicas en disputa','Localización aproximada, según quién los controla o participa en ellos.',s
def saqueos():
    X=lambda a:48+(a-1898)*(984/129); F=1032; h=32; s=rc(X(1995),128,F-X(1995),584,'#f3f1ec')
    s+=''.join(ln(X(a),128,X(a),712,'#ececec',1)+T(X(a),742,a,23,GR,'middle') for a in range(1900,2021,20))+ln(48,712,F,712,'#8a8a8a',1.5)
    def barra(a,b,y,c,d='',izq='',z=22,w=400):
        x0,x1=X(a),(F if b is None else X(b)); q=rc(x0,y,max(x1-x0,7),h,c)
        if d: q+=T(x0+12,y+23,d,z,'#fff',w=600)
        return q+(T(x0-12,y+23,izq,z,TI,'end',w) if izq else '')
    s+=T(48,158,'Desde afuera: Estados Unidos',28,AZ,w=700)
    s+=barra(1901,1934,176,AZ,'Enmienda Platt')+T(X(1934)+12,199,'1901-1934: derecho a intervenir en la isla',22,TI)
    s+=barra(1962,None,220,AZ,'Embargo total, desde 1962','1960: un memorando propone provocar hambre')
    s+=barra(1992,None,264,AZ,'Leyes de 1992 y 1996','El castigo alcanza a terceros países')
    s+=barra(2026,None,308,'#173f5f','','2026: cerco petrolero y 32 bombas sobre La Habana',22,700)
    s+=rc(48,356,984,92,'#1c1c1c')+T(66,394,'El pueblo cubano',28,'#fff',w=700)+T(66,426,'paga los dos saqueos',24,'#fff')
    for a,t_,x,an in((1959,'Triunfa la Revolución',X(1959),'middle'),(1986,'Menor desigualdad',X(1986),'middle'),(2021,'Protestas y presos',F-14,'end')): s+=T(x,392,a,25,'#fff',an,700)+T(x,424,t_,22,'#fff',an)
    s+=T(48,492,'Desde adentro: el poder sin control',28,RJ,w=700)
    s+=barra(1965,None,468,RJ,'Partido único, desde 1965')
    s+=barra(1995,None,512,RJ,'GAESA, desde 1995','Los militares administran hoteles, bancos y remesas')
    s+=barra(2008,2024,556,RJ,'','2008-2024: el gasto social cae de 42 % a 19,5 % del PIB')
    s+=barra(2024,2025,600,'#6f1b18','','2024: 37,4 % de la inversión a inmobiliario y hoteles, 2,7 % al campo',22,700)
    y=650
    for a,b,n,t_ in((1962,1995,'33 años','de embargo sin GAESA'),(1995,2027,'31 años','con los dos a la vez')):
        x0,x1=X(a)+3,min(X(b),F)-3; s+=ln(x0,y,x1,y,TI,2.5)+ln(x0,y-7,x0,y+7,TI,2.5)+ln(x1,y-7,x1,y+7,TI,2.5)+T((x0+x1)/2,y+29,n,27,TI,'middle',700)+T((x0+x1)/2,y+53,t_,22,TI,'middle')
    return 'Cuba entre dos saqueos, 1901-2026','Duración de cada mecanismo de presión o de control, a escala de tiempo.',s
def cercada():
    D=json.load(open('puntos-mapa.json',encoding='utf8')); V=vista(-86.4,-73.4,22.15,48,1032,394,.008); X,Y=V[:2]; tier=unary_union([g for c,g in NE if CU(c)]); B=(-90,-70,16,28)
    c=P(tierra(V,lambda c:c not in('USA',) and not CU(c),*B),TE)+P(tierra(V,lambda c:c=='USA',*B),'#b9cfde')+P(dpol(tier,X,Y),'#efd9d3','stroke="#a9807a" stroke-width="1.6"')
    s=mapa(V,124,664,c,(-86,-84,-82,-80,-78,-76,-74),(24,),21.6,200,810,166,der=True)
    s+=T(X(-81.15),156,'Florida',25,AZ,'middle',700)+mar(280,176,'Golfo de México')+mar(870,250,'Océano Atlántico')+mar(520,590,'Mar Caribe')
    a,b=(X(-81.8),Y(24.55)),(X(-82.2),Y(23.2)); s+=ln(*a,*b,AZ,2.5,'stroke-dasharray="3 6" stroke-linecap="round"')+h4(T((a[0]+b[0])/2+12,(a[1]+b[1])/2+4,'150 km',23,AZ,w=700),MAR)
    # petróleo cortado
    for x0,y0,x1,y1,tx,ty,an,l in((50,344,118,352,60,298,'start',('Petróleo','de México')),(760,662,748,606,728,626,'end',('Petróleo','de Venezuela'))):
        s+=ln(x0,y0,x1,y1,AZ,5,'stroke-dasharray="12 7"')+ln(x1-9,y1-9,x1+9,y1+9,AZ,5)+ln(x1+9,y1-9,x1-9,y1+9,AZ,5)+h4(T(tx,ty,l[0],23,AZ,an,700)+T(tx,ty+26,l[1],23,AZ,an,700),MAR)
    # conglomerado militar
    for nm,n,lo,la,tx,ty,an in(('Varadero',16,-81.2,23.16,-10,-25,'start'),('Cayo Santa María',18,-79.08,22.64,-12,-26,'start'),('Cayos Coco y Guillermo',9,-78.2,22.36,40,10,'start'),('Trinidad',3,-80.0,21.86,4,-24,'middle'),('Holguín',8,-75.75,20.95,8,-24,'middle'),('Baracoa',7,-74.55,20.36,10,-24,'middle'),('La Habana',30,-82.42,23.02,-4,-26,'end')):
        x,y=X(lo),Y(la); s+=ico('maki-lodging',x,y,31,RJ)+h4(T(x+19,y+10,n,26,RJ,'start',700),'#fff',4)+h4(T(x+tx-(10 if an=='start' else 0)+(16 if an=='start' else 0),y+ty,nm,22,TI,an),MAR)
    x,y=X(-75.13),Y(19.93); s+=ico('tem-military',x,y,32,AZ)+h4(T(x,y+44,'Base de Guantánamo',23,AZ,'middle',700),MAR)
    x,y=X(-81.1),Y(22.0); s+=ico('maki-ferry',x,y,32,AZ)+h4(T(x-6,y+50,'Bahía de Cochinos,',23,AZ,'start',700)+T(x-6,y+76,'1961',23,AZ,'start',700),MAR)
    # recuadro del puerto
    ox,oy,ow,oh=58,432,372,222; R=(-82.3665,-82.3215); k=ow/math.radians(R[1]-R[0]); la0=23.1432; IX=lambda l:ox+math.radians(l-R[0])*k; IY=lambda q:oy+oh/2-(m(q)-m(la0))*k
    E=[e for e in json.load(open('fuentes/prov/hab.json',encoding='utf8'))['elements'] if e.get('tags',{}).get('natural')=='coastline' and e.get('geometry')]; caja=box(-82.6,22.99,-82.1,23.22)
    cost=unary_union([LineString([(q['lon'],q['lat']) for q in e['geometry']]) for e in E]).intersection(caja); pz=[g for g in polygonize(unary_union([cost,caja.exterior])) if g.contains(Point(-82.387,23.1)) or g.contains(Point(-82.325,23.155))]; assert pz
    K=json.load(open('fuentes/prov/calles.json',encoding='utf8'))['elements']; vias=''.join('M'+'L'.join(f'{IX(q["lon"]):.1f},{IY(q["lat"]):.1f}' for q in e['geometry']) for e in K if e['tags'].get('highway') and e.get('geometry'))
    h=unary_union(pz); s+=ln(X(-82.38),Y(23.02)+14,ox+ow*.42,oy,TI,1.5)+f'<clipPath id="p"><rect x="{ox}" y="{oy}" width="{ow}" height="{oh}"/></clipPath>'+rc(ox,oy,ow,oh,'#dfe9ef')+f'<g clip-path="url(#p)">{P(dpol(h,IX,IY),"#f1ede6",chr(115)+"troke=\"#a9a498\" stroke-width=\"1.5\"")}<path d="{vias}" fill="none" stroke="#d3ccbf" stroke-width="2.2"/></g>'
    H=[(IX(lo),IY(la)) for la,lo in D['hoteles'].values() if ox+14<IX(lo)<ox+ow and oy<IY(la)<oy+oh]
    for (x,y),q in grupos(H,46): s+=ico('maki-lodging',x,y,27,RJ)+(h4(T(x+17,y+9,q,24,RJ,'start',700),'#fff',4) if q>1 else '')
    ax,ay=IX(-82.3333),IY(23.1458); s+=ico('maki-fire-station',ax,ay,36,AZ)+h4(T(ax+4,ay-50,'Astillero',23,AZ,'middle',700)+T(ax+4,ay-26,'bombardeado',23,AZ,'middle',700),'#fff',4)
    dm=min(math.hypot((la-23.1458)*111.2,(lo+82.3333)*111.2*math.cos(math.radians(23.14))) for la,lo in D['hoteles'].values()); print('km al hotel más cercano',round(dm,2),'hoteles en recuadro',len(H))
    s+=h4(T(ox+12,oy+oh-14,'Puerto de La Habana',23,TI,'start',700),'#fff',4)+rc(ox,oy,ow,oh,'none',f'stroke="{TI}" stroke-width="2"')
    s+=ln(48,712,1032,712,'#cfcfcf',1.2)+T(48,744,'Presión de Estados Unidos',25,AZ,w=700)+T(690,744,'Negocio de los militares',25,RJ,w=700)
    s+=ico('maki-ferry',64,776,30,AZ)+T(92,784,'Invasión de 1961',23)+ico('maki-fire-station',64,820,32,AZ)+T(92,828,'Bombardeo de 2026',23)
    s+=ico('tem-military',356,776,30,AZ)+T(386,784,'Base militar',23)+ln(336,820,362,820,AZ,5,'stroke-dasharray="10 6"')+ln(362,812,378,828,AZ,5)+ln(378,812,362,828,AZ,5)+T(390,828,'Petróleo cortado en 2026',23)
    s+=ico('maki-lodging',708,776,31,RJ)+T(727,786,'16',26,RJ,w=700)+T(768,784,'Cantidad de hoteles',23)+T(768,812,'militares en esa zona',23)
    return 'Cuba, cercada por fuera y saqueada por dentro','Ataques y cerco de Estados Unidos, y hoteles del conglomerado militar cubano.',s
FN=[cercada,socialismo,duenos1959,clases,social,empresas,habana,circuito,inversion,creditos,carestia,barrios,embargo,cerco,recursos]
def hace(f):
    H=852 if f is cercada else 760; i=FN.index(f)+1; t_,sub,s=f(); h=os.path.abspath(f'v8/_a_{f.__name__}.html')
    open(h,'w',encoding='utf8').write(f"<!doctype html><meta charset=utf-8><style>@import url('https://fonts.googleapis.com/css2?family=Newsreader:wght@400;600&family=Libre+Franklin:wght@400;600;700&family=Newsreader:ital,wght@1,400&family=Source+Sans+3:wght@400;600;700&display=swap');body{{margin:0;background:#fff}}</style><svg width={W} height={H} viewBox='0 0 {W} {H}' style='display:block'>{T(48,56,f'<tspan fill="{RJ}">Figura {i}.</tspan> {t_}',36,TI,w=600,f='N')}{T(48,97,sub,24,GR)}{s}</svg>".replace('Libre Franklin,Arial',"'Source Sans 3',Arial"))
    subprocess.run([r"C:\Program Files\Google\Chrome\Application\chrome.exe","--headless=new","--disable-gpu","--hide-scrollbars",f"--user-data-dir={os.environ['TEMP']}\\kpa{i%3}{i}","--force-device-scale-factor=1.5",f"--window-size={W},{H}","--virtual-time-budget=5000",f"--screenshot={h[:-5]}.png","file:///"+h.replace(chr(92),'/')],capture_output=True,timeout=50)
    Image.open(h[:-5]+'.png').convert('RGB').save(f'figuras-acad/{f.__name__}.jpg',quality=93)
if __name__=='__main__':
    L=[f for f in FN if not ARG or f.__name__ in ARG]
    with ThreadPoolExecutor(3) as x: list(x.map(hace,L))
    for q in range(0,len(L),4):
        o=Image.new('RGB',(1640,1156),'#888')
        for i,f in enumerate(L[q:q+4]): o.paste(Image.open(f'figuras-acad/{f.__name__}.jpg').resize((815,574),Image.LANCZOS),(i%2*825,i//2*582))
        o.save(f'v8/ac{q//4}.png')
