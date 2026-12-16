import math, random, os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','abrak')
BG='#0b0d12'; LINE='#7f9cc6'; MAT='#b08f5c'; LIGHT='#e3a462'; TXT='#e8ecf2'; MUTE='#9aa4b2'; HOT='#e07a5f'; WARM='#c9b27c'
W,H=800,500
def svg(body,w=W,h=H,title=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Helvetica, Arial, sans-serif">\n<title>{title}</title>\n<rect width="{w}" height="{h}" fill="{BG}"/>\n{body}\n</svg>\n'
def txt(x,y,s,size=15,fill=TXT,anchor='start',weight='normal'):
    a=f'x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}"'
    return f'<text {a} fill="{BG}" stroke="{BG}" stroke-width="5" stroke-linejoin="round">{s}</text><text {a} fill="{fill}">{s}</text>'
def poly(pts,stroke=LINE,fill='none',sw=1.6,op=1):
    p=' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
    return f'<polyline points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-opacity="{op}" stroke-linejoin="round" stroke-linecap="round"/>'
def polyg(pts,stroke=LINE,fill='none',sw=1.6,fop=1):
    p=' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
    return f'<polygon points="{p}" fill="{fill}" fill-opacity="{fop}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
def circ(x,y,r,stroke=LINE,fill='none',sw=1.6,op=1,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-opacity="{op}"{d}/>'
def line(x1,y1,x2,y2,stroke=LINE,sw=1.6,op=1,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" stroke-opacity="{op}"{d}/>'
def arrow(x1,y1,x2,y2,col=TXT,sw=2.2):
    a=math.atan2(y2-y1,x2-x1); L=11
    p1=(x2-L*math.cos(a-0.45),y2-L*math.sin(a-0.45)); p2=(x2-L*math.cos(a+0.45),y2-L*math.sin(a+0.45))
    return line(x1,y1,x2,y2,col,sw)+poly([p1,(x2,y2),p2],col,'none',sw)
def jit(x,y,amp,seed=7):
    k=(round(x*10),round(y*10)); r=random.Random(hash(k)^seed)
    return x+r.uniform(-amp,amp), y+r.uniform(-amp,amp)
def hexmesh(x0,y0,x1,y1,s,amp=0.0,warp=None,clip=None):
    out=[]; dy=s*1.5; w=s*math.sqrt(3)
    j=-1
    while j*dy<y1-y0+2*s:
        i=-1
        while i*w<x1-x0+2*w:
            cx=x0+i*w+(w/2 if j%2 else 0); cy=y0+j*dy
            pts=[]
            for k in range(6):
                t=math.radians(60*k-30); px,py=cx+s*math.cos(t),cy+s*math.sin(t)
                if amp: px,py=jit(px,py,amp)
                if warp: px,py=warp(px,py)
                pts.append((px,py))
            if clip is None or clip(cx,cy): out.append(pts)
            i+=1
        j+=1
    return out
def clipdef(id_,x,y,w,h): return f'<defs><clipPath id="{id_}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs>'
def rings_radii(R,k,sp,maxr):
    N=lambda r:(r-R+k*math.log((r-k)/(R-k)))/sp
    out=[];t=1;r=R
    while r<maxr:
        lo,hi=r,r+sp*1.5
        while N(hi)<t: hi+=sp
        for _ in range(40):
            m=(lo+hi)/2
            if N(m)<t: lo=m
            else: hi=m
        r=hi; out.append(r); t+=1
    return out
def polar_web(cx,cy,R,k,sp,maxr,twist=None,sw=1.6):
    b=[]; rr=[R]+rings_radii(R,k,sp,maxr)
    b.append(f'<g fill="none" stroke="{LINE}" stroke-width="{sw}">')
    for r in rr: b.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}"/>')
    for i in range(len(rr)-1):
        r0,r1=rr[i],rr[i+1]; n=max(8,round(2*math.pi*(r0+r1)/2/sp)); off=(i%2)*0.5
        for m in range(n):
            t=(m+off)/n*2*math.pi
            if twist:
                pts=[]
                for s in range(6):
                    r=r0+(r1-r0)*s/5; tt=t+twist(r); pts.append((cx+r*math.cos(tt),cy+r*math.sin(tt)))
                b.append(poly(pts,LINE,'none',sw))
            else:
                b.append(f'<line x1="{cx+r0*math.cos(t):.1f}" y1="{cy+r0*math.sin(t):.1f}" x2="{cx+r1*math.cos(t):.1f}" y2="{cy+r1*math.sin(t):.1f}"/>')
    b.append('</g>')
    return '\n'.join(b), rr
def knot(cx,cy,R,sign=1,col=MAT):
    b=[circ(cx,cy,R,MAT,MAT,2,1).replace('fill="'+MAT+'"',f'fill="{MAT}" fill-opacity="0.18"')]
    for j in range(1,5):
        r=R*j/5; b.append(circ(cx,cy,r,col,'none',1.3,0.9))
    for m in range(14):
        t0=m/14*2*math.pi; pts=[]
        for s in range(13):
            r=R*s/12; tt=t0+sign*2.2*(1-r/R)
            pts.append((cx+r*math.cos(tt),cy+r*math.sin(tt)))
        b.append(poly(pts,col,'none',1.3,0.9))
    return '\n'.join(b)
files={}
# 1 vakuum
cells=hexmesh(0,0,W,H,26,amp=6)
b=[clipdef('c',0,0,W,H),'<g clip-path="url(#c)">']+[polyg(p) for p in cells]+['</g>']
files['01-vakuum.svg']=svg('\n'.join(b),title='Anyagmentes tér (Vákuum II)')
# 2 test
cx,cy,R=400,250,62
web,rr=polar_web(cx,cy,R,0.55*R,30,520)
b=[clipdef('c',0,0,W,H),'<g clip-path="url(#c)">',web,'</g>',knot(cx,cy,R),
   txt(cx,cy+R+26,'anyag = a közeg sűrű, csavart csomója',14,WARM,'middle'),
   arrow(560,95,cx+R*1.45,cy-R*1.15,TXT,1.6),txt(560,70,'befelé egyre vékonyabb rétegek',14,TXT),
   txt(560,88,'(sugárirányban lapuló kvantumok)',13,MUTE)]
files['02-nyugvo-test.svg']=svg('\n'.join(b),title='Nyugalomban lévő test')
# 3 forgo
web,rr=polar_web(cx,cy,R,0.55*R,30,520,twist=lambda r:1.1*(R/r)**3)
b=[clipdef('c',0,0,W,H),'<g clip-path="url(#c)">',web,'</g>',knot(cx,cy,R),
   f'<path d="M {cx+28} {cy-22} A 36 36 0 1 1 {cx-30} {cy-20}" fill="none" stroke="{TXT}" stroke-width="2.4"/>',
   arrow(cx-22,cy-30,cx-31,cy-19,TXT,2.4),
   txt(30,40,'A csavarodás 1/r³ szerint gyengül: távolabb a háló szinte egyenes',14,TXT),
   txt(30,60,'(frame dragging, Lense–Thirring-precesszió)',13,MUTE)]
files['03-forgo-test.svg']=svg('\n'.join(b),title='Forgó test')
# 4 eses
bx,by,BR=-260,250,420
def warp4(x,y):
    d=math.hypot(x-bx,y-by); u=1-0.35*BR/max(d,BR)
    s=(d-BR)*u+BR if d>BR else d
    return bx+(x-bx)*s/d, by+(y-by)*s/d
cells=hexmesh(0,0,W,H,24,warp=warp4)
b=[clipdef('c',0,0,W,H),'<g clip-path="url(#c)">']
for p in cells:
    mx=sum(q[0] for q in p)/6; d=math.hypot(mx-bx,250-by)
    op=0.25+0.75*min(1,(d-BR)/400) if d>BR else 0.2
    b.append(polyg(p,LINE,'none',1.3).replace('stroke-width="1.3"',f'stroke-width="1.3" stroke-opacity="{op:.2f}"'))
b.append(circ(bx,by,BR,MAT,MAT,2).replace(f'fill="{MAT}"',f'fill="{MAT}" fill-opacity="0.25"'))
b.append('</g>')
sx,sy=520,250
for i in range(1,7):
    r=i*16; sh=-i*4.5
    b.append(f'<ellipse cx="{sx+sh:.1f}" cy="{sy}" rx="{r:.1f}" ry="{r:.1f}" fill="none" stroke="{LIGHT}" stroke-width="1.6" stroke-opacity="{1-i*0.12:.2f}"/>')
b.append(knot(sx,sy,12))
b.append(arrow(sx-30,sy+140,sx-150,sy+140,TXT,2.4))
b+= [txt(sx-90,sy+170,'a kő a lassabb ütemű oldal felé indul',14,TXT,'middle'),
     txt(150,40,'nagy test',15,WARM,'middle'),
     txt(150,60,'(összenyomott kvantumok, lassú gerjesztés-átadás)',13,MUTE,'middle'),
     txt(sx+40,sy-110,'a kő belső rezgése (mc²/h):',14,TXT),
     txt(sx+40,sy-92,'a test felőli oldalon sűrűbb, lassabb',13,MUTE),
     txt(30,480,'g = −(c²/2)·∇ ln u,  ütem ∝ √u  →  g = GM/r²',14,TXT)]
files['04-eses.svg']=svg('\n'.join(b),title='Miért esik a kő')
# 5 feny
cx,cy,R=420,300,55
web,rr=polar_web(cx,cy,R,0.55*R,28,600)
k=0.55*R
# ray: integrate refraction n=1/u
x,y,dx,dy=-10,185.0,1.0,0.0; pts=[(x,y)]; ds=1.5
for _ in range(1200):
    r=math.hypot(x-cx,y-cy); u=1-k/max(r,R); n=1/u
    dn=-(k/r**2)/u**2 if r>R else 0
    gx,gy=dn*(x-cx)/r,dn*(y-cy)/r; dot=gx*dx+gy*dy
    dx+=0.35*(gx-dot*dx)/n*ds; dy+=0.35*(gy-dot*dy)/n*ds; L=math.hypot(dx,dy); dx/=L; dy/=L
    x+=dx*ds; y+=dy*ds; pts.append((x,y))
    if x>W+10: break
b=[clipdef('c',0,0,W,H),'<g clip-path="url(#c)" opacity="0.85">',web,'</g>',knot(cx,cy,R),
   line(-10,185,W+10,185,MUTE,1.6,0.9,'7 6'),poly(pts,LIGHT,'none',3.2)]
for i in range(0,len(pts),70): b.append(circ(pts[i][0],pts[i][1],5,LIGHT,LIGHT))
b+=[txt(30,172,'tömeg nélkül',13,MUTE),txt(540,120,'a fény a sűrűbb kvantumok felé hajlik',14,LIGHT),
    txt(540,138,'és lassul (Nap szélén 1,751″)',13,MUTE),txt(30,480,'helyben mindig c: a vonalzó és az óra is ugyanannyit rövidül és lassul',13,MUTE)]
files['05-feny-elhajlas.svg']=svg('\n'.join(b),title='Fény egy test mellett')
# 6 gw
cx,cy=400,250
def warp6(x,y):
    dxx,dyy=x-cx,y-cy; r=math.hypot(dxx,dyy)
    if r<1: return x,y
    env=min(1,60/r)*22; ph=math.cos(r/38)
    return x+env*ph*dxx/r*abs(dxx/r)*0.0+env*ph*0.5*(dxx/max(r,1))*0 + env*ph*0.5*(1 if True else 0)*0 + env*ph*(dxx/r)*0, y
# simple +-polarization: displacement ux = +A x, uy = -A y with A(r)=h(r)cos(kr)
def warp6(x,y):
    dxx,dyy=x-cx,y-cy; r=math.hypot(dxx,dyy)+1e-6
    A=0.22*min(1,90/r)*math.cos(r/40)
    return x+A*dxx, y-A*dyy
b=[clipdef('c',0,0,W,H),'<g clip-path="url(#c)">']
step=25
for gx in range(-25,W+50,step):
    b.append(poly([warp6(gx,yy) for yy in range(-25,H+50,10)],LINE,'none',1.3))
for gy in range(-25,H+50,step):
    b.append(poly([warp6(xx,gy) for xx in range(-25,W+50,10)],LINE,'none',1.3))
b.append('</g>')
b.append(f'<rect x="{cx-48}" y="{cy-30}" width="96" height="60" fill="{BG}"/>')
b+= [circ(cx-22,cy,11,MAT,MAT),circ(cx+22,cy,11,MAT,MAT),
     f'<path d="M {cx-30} {cy-20} A 34 24 0 0 1 {cx+30} {cy-20}" fill="none" stroke="{TXT}" stroke-width="1.8"/>',
     arrow(cx+24,cy-23,cx+31,cy-18,TXT,1.8),
     txt(30,40,'Keringő pár: a hullám kifelé haladva a kvantumokat felváltva',14,TXT),
     txt(30,58,'vízszintesen nyújtja és függőlegesen lapítja, majd fordítva (+ polarizáció)',14,TXT),
     txt(30,480,'nincs minden irányban egyforma „lélegző” hullám: azt a mérések kizárják',13,MUTE)]
files['06-gravitacios-hullam.svg']=svg('\n'.join(b),title='Gravitációs hullám')
# 7 termo
b=[]
xs=[150,390,640]; ss=[60,110,170]; cols=[HOT,WARM,LINE]; labs=['meleg','átmeneti','hideg']
for x,s,c,l in zip(xs,ss,cols,labs):
    b.append(f'<rect x="{x-s/2}" y="{240-s/2}" width="{s}" height="{s}" rx="{s*0.15}" fill="{c}" fill-opacity="0.08" stroke="{c}" stroke-width="3"/>')
    b.append(txt(x,370,l,18,TXT,'middle'))
b+= [arrow(200,240,315,240),arrow(470,240,535,240),
     txt(400,60,'A kvantum a saját hőjét a növekedésére fordítja (adiabatikus folyamat)',15,TXT,'middle'),
     txt(400,420,'dU = −P·dV   →   T·ℓ = állandó   →   ℓ ∝ 1/T',17,TXT,'middle'),
     txt(400,450,'ugyanez a háttérsugárzás mért hűlése: T ∝ (1+z)',13,MUTE,'middle')]
files['07-termodinamika.svg']=svg('\n'.join(b),title='A tér termodinamikája')
# 8 tagulas
b=[clipdef('L',20,80,360,340),clipdef('Rr',420,80,360,340)]
b.append('<g clip-path="url(#L)">'+''.join(polyg(p,HOT,'none',1.1) for p in hexmesh(20,80,380,420,9))+'</g>')
isl=[(560,200,45),(680,330,32)]
def inisl(x,y): return any(math.hypot(x-a,y-b2)<r for a,b2,r in isl)
b.append('<g clip-path="url(#Rr)">'+''.join(polyg(p,LINE,'none',1.4) for p in hexmesh(420,80,780,420,26,clip=lambda x,y: not inisl(x,y)))+'</g>')
for a,b2,r in isl:
    b.append(f'<g><clipPath id="i{a}"><circle cx="{a}" cy="{b2}" r="{r}"/></clipPath><circle cx="{a}" cy="{b2}" r="{r}" fill="{BG}"/><g clip-path="url(#i{a})">'+''.join(polyg(p,MAT,'none',1.1) for p in hexmesh(a-r,b2-r,a+r,b2+r,9))+'</g>'+circ(a,b2,r,MAT,'none',2)+'</g>')
b+=[f'<rect x="20" y="80" width="360" height="340" fill="none" stroke="{MUTE}" stroke-width="1"/>',
    f'<rect x="420" y="80" width="360" height="340" fill="none" stroke="{MUTE}" stroke-width="1"/>',
    txt(200,60,'korai univerzum: kicsi, forró kvantumok',15,TXT,'middle'),
    txt(600,60,'később: ugyanannyi, de nagyobb kvantum',15,TXT,'middle'),
    txt(560,268,'fal',13,WARM,'middle'),txt(470,110,'üreg',13,LINE,'start'),
    txt(400,455,'Az anyag (falak) nem követi a növekedést: ott lassabb az óra, az üregekben gyorsabb.',14,TXT,'middle'),
    txt(400,478,'Két kor: a falakban kb. 13–15, a tér átlagában kb. 17–19 milliárd év.',13,MUTE,'middle')]
files['08-tagulas.svg']=svg('\n'.join(b),title='Kozmikus tágulás')
# 9 fekete lyuk
cx,cy,R=330,250,70
b=[]
rr=[R]; 
for i in range(1,26):
    rr.append(R+ (i**1.6)*2.2)
for r in rr: b.append(circ(cx,cy,r,LINE,'none',1.4,0.9))
b.append(circ(cx,cy,R,TXT,'#000',2.5))
pts=[]; x=cx+R+4
while x<790:
    d=x-cx; lam=8+ (d-R)*0.35; ph=sum(1 for _ in [0])
    pts.append(x); x+=1
wave=[]; phase=0; x=cx+R+4
while x<790:
    d=x-cx; lam=6+(d-R)**1.25*0.18; phase+=2*math.pi/lam; amp=6+ (d-R)*0.03
    wave.append((x,cy+amp*math.sin(phase))); x+=1
b.append(poly(wave,LIGHT,'none',2.4))
b+=[txt(cx,cy+5,'r = r<tspan baseline-shift="sub" font-size="10">s</tspan>',14,MUTE,'middle'),
    txt(30,40,'A kvantumok hagymahéjszerűen a felszínre lapulnak; a vastagságuk a nullához tart, de sosem nulla.',13,TXT),
    txt(30,60,'A fény kijut, de egyre jobban megnyúlik: ezért sötét, nem azért, mert elnyelődik.',13,TXT),
    txt(560,215,'egyre nagyobb hullámhossz',13,LIGHT),
    txt(30,480,'Ha van legkisebb kvantumméret: gravitációshullám-visszhang 0,04–0,5 s késéssel (csillagtömegű fekete lyuk).',13,MUTE)]
files['09-fekete-lyuk.svg']=svg('\n'.join(b),title='Fekete lyuk')
# 10 annihilacio
b=[knot(160,250,55,1),knot(330,250,55,-1),
   txt(160,340,'anyag (+ csavarodás)',14,TXT,'middle'),txt(330,340,'antianyag (− csavarodás)',14,TXT,'middle'),
   arrow(410,250,480,250)]
for i in range(1,9):
    b.append(circ(640,250,i*18,LIGHT,'none',2,1-i*0.1))
b+=[txt(640,430,'a csomók kioldják egymást: a tárolt',14,TXT,'middle'),txt(640,450,'deformációs energia (E = mc²) hullámként távozik',14,TXT,'middle'),
    txt(30,40,'A töltés a csavarodások száma: csak egész lehet, és bármely zárt felületen átmenő összege ugyanannyi (Gauss-törvény).',13,MUTE)]
files['10-annihilacio.svg']=svg('\n'.join(b),title='Anyag és antianyag')
# 11 jovo
isl=[(250,260,55),(560,200,40)]
def inisl(x,y): return any(math.hypot(x-a,y-b2)<r+20 for a,b2,r in isl)
b=[clipdef('c',0,0,W,H),'<g clip-path="url(#c)">']+[polyg(p,LINE,'none',1.4) for p in hexmesh(0,0,W,H,60,amp=10)]+['</g>']
for a,b2,r in isl:
    b.append(f'<circle cx="{a}" cy="{b2}" r="{r}" fill="{BG}"/><clipPath id="j{a}"><circle cx="{a}" cy="{b2}" r="{r}"/></clipPath><g clip-path="url(#j{a})">'+''.join(polyg(p,MAT,'none',1.1) for p in hexmesh(a-r,b2-r,a+r,b2+r,6))+'</g>'+circ(a,b2,r,MAT,'none',2))
# short wave blocked
wave=[(x,400+6*math.sin(x/3)) for x in range(320,420)]
b+= [poly(wave,LIGHT,'none',2),line(425,385,425,415,HOT,3),txt(440,405,'rövid hullám: nem fér el a kvantumok között',13,HOT)]
wave=[(x,450+12*math.sin(x/40)) for x in range(320,780)]
b+= [poly(wave,LINE,'none',2),txt(330,485,'a háttérsugárzás hullámhossza a kvantumokkal együtt nő: mindig terjed',13,MUTE)]
b+= [txt(30,40,'Távoli jövő: befagyott, belül működő anyag-szigetek egy hideg, óriási kvantumokból álló térben.',13,TXT),
     txt(30,60,'Sorban elnémul a gamma-, röntgen-, látható és rádiósugárzás. A fekete lyukak párolgása is leállhat.',13,MUTE)]
files['11-tavoli-jovo.svg']=svg('\n'.join(b),title='Távoli jövő')
# 12 fény és elektromágnesesség
def spinq(x,y,r,ang,col=LIGHT):
    return circ(x,y,r,LINE,'none',1.3)+line(x,y,x+r*math.cos(ang),y+r*math.sin(ang),col,2.2)+circ(x+r*math.cos(ang),y+r*math.sin(ang),2.2,col,col)
def turn(x,y,rad,col=LIGHT):
    a0,a1=math.radians(-210),math.radians(70)
    p=[(x+rad*math.cos(a0+(a1-a0)*i/24),y+rad*math.sin(a0+(a1-a0)*i/24)) for i in range(25)]
    hx,hy=p[-1]; t=a1; dx,dy=-math.sin(t),math.cos(t); L=5
    return poly(p,col,'none',1.7)+poly([(hx-L*dx-L*0.7*math.cos(t),hy-L*dy-L*0.7*math.sin(t)),(hx,hy),(hx-L*dx+L*0.7*math.cos(t),hy-L*dy+L*0.7*math.sin(t))],col,'none',1.7)
H12=620
b=[]
# A: nyírási hullám (keresztirányú, hézagmentes)
xs=[30+i*26 for i in range(14)]; ys=[95,125,155]
dsp=lambda x:10*math.sin(2*math.pi*(x-30)/180)
for y in ys: b.append(poly([(x,y+dsp(x)) for x in range(30,30+13*26+1,2)],LINE,'none',1.5))
for x in xs: b.append(line(x,ys[0]+dsp(x),x,ys[-1]+dsp(x),LINE,1.5))
b+=[arrow(300,190,370,190,MUTE,1.6),txt(30,55,'nyíródás → gravitációs hullám (spin-2)',15,TXT),txt(30,195,'a kvantumok alakja változik',13,MUTE)]
# B: forgási hullám
for i in range(11):
    x=438+i*31; a=-math.pi/2+1.0*math.sin(2*math.pi*i/7)
    b.append(spinq(x,125,13,a))
b+=[arrow(700,190,770,190,MUTE,1.6),txt(425,55,'elfordulás → fény (spin-1)',15,LIGHT),txt(425,195,'alakjuk marad, csak elfordulnak',13,MUTE)]
b.append(line(400,40,400,205,MUTE,1,0.5,'4 5'))
b.append(line(20,222,780,222,MUTE,1,0.5,'4 5'))
b.append(line(400,240,400,570,MUTE,1,0.5,'4 5'))
# C: elektromos tér
cx,cy=200,425
for m in range(12):
    t=2*math.pi*(m+0.5)/12
    b.append(line(cx+28*math.cos(t),cy+28*math.sin(t),cx+140*math.cos(t),cy+140*math.sin(t),LIGHT,1.2,0.45,'3 5'))
b.append(knot(cx,cy,22))
for rr,n,ph in [(62,6,0),(110,12,0.5)]:
    for m in range(n):
        t=2*math.pi*(m+ph)/n; x=cx+rr*math.cos(t); y=cy+rr*math.sin(t)
        b.append(circ(x,y,13,LINE,'none',1.3)); b.append(turn(x,y,7.5))
b+=[txt(30,255,'töltés körül: a kvantumok egyenletesen forognak',14,TXT),txt(30,274,'→ elektromos tér (E ∝ forgási sebesség)',13,LIGHT)]
# D: mágneses tér
cx,cy=600,425
for rr in (50,90,130):
    b.append(circ(cx,cy,rr,LIGHT,'none',1.6,0.8,'6 5'))
for gx in range(-4,5):
    for gy in range(-4,5):
        x=cx+gx*34+(17 if gy%2 else 0); y=cy+gy*30; r=math.hypot(x-cx,y-cy)
        if r<26 or r>128: continue
        b.append(spinq(x,y,11,-math.pi/2+2.4*(1-r/130)))
b+=[circ(cx,cy,13,MAT,MAT),circ(cx,cy,4,BG,BG),
    txt(425,255,'áram körül: az elfordulás helyről helyre változik',14,TXT),txt(425,274,'→ örvény = mágneses tér (B ∝ rot φ)',13,LIGHT)]
b.append(txt(400,600,'Forgásegység ħ  →  a fény adagokban jön: E = hf',14,MUTE,'middle'))
files['12-elektromagnesesseg.svg']=svg('\n'.join(b),h=H12,title='Fény és elektromágnesesség')
for n,c in files.items():
    open(os.path.join(OUT,n),'w').write(c)
print(len(files),'files')
