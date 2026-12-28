# Альбом чертежей A3 и сборочный лист 1:10. python3 album.py ru|pl ФАЙЛ [big]
import sys,html,math
from geom import *
LNG=sys.argv[1];OUTP=sys.argv[2]
import time;DATE=os.environ.get('DATE') or time.strftime('%d.%m.%Y')
t=lambda r,p:r if LNG=='ru' else p
nm=lambda s:s if LNG=='ru' else NM[s]
nt=lambda s:s if LNG=='ru' else NT[s]
mt=lambda s:s if LNG=='ru' else MT[s]
tg=lambda s:s if LNG=='ru' else TG[s]
cb=lambda c:CB[c][0 if LNG=='ru' else 1]
fm=lambda x:f'{round(x,1):g}'.replace('.',',')
INK='#1d1d1f';BL='#1f5a70';RED='#b8321e';GR='#85858a';GN='#2f7a4f';OR='#d07a1c'
FILL={W0:'#f4f2ed',W3:'#e3eee6',BE:'#e2d5c2',OK_:'#c99a62',HW:'#ded9cf',HO:'#b98a55',W10:'#ebe8e0',GL:'#cfdade',ST:'#77736e'}
O=[];PAGES=[];TOC=[]
def ln(x,y,u,v,c=INK,sw=.25,da=''):O.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{u:.2f}" y2="{v:.2f}" stroke="{c}" stroke-width="{sw}"'+(f' stroke-dasharray="{da}"' if da else '')+'/>')
def rc(x,y,w,h,f='none',c=INK,sw=.25,da=''):O.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{f}" stroke="{c}" stroke-width="{sw}"'+(f' stroke-dasharray="{da}"' if da else '')+'/>')
def ci(x,y,r,f='none',c=INK,sw=.25,da=''):O.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{f}" stroke="{c}" stroke-width="{sw}"'+(f' stroke-dasharray="{da}"' if da else '')+'/>')
def tx(x,y,s,sz=3,c=INK,a='start',w=400,rot=0):
    O.append(f'<text transform="translate({x:.2f} {y:.2f})'+(f' rotate({rot})' if rot else '')+f'" font-size="{sz}" fill="{c}" text-anchor="{a}" font-weight="{w}">{html.escape(s)}</text>')
def tick(x,y,c):ln(x-.7,y+.7,x+.7,y-.7,c,.28)
def hd(xs,X,y,c=BL,sz=2.9,lab=None):
    for a in xs:tick(X(a),y,c)
    ln(X(xs[0]),y,X(xs[-1]),y,c,.18)
    for i,(a,b) in enumerate(zip(xs,xs[1:])):
        s=lab[i] if lab else fm(abs(b-a));w=abs(X(b)-X(a));tx((X(a)+X(b))/2,y-.8,s,min(sz,max(1.7,w/(.6*len(s)))),c,'middle')
def vd(ys,Y,x,c=BL,sz=2.9,lab=None):
    for a in ys:tick(x,Y(a),c)
    ln(x,Y(ys[0]),x,Y(ys[-1]),c,.18)
    for i,(a,b) in enumerate(zip(ys,ys[1:])):
        s=lab[i] if lab else fm(abs(b-a));w=abs(Y(b)-Y(a));tx(x-.8,(Y(a)+Y(b))/2,s,min(sz,max(1.7,w/(.6*len(s)))),c,'middle',400,-90)
def page(title,sub=''):
    PAGES.append((title,sub,''.join(O)));O.clear()
def render():
    r=[]
    for i,(a,b,body) in enumerate(PAGES):
        r.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 297" font-family="Inter"><rect width="420" height="297" fill="#fff"/><rect x="8" y="8" width="404" height="281" fill="none" stroke="{INK}" stroke-width=".35"/>'
          f'<text x="14" y="18" font-size="5.6" font-weight="700" fill="{INK}">{html.escape(a)}</text><text x="406" y="18" font-size="3" text-anchor="end" fill="{GR}">{html.escape(b)}</text>'
          f'<text x="406" y="286" font-size="2.7" text-anchor="end" fill="{GR}">{t("Лист","Arkusz")} {i+1}/{len(PAGES)} · {t("размеры в мм","wymiary w mm")} · {DATE}</text>{body}</svg>')
    return r
U=uniq()
# ================= общий вид
def elev(x0,y0,k,fronts):
    X=lambda a:x0+a*k;Y=lambda z:y0-z*k
    def b(p,f=None,c=INK,sw=.22,da=''):a=list(p.box());a[3]=min(a[3],3653.5 if 'Добор' in p.name else 9e9);a[5]=min(a[5],2540);rc(X(a[0]),Y(a[5]),(a[3]-a[0])*k,(a[5]-a[2])*k,f or FILL[p.mat],c,sw,da)
    isf=lambda p:p.mat in(BE,GL) and p.kind=='F'
    if fronts:
        for n in('Gola L','Gola C'):e=EQ[n];rc(X(e[0]),Y(e[5]),(e[3]-e[0])*k,(e[5]-e[2])*k,'#2b2b2d','none',0)
    for p in sorted(A,key=lambda p:p.box()[4]):
        if not fronts and isf(p) and p.cab!='Д':continue
        if fronts and not isf(p) and p.mat!=ST:continue
        b(p)
    for n,e in EQ.items():
        if fronts and not n.startswith('Духовка'):continue
        if n.startswith('Посудомойка, низ'):continue
        g=n.startswith('Gola');rc(X(e[0]),Y(e[5]),(e[3]-e[0])*k,(e[5]-e[2])*k,'#2b2b2d' if g else '#c9d2d6',INK,.2)
        if not g and(not fronts or n.startswith('Духовка')):
            lab={'Посуд':'SMV4HVX11E','Холод':t('Холодильник','Lodówka'),'Духов':t('Духовка','Piekarnik'),'Elica':'Elica Lane'}[n[:5]]
            tx((X(e[0])+X(e[3]))/2,(Y(e[2])+Y(e[5]))/2,lab,3,INK,'middle',600)
    ln(X(-60),Y(0),X(3715),Y(0),INK,.5);return X,Y
LOW=[('Т1',0,600),('Н1',600,1200),('Н2',1200,1400),('Н3',1400,2000),('Н4',2000,2800),('Н5',2800,3400),('Н6',3400,3600)]
UPR=[('В1',600,1400),('В2',1400,2000),('В3',2000,2800),('В4',2800,3400),('В5',3400,3600)]
for fr in(True,False):
    k=.078;X,Y=elev(34,238,k,fr)
    for c,a,b in LOW+UPR:
        z=(1000 if c=='Т1' else 300) if (c,a,b) in LOW else 1900
        if fr:
            if c=='Н5':z=175
            ci(X((a+b)/2),Y(z),4.4,'#fff',BL,.35);tx(X((a+b)/2),Y(z)+1.2,CB[c][2],3.3,BL,'middle',700)
    xs=[0,600,1200,1400,2000,2800,3400,3600,3655];hd(xs,X,246);hd([0,3655],X,253,lab=['3655'])
    hd([0,600,1400,2000,2800,3400,3600,3655],X,Y(2540)-5)
    vd([0,120,842,872,910],Y,28,lab=['120','722','30','38']);vd([910,1495],Y,28);vd([1495,2498],Y,28,lab=['1003']);vd([0,910],Y,21);vd([0,2540],Y,15,lab=['2540'])
    if not fr:vd([1510,2500],Y,X(3655)+9,lab=['990']);vd([120,872],Y,X(3655)+9,lab=['752'])
    x,y=336,40
    if fr:
        tx(x,y,t('Модули','Moduły'),4,INK,'start',700);y+=6
        for c,_,_ in LOW+UPR:tx(x,y,CB[c][2],3,BL,'start',700);tx(x+8,y,cb(c).replace('Bosch SMV4HVX11E ','').replace('Elica Lane IX/A/52, ','Elica '),2.9);y+=5
        y+=3
        for s,w in((t('Техника','Sprzęt'),700),('Bosch SMV4HVX11E, 815',400),('Elica Lane IX/A/52',400),(t('Холодильник, духовка, варочная,','Lodówka, piekarnik, płyta,'),400),(t('мойка: модели уточнить','zlew: modele do ustalenia'),400),('',0),(t('Глубина','Głębokość'),700),(t('Низ 572 + фасад 18','Dół 572 + front 18'),400),(t('Верх 321 + фасад 18','Góra 321 + front 18'),400),(t('Столешница 600','Blat 600'),400),('',0),(t('Ручки','Uchwyty'),700),(t('Низ: профиль Gola L и C','Dół: profil Gola L i C'),400),(t('Верх: фасад ниже дна на 15','Góra: front 15 poniżej wieńca'),400)):
            if s:tx(x,y,s,4 if w==700 else 2.9,INK,'start',w)
            y+=5.4 if s else 3
        page(t('Кухня 3655: общий вид с фасадами','Kuchnia 3655: widok z frontami'),t('Производственные чертежи','Rysunki produkcyjne'))
    else:
        for s,w in((t('Как читать чертежи','Jak czytać rysunki'),700),(t('Отверстия отмерены','Otwory wymiarowane'),400),(t('от готового края детали,','od gotowej krawędzi,'),400),(t('то есть вместе с кромкой.','czyli razem z okleiną.'),400),('',0),(t('Синие числа: расстояние','Liczby niebieskie: odległość'),400),(t('от нуля, не между','od zera, nie między'),400),(t('отверстиями.','otworami.'),400),('',0),(t('Зелёным: сверление в торец,','Na zielono: wiercenie w czoło,'),400),(t('по середине толщины.','w środku grubości.'),400),('',0),(t('Оранжевая линия: кромка.','Linia pomarańczowa: okleina.'),400),('',0),(t('Красный пунктир: вырез, который','Czerwona kreska: wycięcie do'),400),(t('сверяют с шаблоном техники.','sprawdzenia z szablonem.'),400)):
            if s:tx(x,y,s,4 if w==700 else 2.9,INK,'start',w)
            y+=5.4 if s else 3
        page(t('Кухня 3655: корпуса без фасадов','Kuchnia 3655: korpusy bez frontów'),t('Производственные чертежи','Rysunki produkcyjne'))
# ================= разрезы
def sect(cab,x,x0,y0,k,eq=(),inc=None,back=True):
    """вертикальный разрез, перед слева; H: расстояние от лица фасада вглубь"""
    X=lambda y:x0+(FY-y)*k;Y=lambda z:y0-z*k
    ps=[p for p in A if p.cab==cab or(inc and inc(p))]
    if back:
        for p in ps:
            if p.kind=='S' and p.side=='L' and ': бок' not in p.name:
                pts=outline(p);O.append('<path d="M'+' L'.join(f'{X(p.y-(a)):.2f} {Y(p.z+b):.2f}' for a,b,_ in pts)+f' Z" fill="#fbfaf7" stroke="{GR}" stroke-width=".2"/>')
    for n in eq:
        if n in EQ and not n.startswith('Gola'):
            e=EQ[n];rc(X(e[4]),Y(e[5]),(e[4]-e[1])*k,(e[5]-e[2])*k,'#d5dde0','none',0)
    for p in ps:
        if p.kind=='S':
            if ': бок' in p.name and p.side=='L':a=p.box();rc(X(a[4]),Y(a[5]),(a[4]-a[1])*k,(a[5]-a[2])*k,'none',GR,.18,'1 .7')
            continue
        a=p.box()
        if a[0]<x<a[3]:rc(X(a[4]),Y(a[5]),(a[4]-a[1])*k,(a[5]-a[2])*k,FILL[p.mat],INK,.25)
    for n in eq:
        if n.startswith('Gola'):
            e=EQ[n];u=(e[4]-e[1])*k;h=(e[5]-e[2])*k;a,b=X(e[4]),Y(e[5])
            O.append(f'<path d="M{a:.2f} {b+h:.2f} H{a+u:.2f} V{b:.2f}'+(f' H{a:.2f}' if n.endswith('C') else '')+f'" fill="none" stroke="#111" stroke-width=".7"/>')
    ln(X(FY)-4,Y(0),X(0)+4,Y(0),INK,.4) if cab[0]!='В' else None
    return X,Y
WT=lambda p:p.name=='Столешница'
k=.168;y0=222
X,Y=sect('Н1',900,36,y0,k,('Посудомойка SMV 815','Посудомойка, низ с нишей 100','Gola L'),lambda p:WT(p) or p.name=='Цоколь под посудомойкой')
tx(X(300),Y(990),t('Посудомойка SMV4HVX11E','Zmywarka SMV4HVX11E'),4,INK,'middle',700)
vd([0,120,842,872,910],Y,X(FY)-6);vd([0,815,872],Y,X(0)+8,lab=['815','57']);hd([FY,FY-100],X,Y(0)+6,lab=['100']);hd([FY,DB-100],X,Y(0)+20,lab=['118']);hd([FY,DB,0],X,Y(0)+13);tx(X(285),Y(400),'815',5,INK,'middle',700)
yy=Y(0)+27
for s in(t('Фасад 597 × 722: Bosch допускает 655–725.','Front 597 × 722: Bosch dopuszcza 655–725.'),t('Цоколь 120: допускается 90–160.','Cokół 120: dopuszczalne 90–160.'),t('Верх машины ниже профиля Gola на 6 мм.','Góra zmywarki 6 mm poniżej profilu Gola.'),t('Лицо цоколя на 100, низ машины на 118 от фасада.','Lico cokołu 100, dół zmywarki 118 od frontu.'),t('Цоколь у машины 10 мм, зазор до неё 8.','Cokół przy zmywarce 10 mm, luz 8.')):tx(22,yy,s,3.2);yy+=5
X,Y=sect('Н4',2400,168,y0,k,('Gola L','Gola C'),lambda p:WT(p) or p.name=='Цоколь длинный')
tx(X(300),Y(990),t('Ящики 800','Szuflady 800'),4,INK,'middle',700)
q=ftop-P;fh_=346;vd([0,120,120+fh_,150+fh_,842,872,910],Y,X(FY)-6);hd([FY,DB,0],X,Y(0)+13)
yy=Y(0)+22
for s in(t('Два фасада 346, между ними профиль Gola C.','Dwa fronty 346, między nimi profil Gola C.'),t('За верхним фасадом: приборы и скрытый ящик под ними.','Za górnym frontem: sztućce i ukryta szuflada pod nimi.'),t('Направляющие Müller 25395, 500 мм, 3 пары.','Prowadnice Müller 25395, 500 mm, 3 pary.')):tx(154,yy,s,3.2);yy+=5
X,Y=sect('Н5',3100,298,y0,k,('Духовка','Gola L'),lambda p:WT(p) or p.name=='Цоколь длинный')
tx(X(300),Y(990),t('Духовка и варочная','Piekarnik i płyta'),4,INK,'middle',700);tx(X(285),Y(430),t('ниша 600','wnęka 600'),4,INK,'middle',700)
vd([0,120,138,738,756,872,910],Y,X(FY)-6,lab=['120','18','600','18','116','38']);hd([FY,DB,0],X,Y(0)+13)
yy=Y(0)+22
for s in(t('Задней стенки нет: воздух для духовки.','Bez pleców: wentylacja piekarnika.'),t('Планка 101 над духовкой крепится к царге.','Listwa 101 nad piekarnikiem mocowana do trawersu.'),t('Под варочной до царги 116 + 38 столешницы.','Pod płytą do trawersu 116 + 38 blatu.')):tx(284,yy,s,3.2);yy+=5
page(t('Разрезы нижних шкафов','Przekroje szafek dolnych'),t('перед слева','przód z lewej'))
# ================= раскрой
rows={}
for c,(p,q) in U.items():rows.setdefault(p.mat,[]).append((c,p,q))
def edgetxt(p):
    if not p.edges:return '–'
    if len(set(p.edges))==4:return t('все 4','4 boki')
    d=t({'L':'лево','R':'право','B':'низ','T':'верх','F':'перед'},{'L':'lewa','R':'prawa','B':'dół','T':'góra','F':'przód'})
    return '+'.join(d[z] for z in p.edges)
def table_flow(title):
    cols=[14,148,282];ci_=0;y=28;W_=126
    def new():
        nonlocal ci_,y
        ci_+=1;y=28
        if ci_==3:page(title,t('чистовой размер = готовая деталь с кромкой; пила = без кромки','wymiar gotowy = z okleiną; cięcie = bez okleiny'));ci_=0
    def head(m,cont):
        nonlocal y
        x=cols[ci_];tx(x,y,mt(m)+(t(' (дальше)',' (cd.)') if cont else ''),3.4,INK,'start',700);y+=4.6
        for dx,s,a in((0,t('Код','Kod'),'start'),(12,t('Деталь','Element'),'start'),(58,t('Чистовой','Gotowy'),'start'),(78,t('Пила','Cięcie'),'start'),(103,t('шт','szt.'),'end'),(106,t('Кромка','Okleina'),'start')):tx(x+dx,y,s,2.2,GR,a)
        y+=.9;ln(x,y,x+W_,y,GR,.15);y+=3.1
    for m,r in rows.items():
        if y>245:new()
        head(m,False)
        for c,p,q in r:
            if y>276:new();head(m,True)
            x=cols[ci_];cw,ch=cutsize(p)
            n=nm(p.name);tx(x,y,c,2.5,BL,'start',700);tx(x+12,y,n,2.5 if len(n)<31 else 2.15);tx(x+58,y,f'{fm(p.w)} × {fm(p.h)}',2.5,INK,'start',600);tx(x+78,y,f'{fm(cw)} × {fm(ch)}',2.5);tx(x+103,y,str(q),2.5,INK,'end',600);e=edgetxt(p);tx(x+106,y,e,2.3);y+=3.75
        ar=sum(p.w*p.h*q for _,p,q in r)/1e6;tx(cols[ci_],y,t('Итого','Razem')+f' {fm(round(ar,2)) if ar<1 else fm(ar)} м²'.replace('м²','м²' if LNG=='ru' else 'm²')+f', {sum(q for *_,q in r)} '+t('шт','szt.'),2.5,GR);y+=8
    page(title,t('чистовой размер = готовая деталь с кромкой; пила = без кромки','wymiar gotowy = z okleiną; cięcie = bez okleiny'))
table_flow(t('Деталировка и раскрой','Lista elementów i rozkrój'))
# ================= фурнитура
allh=[(p,h) for p in A for h in p.ops if h[0]=='hole'];cnt=Counter(h[6] for _,h in allh)
cups=cnt['чашка петли']+6
em=Counter()
for p in A:
    for s in edgesides(p):em[p.mat]+=(p.h if s in'LR' else p.w)/1000
HWR=[(t('Петля накладная с доводчиком Müller Profi Line 23913','Zawias nakładany z cichym domykiem Müller Profi Line 23913'),cups-6),(t('Планка крестовая Müller H0, 118222','Prowadnik krzyżakowy Müller H0, 118222'),cups-6),(t('Петля для алюминиевой рамки Müller или Hettich, с планкой','Zawias do ramki aluminiowej Müller lub Hettich, z prowadnikiem'),6),
 (t('Направляющие шариковые Müller 500, доводчик, 25395, пара','Prowadnice kulkowe Müller 500, cichy domyk, 25395, para'),3),
 (t('Евровинт 7×50','Konfirmat 7×50'),cnt['евровинт 7×50']),(t('Эксцентрик Ø15 со штоком 34 (пенал)','Mimośród Ø15 z trzpieniem 34 (słupek)'),cnt['эксцентрик']),(t('Шкант 8×35 (пенал)','Kołek 8×35 (słupek)'),cnt['шкант']),
 (t('Полкодержатель Ø5','Podpórka półki Ø5'),cnt['полкодержатель']),(t('Ножка регулируемая 120','Nóżka regulowana 120'),24),(t('Навес верхнего шкафа, пара','Zawieszka szafki górnej, para'),5),
 (t('Профиль Gola L 3055, код 117890','Profil Gola L 3055, kod 117890'),1),(t('Профиль Gola C 800, код 117880','Profil Gola C 800, kod 117880'),1),(t('Крепёж Gola, код 122319: по длине профиля','Mocowania Gola, kod 122319: wg długości profilu'),''),
 (t('Карго 200 VIBO','Cargo 200 VIBO'),1),(t('Сушка для посуды 600','Ociekacz 600'),1),(t('Решётка вентиляции 484 × 60','Kratka wentylacyjna 484 × 60'),1)]
y=30;tx(14,y,t('Фурнитура','Okucia'),4,INK,'start',700);y+=6
for a,b in HWR:tx(14,y,a,3);tx(146,y,f'{b}' if b=='' else f'{b} '+t('шт','szt.'),3,INK,'end',600);ln(14,y+1.5,146,y+1.5,'#e2e2e4',.12);y+=5.3
y+=3;tx(14,y,t('Кромка, м (с запасом 10 %)','Okleina, m (z zapasem 10 %)'),4,INK,'start',700);y+=6
for m,v in em.items():
    if m==ST or m==GL:continue
    tx(14,y,mt(m)+(f' · {fm(EDGE[m])} мм' if LNG=='ru' else f' · {fm(EDGE[m])} mm'),3);tx(146,y,fm(math.ceil(v*1.1)),3,INK,'end',600);y+=5.3
# схемы присадки
def ptitle(x,y,s):tx(x,y,s,4,INK,'start',700)
ptitle(162,30,t('Петли: только Müller или Hettich','Zawiasy: tylko Müller lub Hettich'))
def hinge_d(x,y,name,cs,co,dp,plate):
    k=.62;tx(x,y,name,3.3,INK,'start',600);x0,y0=x+7,y+7
    rc(x0,y0,62*k,80*k,FILL[BE]);cx,cy=x0+22*k,y0+40*k;ci(cx,cy,17.5*k,'#fff',BL,.35)
    for s in(-1,1):ci(x0+(22+co)*k,cy+s*cs/2*k,1.0,'#fff',INK,.3)
    X=lambda a:x0+a*k;hd([0,22,22+co],X,y0+80*k+5,lab=['22',fm(co)]);Yv=lambda a:cy-a*k;vd([-cs/2,cs/2],Yv,x0-2.5,lab=[fm(cs)]);tx(cx,cy+1,'Ø35',3,BL,'middle',600)
    tx(x0+62*k+3,y0+6,t('чашка ','puszka ')+fm(dp),2.9);tx(x0+62*k+3,y0+11,t('саморезы Ø3, 10','wkręty Ø3, 10'),2.9);tx(x0+62*k+3,y0+16,plate,2.9)
hinge_d(162,37,'Müller 23913',45,9.5,12,t('планка H0','prowadnik H0'))
hinge_d(162,104,'Hettich Sensys 8645i',52,5.5,12.8,t('планка D0','prowadnik D0'))
x,y=162,176
for s in(t('Планка на боковине у обеих: Ø5, глубина 12,','Prowadnik na boku dla obu: Ø5, głębokość 12,'),t('37 от переднего края, шаг 32.','37 od przedniej krawędzi, rozstaw 32.'),t('Чертежи и основная папка DXF: Müller.','Rysunki i główny folder DXF: Müller.'),t('Для Hettich: отдельная папка с 14 фасадами,','Dla Hettich: osobny folder z 14 frontami,'),t('остальные детали те же. Blum не используется.','pozostałe elementy bez zmian. Bez Blum.')):tx(x,y,s,3);y+=5
y+=5;ptitle(x,y,t('Направляющие Müller 25395, 500 мм','Prowadnice Müller 25395, 500 mm'));y+=6
for s in(t('Боковина шкафа, от переда: 37, 101, 229, 293, 492.','Bok szafki, od przodu: 37, 101, 229, 293, 492.'),t('Бок ящика, от переда: 59,5; 251,5; 443,5.','Bok szuflady, od przodu: 59,5; 251,5; 443,5.'),t('Ø3 под саморез 4×16. Ширина ящика: проём минус 26.','Ø3 pod wkręt 4×16. Szerokość szuflady: światło minus 26.'),t('Скрытый ящик утоплен на 20, его отверстия сдвинуты.','Szuflada ukryta cofnięta o 20, otwory przesunięte.')):tx(x,y,s,3);y+=5
y+=5;ptitle(x,y,t('Соединения','Połączenia'));y+=6
for s in(t('Евровинт 7×50: Ø7 насквозь, в торец Ø5 × 35.','Konfirmat 7×50: Ø7 na wylot, w czoło Ø5 × 35.'),t('Дно ящиков 10 мм: снизу саморезы 4×30, шаг 150.','Dno szuflad 10 mm: od dołu wkręty 4×30, co 150.'),t('ЛХДФ: накладная, меньше корпуса на 2 с каждой стороны.','HDF: nakładany, mniejszy o 2 z każdej strony.')):tx(x,y,s,3);y+=5
x,y=294,30;ptitle(x,y,t('Подтвердить до раскроя','Potwierdzić przed cięciem'));y+=6
CONF=[(t('Ниша','Wnęka'),t('Ширина рулеткой на трёх высотах. Проект 3655, добор закрывает 3620–3675.','Szerokość na trzech wysokościach. Projekt 3655, blenda pokrywa 3620–3675.')),(t('Потолок','Sufit'),t('Высота в трёх местах. Проект 2540.','Wysokość w trzech miejscach. Projekt 2540.')),(t('Холодильник','Lodówka'),t('Модель. Ниша 1940 и стык дверей приняты условно.','Model. Wnęka 1940 i podział drzwi przyjęte wstępnie.')),(t('Духовка','Piekarnik'),t('Модель и схема ниши. Принято 564 × 600.','Model i schemat wnęki. Przyjęto 564 × 600.')),(t('Варочная и мойка','Płyta i zlew'),t('Вырезы в столешнице по шаблонам. Сейчас условные.','Wycięcia w blacie wg szablonów. Teraz orientacyjne.')),('Elica Lane',t('Ось трубы Ø160 и куда она выходит. Вырез дна 495 × 263.','Oś rury Ø160 i kierunek wyjścia. Wycięcie dna 495 × 263.')),(t('Посудомойка','Zmywarka'),t('Крепление фасада по бумажному шаблону Bosch. Цоколь: ход фасада при открывании проверить на машине.','Mocowanie frontu wg szablonu Bosch. Cokół: ruch frontu przy otwieraniu sprawdzić na zmywarce.')),(t('Карго','Cargo'),t('Отверстия по карте VIBO.','Otwory wg karty VIBO.')),('Gola',t('Пазы 24,5 × 51 и 25,5 × 70 сверить с купленным профилем.','Wycięcia 24,5 × 51 i 25,5 × 70 sprawdzić z kupionym profilem.')),(t('Кромка','Okleina'),t('Толщина: белая 0,8, бежевая 1,0. Другая меняет размер под пилу.','Grubość: biała 0,8, beżowa 1,0. Inna zmienia wymiar cięcia.')),(t('Витрина','Witryna'),t('Рамки 397 × 1003 делает изготовитель, под его петли.','Ramki 397 × 1003 u producenta, pod jego zawiasy.')),(t('Подсветка','Oświetlenie'),t('Пазы под ленту не заложены: нужен выбранный профиль.','Rowków LED nie ma: potrzebny wybrany profil.'))]
import textwrap
for a,b in CONF:
    tx(x,y,a,3.1,RED,'start',700);y+=4.2
    for l in textwrap.wrap(b,58):tx(x,y,l,2.9);y+=4.1
    y+=2.2
assert y<284,y
page(t('Фурнитура, присадка, что подтвердить','Okucia, wiercenie, do potwierdzenia'),t('схемы Müller: viyar.pl; Hettich: брошюра Sensys','schematy Müller: viyar.pl; Hettich: broszura Sensys'))
# ================= детали
PAL=['#1f5a70','#b8321e','#2f7a4f','#7a4a9a','#a86a10','#444']
def spread(v,g):
    v=sorted(v);p=list(v)
    for _ in range(200):
        ok=True
        for i in range(len(p)-1):
            d=g-(p[i+1]-p[i])
            if d>1e-3:p[i]-=d/2;p[i+1]+=d/2;ok=False
        if ok:break
    return list(zip(v,p))
def groups(p):
    H,E,C=prims(p);g=OrderedDict()
    for x,y,d,dep,tag,_ in H:g.setdefault((d,dep,tag),[]).append((x,y))
    e=OrderedDict()
    for s,v,d,dep,tag in E:e.setdefault((d,dep,tag),[]).append((s,v))
    return g,e,C
def scale(p):
    m=max(p.w,p.h);return 1/5 if m<=620 else 1/6 if m<=770 else 1/8 if m<=1100 else 1/10 if m<=1800 else 1/12.5
def legend(p):
    g,e,C=groups(p);L=[]
    for i,((d,dep,tag),v) in enumerate(g.items()):L.append((chr(65+i),PAL[i%6],f'{len(v)} × Ø{fm(d)} '+(t('насквозь','na wylot') if dep is None else t('глубина ','głęb. ')+fm(dep))+', '+tg(tag)))
    for (d,dep,tag),v in e.items():
        ss=sorted({s for s,_ in v});L.append(('',GN,f'{len(v)} × Ø{fm(d)} × {fm(dep)} '+t('в торец','w czoło')+', '+tg(tag)))
    for c in C:
        cf=c[-1];L.append(('',RED if cf else INK,(t('вырез ','wycięcie ')+(f'{fm(c[3]-c[1])} × {fm(c[4]-c[2])}'+(f', R{fm(c[5])}' if c[5] else '') if c[0]=='r' else f'Ø{fm(c[3])}'))+(t(', сверить с шаблоном',', sprawdzić z szablonem') if cf else '')))
    ns=[q for q in p.ops if q[0]=='notch']
    if ns:L.append(('',INK,t('пазы Gola, глубина × высота: ','wycięcia Gola, głębokość × wysokość: ')+' и '.join(f'{fm(q[3])} × {fm(q[4]-q[2])}' for q in ns).replace(' и ',t(' и ',' i '))+', R5'))
    if p.back:L.append(('',RED,t(f'вся тыльная сторона: снять {fm(p.back)}, остаётся {fm(p.t-p.back)}',f'cały tył: zebrać {fm(p.back)}, zostaje {fm(p.t-p.back)}')))
    if p.note:L.append(('',GR,nt(p.note)))
    return L
def dims(p):
    k=scale(p);g,e,C=groups(p);w=p.w*k;h=p.h*k
    lt=20;rt=13 if e else 5;W_=max(lt+w+rt,72);return k,W_,16+h+13+len(legend(p))*3.7+3
def draw(p,code,qty,x,y):
    k,W_,H_=dims(p);g,e,C=groups(p);w,h=p.w*k,p.h*k;x0=x+20;y0=y+16+h;X=lambda a:x0+a*k;Y=lambda b:y0-b*k
    tx(x,y+4,code,3.8,BL,'start',700);tx(x+len(code)*2.6+3,y+4,nm(p.name),3.4,INK,'start',600)
    tx(x,y+8.6,f'{fm(p.w)} × {fm(p.h)} × {fm(p.t)} · {qty} '+t('шт','szt.')+f' · 1:{fm(1/k)} · '+VN[view(p)[1]][0 if LNG=='ru' else 1],2.7,GR)
    pts=outline(p);d=f'M{X(pts[0][0]):.2f} {Y(pts[0][1]):.2f}'
    for i,(a,b,bu) in enumerate(pts):
        n=pts[(i+1)%len(pts)]
        if bu:r=5*k;d+=f' A{r:.2f} {r:.2f} 0 0 {0 if bu>0 else 1} {X(n[0]):.2f} {Y(n[1]):.2f}'
        else:d+=f' L{X(n[0]):.2f} {Y(n[1]):.2f}'
    O.append(f'<path d="{d} Z" fill="{FILL[p.mat]}" stroke="{INK}" stroke-width=".3"/>')
    for s in edgesides(p):
        o=.75;c={'L':(X(0)-o,Y(0),X(0)-o,Y(p.h)),'R':(X(p.w)+o,Y(0),X(p.w)+o,Y(p.h)),'B':(X(0),Y(0)+o,X(p.w),Y(0)+o),'T':(X(0),Y(p.h)-o,X(p.w),Y(p.h)-o)}[s];ln(*c,OR,.6)
    xs,ys=set(),set()
    for c in C:
        cl=RED if c[-1] else INK;da='1.6 .9' if c[-1] else ''
        if c[0]=='r':rc(X(c[1]),Y(c[4]),(c[3]-c[1])*k,(c[4]-c[2])*k,'#fff',cl,.35,da);xs|={c[1],c[3]};ys|={c[2],c[4]}
        else:ci(X(c[1]),Y(c[2]),c[3]/2*k,'#fff',cl,.35,da);ln(X(c[1])-2,Y(c[2]),X(c[1])+2,Y(c[2]),cl,.15);ln(X(c[1]),Y(c[2])-2,X(c[1]),Y(c[2])+2,cl,.15);xs.add(c[1]);ys.add(c[2])
    for i,((dd,dep,tag),v) in enumerate(g.items()):
        col=PAL[i%6]
        for a,b in v:
            r=max(dd*k/2,.55);ci(X(a),Y(b),r,'#fff' if dep is None or dd>14 else col,col,.28);right=X(a)+r+2.2<X(p.w)
            tx(X(a)+(r+.35 if right else -r-.35),Y(b)-.35,chr(65+i),2,col,'start' if right else 'end',600);xs.add(a);ys.add(b)
    for q in p.ops:
        if q[0]=='notch':
            ys|={q[2]}|({q[4]} if q[4]<p.h-.01 else set());xs.add(p.w-q[3] if view(p)[0] else q[3])
    er=set()
    for (dd,dep,tag),v in e.items():
        for s,b in v:
            a0,a1=(0,dep) if s=='L' else (p.w-dep,p.w);rc(X(a0),Y(b+dd/2),(a1-a0)*k,dd*k,'none',GN,.2,'.8 .5');er.add(b)
    # отметки от нуля
    zr=p.kind=='S' and view(p)[0]                      # ноль у переднего края справа
    if xs:
        V=lambda a:p.w-a if zr else a
        for a,q in spread([X(a) for a in xs],3.0):
            val=V((a-x0)/k);ln(a,y0+1.2,a,y0+2.2,BL,.13);ln(a,y0+2.2,q,y0+4,BL,.13);tx(q+.9,y0+4.6+len(fm(val))*1.45,fm(val),2.5,BL,'start',400,-90)
        tx((X(p.w)+1.5) if zr else (X(0)-1.5),y0+4.6,'0',2.5,BL,'start' if zr else 'end',700)
    if ys:
        for a,q in spread([Y(b) for b in ys],2.8):
            val=(y0-a)/k;ln(X(0)-1.2,a,X(0)-2.2,a,BL,.13);ln(X(0)-2.2,a,X(0)-4,q,BL,.13);tx(X(0)-4.5,q+.9,fm(val),2.5,BL,'end')
    if er:
        for a,q in spread([Y(b) for b in er],2.8):
            val=(y0-a)/k;ln(X(p.w)+1.2,a,X(p.w)+2.2,a,GN,.13);ln(X(p.w)+2.2,a,X(p.w)+4,q,GN,.13);tx(X(p.w)+4.5,q+.9,fm(val),2.5,GN)
    hd([0,p.w],X,Y(p.h)-2.4,INK,2.9);vd([0,p.h],Y,X(0)-14.5,INK,2.9)
    yy=y0+15.5
    for l,c,s in legend(p):
        if l:tx(x,yy,l,2.8,c,'start',700)
        tx(x+(4 if l else 0),yy,s,2.7,c);yy+=3.7

# ================= один сборочный лист A1, 1:10
def big():
    k=.1
    def lab(x,y,c,sz=3):
        w=len(c)*sz*.62+1.2;rc(x-w/2,y-sz*.95,w,sz*1.25,'#ffffffd9','none',0);tx(x,y,c,sz,BL,'middle',700)
    # спереди с фасадами
    X,Y=elev(40,330,k,True)
    for c,(p,q) in U.items():
        for a in A:
            if LAT(a)==c and a.kind=='F' and(a.mat in(BE,GL)) :
                b=a.box();lab((X(b[0])+X(min(b[3],3655)))/2,(Y(b[2])+Y(min(b[5],2540)))/2+.8,c)
    hd([0,600,1200,1400,2000,2800,3400,3600,3655],X,338);hd([0,3655],X,346);hd([0,600,1400,2000,2800,3400,3600,3655],X,Y(2540)-6)
    vd([0,120,842,872,910,1495,2498,2540],Y,32,lab=['120','722','30','38','585','1003','42']);vd([0,2540],Y,23)
    tx(40,62,t('Вид спереди, с фасадами','Widok z przodu, z frontami'),5,INK,'start',700)
    # без фасадов
    X,Y=elev(446,330,k,False)
    for a in sorted(A,key=lambda p:p.box()[4]):
        if a.cab=='Д' or(a.mat in(BE,GL) and a.kind=='F') or a.name.startswith('Задняя') or ': ' in a.name:continue
        b=a.box();cx=(X(b[0])+X(b[3]))/2;cy=(Y(b[2])+Y(b[5]))/2
        if a.kind=='S':
            n=LAT(a).split('-')[1];z0=Y(b[2]+(b[5]-b[2])*(.18 if a.side=='L' else .1));tx(cx+.6,z0,LAT(a),1.75,BL,'middle',700,-90)
        elif a.kind=='H':tx(X(b[0])+1,Y(b[5])-.5,LAT(a),1.8,BL,'start',700)
        else:lab(cx,cy+.7,LAT(a),2.2)
    hd([0,18,582,600,1200,1218,1382,1400,1418,1982,2000,2018,2782,2800,2818,3382,3400,3418,3582,3600,3655],X,338,sz=2.4);hd([0,3655],X,346)
    hd([600,618,1382,1400,1418,1982,2000,2018,2782,2800,2818,3382,3400,3418,3582,3600],X,Y(2540)-6,sz=2.4)
    R=X(3655)+8;vd([0,120,872,910,1510,2500,2540],Y,R);vd([1510,1840,2165,2500],Y,R+8,lab=['330','325','335']);vd([120,738,756,872],Y,R+8)
    tx(446,62,t('Корпуса без фасадов, с номерами деталей','Korpusy bez frontów, z numerami elementów'),5,INK,'start',700)
    # план низа
    x0,y0=40,490;X=lambda a:x0+a*k;Yp=lambda y:y0-60+y*k        # стена сверху
    for a in sorted(A,key=lambda p:p.box()[2]):
        b=a.box()
        if b[2]>900 and a.cab!='Т1' or a.name.startswith('Планка пот') or a.cab=='Д' and a.name not in('Столешница',):continue
        if a.cab=='Т1' and b[2]>1000:continue
        rc(X(b[0]),Yp(b[1]),(b[3]-b[0])*k,(b[4]-b[1])*k,'none' if a.name=='Столешница' else FILL[a.mat],INK if a.name!='Столешница' else RED,.18 if a.name!='Столешница' else .35,'' if a.name!='Столешница' else '2 1')
    w=next(a for a in A if a.name=='Столешница')
    for q in w.ops:
        rc(X(600+q[1]),Yp(600-q[4]),(q[3]-q[1])*k,(q[4]-q[2])*k,'none',RED,.35,'2 1')
        tx(X(600+(q[1]+q[3])/2),Yp(300)+1,t('мойка','zlew') if q[1]<1500 else t('варочная','płyta'),3,RED,'middle',600)
    ln(X(-40),Yp(0),X(3700),Yp(0),INK,.8)
    hd([0,600,1200,1400,2000,2800,3400,3600,3655],X,Yp(600)+9);vd([0,572,590],lambda v:Yp(v),32,lab=['572','18']);vd([0,600],lambda v:Yp(v),X(3655)+9)
    tx(40,Yp(0)-7,t('План нижнего ряда, столешница красным пунктиром','Rzut dolnego rzędu, blat czerwoną linią'),5,INK,'start',700)
    # разрезы целиком: низ + верх
    def full(low,upx,upc,x,x0,ttl,eq,extra):
        def inc(p):return p.name=='Столешница' or p.cab==upc or p.name==extra
        X,Y=sect(low,x,x0,330,k,eq,None,True)
        sect(upc,upx,x0,330,k,('Elica Lane 52',) if upc=='В4' else (),None,True)
        for p in A:
            if p.name in('Столешница',extra):b=p.box();rc(X(b[4]),Y(b[5]),(b[4]-b[1])*k,(b[5]-b[2])*k,FILL[p.mat],INK,.25)
        vd([0,120,872,910,1510,2500],Y,X(FY)-7,sz=2.6);hd([FY,0],X,Y(0)+6);hd([FU,0],X,Y(2500)-3,sz=2.6);tx(X(300),Y(2500)-13,ttl,5,INK,'middle',700)
    full('Н4',2403,'В3',2400,908,t('Ящики и витрина','Szuflady i witryna'),('Gola L','Gola C'),'Цоколь длинный')
    full('Н5',3103,'В4',3100,1008,t('Духовка и вытяжка','Piekarnik i okap'),('Духовка','Gola L'),'Цоколь длинный')
    full('Н1',1003,'В1',900,1108,t('Посудомойка','Zmywarka'),('Посудомойка SMV 815','Посудомойка, низ с нишей 100','Gola L'),'Цоколь под посудомойкой')
    x9=446;y=432
    for s,w in((t('Основное','Podstawowe'),700),(t('Кухня 3655 × 2540, столешница 910, до верхних 600.','Kuchnia 3655 × 2540, blat 910, do górnych 600.'),400),(t('Бело-бежевая ЛДСП 18, низ под мойкой влагостойкий.','Płyta 18 biała i beżowa, szafka zlewu wilgocioodporna.'),400),(t('Петли и направляющие Müller или Hettich. Профиль Gola 117890 и 117880.','Okucia Müller lub Hettich. Profil Gola 117890 i 117880.'),400),(t('Номера деталей как в альбоме, списке и файлах DXF.','Numery elementów jak w albumie, liście i plikach DXF.'),400),(t('До раскроя подтвердить нишу, потолок и модели техники: лист 5 альбома.','Przed cięciem potwierdzić wnękę, sufit i modele sprzętu: arkusz 5 albumu.'),400)):
        tx(x9,y,s,6 if w==700 else 4.4,INK if 'лист 5' not in s and 'arkusz 5' not in s else RED,'start',w);y+=10 if w==700 else 8
    body=''.join(O);O.clear()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1189 594" font-family="Inter"><rect width="1189" height="594" fill="#fff"/><rect x="10" y="10" width="1169" height="574" fill="none" stroke="{INK}" stroke-width=".6"/>'
      f'<text x="40" y="36" font-size="10" font-weight="700" fill="{INK}">{t("Кухня 3655. Сборочный чертёж","Kuchnia 3655. Rysunek złożeniowy")}</text><text x="1168" y="34" font-size="4" text-anchor="end" fill="{GR}">{t(f"масштаб 1:10 · мм · {DATE}",f"skala 1:10 · mm · {DATE}")}</text>{body}</svg>')
if len(sys.argv)>3:
    open(OUTP+'.html','w').write('<!doctype html><meta charset=utf-8><style>@page{size:1189mm 594mm;margin:0}*{margin:0}svg{display:block;width:1189mm;height:593.8mm}</style>'+big());print(OUTP);sys.exit()
CABS=['Т1','Н1','Н2','Н3','Н4','Н5','Н6','В1','В2','В3','В4','В5','Д']
def assembly(cab):
    ps=[p for p in A if p.cab==cab];ttl=f'{CB[cab][2]} · {cb(cab)}'
    if cab in('Н1','Д'):return
    bs=[p.box() for p in ps];x0=min(b[0] for b in bs);x1=max(b[3] for b in bs);z0=min(b[2] for b in bs);z1=max(b[5] for b in bs)
    dp=max(b[4] for b in bs)-min(b[1] for b in bs);kk=min(200/(z1-z0),.2,170/(x1-x0+dp));W_=round(x1-x0+.0)
    cx=34;y0=246;X=lambda a:cx+(a-xa)*kk;xa=min(b[0] for b,p in zip(bs,ps) if p.kind=='S');xb=max(b[3] for b,p in zip(bs,ps) if p.kind=='S');Y=lambda z:y0-(z-z0)*kk
    for p in sorted(ps,key=lambda p:p.box()[4]):
        if p.mat in(BE,GL) and p.kind=='F':continue
        a=p.box();rc(X(a[0]),Y(a[5]),(a[3]-a[0])*kk,(a[5]-a[2])*kk,FILL[p.mat],INK,.22)
    for p in ps:
        if p.mat in(BE,GL) and p.kind=='F':a=p.box();rc(X(a[0]),Y(a[5]),(a[3]-a[0])*kk,(a[5]-a[2])*kk,'none',RED,.22,'1.4 .9')
    sd=next(p for p in ps if p.kind=='S');sb=sd.box()
    hor=sorted({round(v,1) for p in ps if p.kind=='H' and ': ' not in p.name for v in(p.box()[2],p.box()[5])}|{sb[2],sb[5]})
    vd(hor,Y,X(xa)-6);vd([sb[2],sb[5]],Y,X(xa)-13);hd([xa,xa+18,xb-18,xb],X,y0+10);hd([xa,xb],X,y0+17)
    tx((X(xa)+X(xb))/2,Y(z1)-5,t('Спереди, фасады пунктиром','Z przodu, fronty linią przerywaną'),3.2,INK,'middle',600)
    # разрез
    f=max(p.y for p in ps);sx=cx+(xb-xa)*kk+38;XX=lambda y:sx+(f-y)*kk;xm=(xa+xb)/2+3
    pts=outline(ps[0]);s0=ps[0]
    O.append('<path d="M'+' L'.join(f'{XX(s0.y-a):.2f} {Y(s0.z+b):.2f}' for a,b,_ in pts)+f' Z" fill="#fbfaf7" stroke="{GR}" stroke-width=".22"/>')
    for n,e in EQ.items():
        if e[0]>=xa-1 and e[3]<=xb+1 and e[2]>=z0-1 and e[5]<=z1+1 and not n.startswith('Gola'):
            rc(XX(e[4]),Y(e[5]),(e[4]-e[1])*kk,(e[5]-e[2])*kk,'#d5dde0','none',0);tx(XX((e[4]+e[1])/2),Y((e[2]+e[5])/2),{'Холод':t('ниша 1940','wnęka 1940'),'Духов':t('ниша 600','wnęka 600'),'Elica':'Elica'}.get(n[:5],''),2.9,INK,'middle',600)
    for p in ps:
        a=p.box()
        if p.kind!='S' and a[0]<xm<a[3]:rc(XX(a[4]),Y(a[5]),(a[4]-a[1])*kk,(a[5]-a[2])*kk,FILL[p.mat],INK,.22)
        elif ': бок' in p.name and p.side=='L':rc(XX(a[4]),Y(a[5]),(a[4]-a[1])*kk,(a[5]-a[2])*kk,'none',GR,.18,'1 .7')
    bk=min(b[1] for b in bs);hd([f,sb[4],bk],XX,y0+10);hd([f,bk],XX,y0+17);vd([z0,z1],Y,XX(bk)+9)
    tx((XX(f)+XX(bk))/2,Y(z1)-5,t('Разрез, перед слева','Przekrój, przód z lewej'),3.2,INK,'middle',600)
    # таблица
    x=278;y=34;tx(x,y,t('Детали','Elementy'),4,INK,'start',700);y+=5
    wd=406-x;c2=wd-58;c3=wd-19;tx(x+13,y,t('Деталь','Element'),2.3,GR);tx(x+c2,y,t('Чистовой размер','Wymiar gotowy'),2.3,GR);tx(x+c3,y,t('шт','szt.'),2.3,GR,'end');tx(x+wd,y,t('Чертёж','Rysunek'),2.3,GR,'end');y+=4.4
    mats=OrderedDict()
    for c,(p,q) in U.items():
        if p.cab==cab:mats.setdefault(p.mat,[]).append((c,p,q))
    for m,r in mats.items():
        tx(x,y,mt(m),2.7,INK,'start',700);y+=4.2
        for c,p,q in r:
            n=nm(p.name);tx(x,y,c,2.7,BL,'start',700);tx(x+13,y,n,2.7 if len(n)<27 else 2.35);tx(x+c2,y,f'{fm(p.w)} × {fm(p.h)} × {fm(p.t)}',2.7,INK,'start',600);tx(x+c3,y,str(q),2.7,INK,'end',600);tx(x+wd,y,t('да','tak') if p.ops else t('без присадки','bez otworów'),2.4,INK if p.ops else GR,'end');y+=4.2
            if p.note and not p.ops:
                for l in textwrap.wrap(nt(p.note),62):tx(x+13,y,l,2.3,GR);y+=3.4
        y+=1.8
    assert y<278,(cab,y)
    page(ttl,t('сборка','złożenie'))
def parts(cabs,ttl):
    B=[(c,p,q) for c,(p,q) in U.items() if p.cab in cabs and(p.ops or p.back)]
    B.sort(key=lambda b:-dims(b[1])[2]);n=0
    pend=B[:]
    while pend:
        x,y,rowh=14,24,0;used=[]
        while pend:
            hit=None
            for b in pend:
                k,w,h=dims(b[1])
                if x+w<=408 and y+h<=284 and(rowh==0 or h<=rowh+.01):hit=b;break
            if hit:
                k,w,h=dims(hit[1]);draw(hit[1],hit[0],hit[2],x,y);x+=w+7;rowh=max(rowh,h);pend.remove(hit);used.append(hit)
            elif rowh:x,y,rowh=14,y+rowh+3,0
            else:break
        assert used,(cabs,[(b[0],dims(b[1])) for b in pend]);n+=1
        page(ttl+(f' ({n})' if n>1 or pend else ''),t('детали с присадкой и вырезами','elementy z wierceniem i wycięciami'))
for c in CABS:
    assembly(c)
    if c=='Н1':continue
    parts([c],f'{CB[c][2]} · {cb(c)}')
S=render()
open(OUTP+'.html','w').write('<!doctype html><meta charset=utf-8><title>'+t('Кухня: чертежи','Kuchnia: rysunki')+'</title><style>@page{size:420mm 297mm;margin:0}*{margin:0;padding:0}svg{display:block;width:420mm;height:296.9mm;page-break-after:always}</style>'+''.join(S))
print(OUTP,len(S))
