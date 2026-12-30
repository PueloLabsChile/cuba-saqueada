import sys,random; sys.path.insert(0,'v8'); from afiche import *
def hotelito(x,y,w,h,c,v): 
    n=3; f=int(h//13); return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'+''.join(f'<rect x="{x+w*(i+.5)/n-3.5:.1f}" y="{y+6+j*13}" width="7" height="8" fill="{v}"/>' for i in range(n) for j in range(f-0) if y+6+j*13+8<y+h-2)
def militar():
    s=f'<path d="M-60,900V560C-60,455 40,418 150,392L236,366H372L452,392C500,404 540,430 560,470L512,640C500,730 504,820 512,900Z" fill="{G}"/>'
    # brazo extendido
    s+=f'<path d="M470,398C590,410 660,452 760,470L840,476L838,560L742,566C640,566 560,590 512,656L480,600Z" fill="{G}"/><path d="M470,398C590,410 660,452 760,470" stroke="{N}" stroke-width="5" fill="none"/><path d="M742,566C640,566 560,590 512,652C500,730 504,820 512,900" stroke="{N}" stroke-width="6" fill="none"/>'
    s+=f'<path d="M800,464L852,468L850,570L798,572Z" fill="{O}"/>'+''.join(f'<path d="M{810+q*14},466V570" stroke="{N}" stroke-width="4"/>' for q in range(3))
    # mano abierta, palma arriba
    s+=f'<path d="M850,478C880,470 905,478 930,494C960,500 1010,496 1046,484C1064,480 1068,498 1050,506C1030,516 1010,522 990,524C1010,526 1030,526 1042,530C1050,540 1040,548 1022,548C990,552 950,566 915,568C890,570 868,566 850,562Z" fill="{P}" stroke="{N}" stroke-width="6" stroke-linejoin="round"/><path d="M930,494C915,470 908,452 922,440C938,436 944,458 956,478C966,490 962,500 948,504" fill="{P}" stroke="{N}" stroke-width="6" stroke-linejoin="round"/><path d="M990,524C970,528 955,528 940,526" stroke="{N}" stroke-width="5" fill="none"/>'
    # cuello y rostro vacío
    s+=f'<path d="M236,300H372V392L304,470L236,392Z" fill="{N}"/><path d="M236,372L304,470L262,512L196,384Z" fill="{G}" stroke="{N}" stroke-width="5"/><path d="M372,372L304,470L346,512L414,384Z" fill="{G}" stroke="{N}" stroke-width="5"/>'
    s+=f'<path d="M206,176C202,270 226,338 304,366C382,338 408,270 402,176Z" fill="{O}"/><path d="M304,176H402C408,270 382,338 304,366Z" fill="#b5771a"/>'
    # gorra
    s+=f'<path d="M150,96C170,30 250,14 316,16C400,20 470,46 474,92C474,116 440,136 410,142H200C172,136 146,122 150,96Z" fill="{G}"/><path d="M200,136H412V178H200Z" fill="{R}"/><path d="M190,174C240,162 370,162 430,176C452,196 462,214 458,222C400,196 250,192 176,214C174,200 180,184 190,174Z" fill="{N}"/>'+est(306,92,34,O)
    # charreteras y medallas-hotel
    s+=f'<path d="M66,430L196,386L206,414L78,466Z" fill="{O}"/>'+est(104,440,12,R,-20)+est(140,427,12,R,-20)+est(176,414,12,R,-20)
    for i,(w,h) in enumerate(((44,92),(44,118),(44,72))):
        x=336+i*52; s+=f'<path d="M{x},548h44v26h-44z" fill="{(R,O,R)[i]}"/><path d="M{x+15},548h14v26h-14z" fill="{P}"/>'+hotelito(x,578,w,h,O if i!=1 else P,N)
    s+=f'<path d="M304,512V900" stroke="{N}" stroke-width="5"/>'+''.join(f'<circle cx="284" cy="{y}" r="8" fill="{O}"/>' for y in(560,620,680))
    return s
def pluma(x,y,L,w,g,c): return f'<path transform="translate({x},{y}) rotate({g})" d="M0,{-w*.42}C{L*.4},{-w*.62} {L*.85},{-w*.5} {L},0C{L*.85},{w*.42} {L*.4},{w*.5} 0,{w*.42}Z" fill="{c}"/>'
def aguila():
    s=''
    # ala: tres filas de plumas en abanico
    ox,oy=1330,420
    for L,w,c,n,a0,a1 in((560,74,N,11,-104,8),(430,60,O,10,-100,4),(300,58,N,9,-104,4)):
        for i in range(n):
            g=a0+(a1-a0)*i/(n-1); s+=pluma(ox,oy,L*(.86+.14*math.sin(math.pi*i/(n-1))),w,g,c)+(f'<path transform="translate({ox},{oy}) rotate({g})" d="M{L*.45},0H{L*.88}" stroke="{P}" stroke-width="2.5"/>' if c==N else '')
    # cuerpo
    s+=f'<path d="M1165,330C1130,430 1150,560 1250,640C1340,700 1500,690 1640,640V380C1500,400 1400,330 1330,300Z" fill="{N}"/>'
    for j in range(4):
        for i in range(7-j%2): x=1215+i*62+(j%2)*31; y=470+j*44+i*5; s+=f'<path d="M{x},{y}q22,34 44,0" stroke="{P}" stroke-width="3.5" fill="none"/>'
    # cabeza
    s+=f'<path d="M1092,246C1100,170 1170,122 1256,130C1350,140 1400,214 1392,300C1388,352 1400,380 1424,418L1376,410L1384,452L1332,428L1326,476L1280,436L1258,480L1226,430L1190,462L1180,400C1168,370 1150,350 1120,342Z" fill="{P}" stroke="{N}" stroke-width="7" stroke-linejoin="round"/>'
    s+=''.join(f'<path d="{d}" stroke="{N}" stroke-width="4" fill="none" stroke-linecap="round"/>' for d in('M1250,170q50,8 78,48','M1276,232q42,18 56,62','M1262,300q34,22 44,62','M1216,340q24,20 30,54','M1330,300q14,30 22,60'))
    # pico abierto
    s+=f'<path d="M1150,204C1090,190 1026,206 984,254C966,276 962,310 972,336C990,312 1012,298 1040,296C1080,296 1120,300 1158,290C1176,262 1172,226 1150,204Z" fill="{O}" stroke="{N}" stroke-width="7" stroke-linejoin="round"/><path d="M1160,300C1120,316 1070,330 1026,362C1016,372 1022,384 1036,384C1084,384 1130,376 1168,352Z" fill="{O}" stroke="{N}" stroke-width="7" stroke-linejoin="round"/><path d="M1158,292C1120,302 1080,300 1052,300C1062,320 1070,326 1078,336C1110,322 1140,312 1162,302Z" fill="{R}"/><path d="M1060,232q22,-8 42,0" stroke="{N}" stroke-width="7" stroke-linecap="round"/>'
    # ojo
    s+=f'<path d="M1160,190L1252,214" stroke="{N}" stroke-width="13" stroke-linecap="round"/><circle cx="1208" cy="224" r="18" fill="{O}" stroke="{N}" stroke-width="6"/><circle cx="1202" cy="224" r="7" fill="{N}"/>'
    return s
def pedazos():
    # estrella roja rota: una punta en el pico, el resto en la mano
    def frag(x,y,k,g,pts): return f'<path transform="translate({x},{y}) rotate({g}) scale({k})" d="M'+'L'.join(f'{a},{b}' for a,b in pts)+f'Z" fill="{R}" stroke="{N}" stroke-width="{5/k:.1f}" stroke-linejoin="round"/>'
    pt=[(0,-60),(14,-19),(6,-6),(-5,-12),(-14,-19)]
    return frag(1040,336,1.0,-62,pt)+frag(968,430,1.15,14,[(-57,-18),(-14,-19),(0,-60),(14,-19),(24,-10),(6,2),(12,16),(0,24),(-36,48),(-23,8)])+frag(1022,404,.62,50,pt)+frag(1066,440,.42,120,pt)+frag(1006,370,.36,200,pt)
def persona(x,y,k,t,c,pl):
    r={0:'',1:'<circle cx="-16" cy="-176" r="11"/>',2:'<path d="M-30,-172C-20,-180 20,-180 34,-170L18,-176C16,-198 -16,-198 -18,-176Z"/>',3:'<path d="M-22,-160C-30,-190 22,-198 22,-160L24,-120H-26Z"/>',4:''}[t]
    s=f'<g transform="translate({x},{y}) scale({k})" fill="{c}"><ellipse cx="0" cy="-160" rx="17" ry="21"/>{r}<path d="M-8,-146H9L10,-132C32,-126 38,-108 38,-84L34,-20L36,160H-34L-32,-20L-38,-80C-40,-110 -32,-126 -10,-132Z"/><path d="M20,-116C36,-100 44,-84 48,-72L78,-78L80,-66L44,-52C28,-62 18,-80 12,-100Z"/></g>'
    a,b=x+92*k,y-76*k
    return s+(f'<ellipse cx="{a:.0f}" cy="{b:.0f}" rx="{27*k:.0f}" ry="{9*k:.0f}" fill="{P}" stroke="{N}" stroke-width="4"/><ellipse cx="{a:.0f}" cy="{b:.0f}" rx="{15*k:.0f}" ry="{4*k:.0f}" fill="none" stroke="{N}" stroke-width="2.5"/>' if pl else '')
def fila(W,y,k,paso,c=N):
    random.seed(11); s=''; x=30
    while x<W+40: q=k*random.choice((1,.93,1.05,.98,.7)); s+=persona(round(x),y+ (170*(k-q)),q,random.choice((0,1,2,3,0)),c,True); x+=paso
    return s
def rayos(cx,cy,n,L,c): return ''.join(f'<path d="M{cx},{cy}L{cx+L*math.cos(a):.0f},{cy+L*math.sin(a):.0f}L{cx+L*math.cos(a+math.pi/n):.0f},{cy+L*math.sin(a+math.pi/n):.0f}Z" fill="{c}"/>' for a in(2*math.pi*i/n+.09 for i in range(n)))
def escena(W,H):
    s=f'<rect width="{W}" height="{H}" fill="{P}"/>'+rayos(1010,400,22,1500,'#e6cd9b')
    s+=f'<circle cx="1230" cy="330" r="318" fill="{O}"/>'
    s+=f'<rect y="706" width="{W}" height="{H-706}" fill="{R}"/>'
    s+=aguila()+militar()+pedazos()
    s+=f'<path d="M0,706H{W}V{H}H0Z" fill="{R}"/>'
    for x,y,k,g in((655,772,1.15,200),(905,756,.95,192),(1160,784,1.3,186),(1395,758,1.0,178),(1570,790,1.15,172)): s+=jet(x,y,k,g,'#6f140b')
    s+=fila(W,918,.92,128)
    return s
def ig(W,H):
    # vertical 1080x960: se acerca a la mano y al águila
    return f'<g transform="translate(-300,0) scale(.98)">{escena(1600,980)}</g>'
if __name__=='__main__':
    W,H=1600,900
    im=foto('portada',f'<svg width={W} height={H} viewBox="0 0 {W} {H}" style="display:block">{FILT}<g filter="url(#ink)">{escena(W,H)}</g></svg>',W,H); im.resize((2000,1125),Image.LANCZOS).save('figuras-v8/portada.jpg',quality=88)
