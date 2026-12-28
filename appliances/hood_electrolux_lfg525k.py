# Шкаф под встраиваемую вытяжку Electrolux LFG525K: A3 PDF + DXF
import html,ezdxf
from ezdxf.enums import TextEntityAlignment as TA
W,H,D,T=600,990,318,18; IN=W-2*T; BK=3; FR=18
CW,CD=496,261; CX=(IN-CW)/2; CY=(D-CD)/2          # вырез по монтажной схеме, по центру дна
DH,DW,OV=1003,297,15                               # фасад, свес 15
SHY=560; SHW,SHD=562,298; DUCT=160; DX,DYF=IN/2,D/2 # полка, ось воздуховода (от переднего края корпуса)
KX=[50,159,268]; HY=[105,486.5,868]                # евровинты (от переда), петли по боковине (от низа)
assert T+CX*0+IN+T==W and DW*2+3==W-3 and D+BK+FR==339
assert all(abs(SHY-h)>16+10 for h in HY), 'полка мешает планке петли'
INK='#1d1d1f';BL='#235a6b';RED='#c0331f';GR='#8b8b8b'
O=[]
class V:
    def __init__(s,x,y,k):s.x,s.y,s.k=x,y,k
    def p(s,a,b):return s.x+a*s.k,s.y-b*s.k
    def rect(s,a,b,w,h,f='none',c=INK,sw=.35,da=''):
        x,y=s.p(a,b+h);O.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w*s.k:.2f}" height="{h*s.k:.2f}" fill="{f}" stroke="{c}" stroke-width="{sw}" {"stroke-dasharray="+chr(34)+da+chr(34) if da else ""}/>')
    def circ(s,a,b,d,c=INK,f='none',sw=.3,da='',mn=0):
        x,y=s.p(a,b);O.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{max(d*s.k/2,mn):.2f}" fill="{f}" stroke="{c}" stroke-width="{sw}" {"stroke-dasharray="+chr(34)+da+chr(34) if da else ""}/>')
    def line(s,a,b,c_,d,c=INK,sw=.3,da=''):
        x,y=s.p(a,b);u,v=s.p(c_,d);ln(x,y,u,v,c,sw,da)
    def hd(s,xs,b,off,c=BL,sz=3.1,lab=None):        # горизонтальная цепочка, off мм листа (+ вниз)
        y=s.p(0,b)[1]+off
        for a in xs:x=s.p(a,b)[0];ln(x,s.p(a,b)[1]+(1 if off>0 else -1),x,y+(1.2 if off>0 else -1.2),c,.13);tick(x,y,c)
        ln(s.p(xs[0],0)[0],y,s.p(xs[-1],0)[0],y,c,.2)
        for i,(a,e) in enumerate(zip(xs,xs[1:])):
            t=lab[i] if lab else f'{e-a:g}'.replace('.',',')
            z=min(sz,max(1.9,(e-a)*s.k/(.62*max(1,len(t)))));tx((s.p(a,0)[0]+s.p(e,0)[0])/2,y-.9,t,z,c,'middle')
    def vd(s,ys,a,off,c=BL,sz=3.1,lab=None):
        x=s.p(a,0)[0]+off
        for b in ys:y=s.p(a,b)[1];ln(s.p(a,b)[0]+(1 if off>0 else -1),y,x+(1.2 if off>0 else -1.2),y,c,.13);tick(x,y,c)
        ln(x,s.p(0,ys[0])[1],x,s.p(0,ys[-1])[1],c,.2)
        for i,(a_,e) in enumerate(zip(ys,ys[1:])):
            t=lab[i] if lab else f'{e-a_:g}'.replace('.',',')
            y=(s.p(0,a_)[1]+s.p(0,e)[1])/2;O.append(f'<text transform="translate({x-.9:.2f} {y:.2f}) rotate(-90)" font-size="{min(sz,max(1.9,(e-a_)*s.k/(.62*max(1,len(t))))):.2f}" fill="{c}" text-anchor="middle">{t}</text>')
def ln(x,y,u,v,c=INK,sw=.3,da=''):O.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{u:.2f}" y2="{v:.2f}" stroke="{c}" stroke-width="{sw}" {"stroke-dasharray="+chr(34)+da+chr(34) if da else ""}/>')
def tick(x,y,c):ln(x-.8,y+.8,x+.8,y-.8,c,.3)
def tx(x,y,t,sz=3.2,c=INK,a='start',w=400):O.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{sz}" fill="{c}" text-anchor="{a}" font-weight="{w}">{html.escape(t)}</text>')
def page(title,n):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 297" width="420mm" height="297mm" font-family="Inter"><rect width="420" height="297" fill="#fff"/>'
    s+=f'<rect x="8" y="8" width="404" height="281" fill="none" stroke="{INK}" stroke-width=".4"/>'
    s+=f'<text x="14" y="19" font-size="6" font-weight="700" fill="{INK}">{title}</text><text x="406" y="19" font-size="3.4" text-anchor="end" fill="{GR}">Лист {n} из 3 · мм · проба, не для запуска в производство</text>'
    r=s+''.join(O)+'</svg>';O.clear();return r
P=[]
# ---------- лист 1: сборка
k=.2
a=V(42,248,k)
a.rect(0,0,T,H,'#f1ece2');a.rect(W-T,0,T,H,'#f1ece2');a.rect(T,0,IN,T,'#f1ece2');a.rect(T,H-T,IN,T,'#f1ece2')
a.rect(T+1,SHY,SHW,T,'#f1ece2')
hx=T+CX
O.append('<polygon points="'+' '.join('%.2f,%.2f'%a.p(*q) for q in((hx,T),(hx,80),(hx+110,235),(hx+CW-110,235),(hx+CW,80),(hx+CW,T)))+f'" fill="#dfe3e4" stroke="{GR}" stroke-width=".3"/>')
a.rect(W/2-260,-8,520,8,'#55585a',INK,.2);a.rect(W/2-75,235,150,H-235,'none',RED,.3,'1.5 1')
tx(a.p(W/2,120)[0],a.p(0,120)[1],'LFG525K',3.2,INK,'middle',700)
a.hd([0,T,W-T,W],0,9);a.hd([0,W],0,16)
a.vd([0,T,SHY,SHY+T,H-T,H],0,-8,lab=['18',f'{SHY-T}','18',f'{H-T-SHY-T}','18']);a.vd([0,H],0,-16)
tx(a.p(W/2,0)[0],a.p(0,H)[1]-5,'Вид спереди, двери сняты',3.8,INK,'middle',700)
b=V(180,248,k)   # разрез: перед слева
b.rect(0,0,D,H,'#fbf9f5',GR,.2)
b.rect(0,0,D,T,'#f1ece2');b.rect(0,H-T,D,T,'#f1ece2');b.rect(20,SHY,SHD,T,'#f1ece2');b.rect(D,2,BK,H-4,'#c9a873',INK,.2)
b.rect(-FR,-OV,FR,DH,'#ddd2c1')
b.rect(CY,0,CD,T,'#fff',BL,.4)
O.append('<polygon points="'+' '.join('%.2f,%.2f'%b.p(*q) for q in((CY,0),(CY,80),(CY+50,235),(CY+CD-50,235),(CY+CD,80),(CY+CD,0)))+f'" fill="#dfe3e4" stroke="{GR}" stroke-width=".3"/>')
b.rect(D/2-75,235,150,H-235,'none',RED,.3,'1.5 1')
b.hd([-FR,0,D,D+BK],0,12,lab=['18','318','']);b.hd([-FR,D+BK],0,19,lab=['339'])
b.vd([-OV,0,H],D+BK,8,lab=['15','990']);b.vd([-OV,DH-OV],D+BK,16)
tx(b.p(D+BK,0)[0]+1.5,b.p(0,0)[1]+11.2,'+3 ЛХДФ',2.8,BL);tx(b.p(D/2,0)[0],b.p(0,H)[1]-5,'Разрез сбоку',3.8,INK,'middle',700)
c=V(290,112,k)
c.rect(0,0,IN,D,'#f1ece2');c.rect(CX,CY,CW,CD,'#fff',BL,.5);c.rect((IN-520)/2,(D-285)/2,520,285,'none',GR,.25,'1.5 1')
c.hd([0,CX,CX+CW,IN],0,9,lab=['34','496','34']);c.vd([0,CY,CY+CD,D],0,-8,lab=['28,5','261','28,5'])
tx(c.p(IN/2,0)[0],c.p(0,D)[1]-5,'Дно с вырезом, вид сверху',3.8,INK,'middle',700)
tx(c.p(IN/2,D/2)[0],c.p(0,D/2)[1],'вырез 496 × 261',3.4,BL,'middle',700)
tx(c.p(IN/2,0)[0],c.p(0,0)[1]+15,'перед шкафа',3,GR,'middle')
y=146
for t,co,w in(('Откуда размеры',INK,700),('Вырез 496 × 261, труба Ø150, дно 15–24 мм:',INK,400),('монтажная схема Electrolux 04308804/5.',INK,400),('Корпус 600 × 990 × 339: проект в ViyarPro.',INK,400),('',INK,400),
 ('Высота над варочной',INK,700),('Электрическая: не меньше 500. В проекте 600, подходит.',INK,400),('Газовая: не меньше 650. Тогда дно поднять на 50.',INK,400),('',INK,400),
 ('Красным: подтвердить по месту',RED,700),('Куда выходит труба: вверх, в стену или без вывода.',RED,400),('От этого зависят отверстия в полке и крышке.',RED,400)):
    if t:tx(282,y,t,3.7 if w==400 else 4.2,co,'start',w)
    y+=6 if t else 3
P.append(page('Шкаф под вытяжку Electrolux LFG525K: сборка',1))
# ---------- лист 2: детали. Вид с внутренней стороны
def side(v):
    v.rect(0,0,D,H,'#f8f5ef')
    for x in KX:
        for y_ in(T/2,H-T/2):v.circ(x,y_,5,INK,'#fff',.25,mn=.6)
    for h in HY:
        for d in(-16,16):v.circ(37,h+d,5,BL,'#fff',.3,mn=.6)
    for x in(57,281):v.circ(x,SHY-2.5,5,INK,INK,.2,mn=.5)
    v.hd([0]+KX+[D],H,-6);v.hd([0,D],0,8)
    v.hd([0,37],HY[1],4.5,lab=['37'])
v=V(36,244,k);side(v)
v.vd([0,HY[0]-16,HY[0]+16,HY[1]-16,HY[1]+16,HY[2]-16,HY[2]+16,H],0,-6,sz=2.8);v.vd([0,H],0,-14)
v.vd([0,SHY-2.5,H],D,7,lab=['557,5','432,5']);v.hd([0,57,281,D],SHY-2.5,-5,sz=2.8)
tx(v.p(D/2,0)[0],270,'1. Бок, 2 шт. (второй зеркально)',3.6,INK,'middle',700)
tx(v.p(D/2,0)[0],275,'990 × 318 × 18, перед слева',3.2,INK,'middle')
def flat(v,w,d,name,sub,cut=None,duct=None,ends=True,yl=None):
    v.rect(0,0,w,d,'#f8f5ef')
    if cut:v.rect(CX,CY,CW,CD,'#fff',BL,.5);v.hd([0,CX,CX+CW,w],0,7,lab=['34','496','34']);v.vd([0,CY,CY+CD,d],0,-6,lab=['28,5','261','28,5'])
    if duct:
        x,yy=duct;v.circ(x,yy,DUCT,RED,'#fff',.4,'1.5 1');v.line(x-95,yy,x+95,yy,RED,.15,'3 1');v.line(x,yy-95,x,yy+95,RED,.15,'3 1')
        tx(v.p(x,yy)[0]+1.5,v.p(x,yy)[1]-1.5,'Ø160',3,RED);v.hd([0,x,w],0,7);v.vd([0,yy,d],0,-6)
    if ends:
        for x in KX:
            for q in((0,25),(w-25,w)):v.line(q[0],x,q[1],x,INK,.25,'.8 .6')
        v.vd([0]+KX+[d],w,6,sz=2.8)
    v.hd([0,w],0,14);tx(v.p(w/2,0)[0],v.p(0,d)[1]-6,name,3.6,INK,'middle',700);tx(v.p(w/2,0)[0],v.p(0,d)[1]-2,sub,3.2,INK,'middle')
flat(V(140,108,k),IN,D,'2. Дно, 1 шт.','564 × 318 × 18',cut=1)
flat(V(140,215,k),IN,D,'3. Крышка, 1 шт.','564 × 318 × 18',duct=(DX,DYF))
flat(V(284,108,k),SHW,SHD,'4. Полка съёмная, 1 шт.','562 × 298 × 18',duct=(SHW/2,DYF-20),ends=False)
e=V(352,270,.12)
e.rect(0,0,DW,DH,'#ddd2c1')
for h in HY:e.circ(22.5,h+OV,35,BL,'#fff',.35)
e.vd([0]+[h+OV for h in HY]+[DH],0,-6,sz=2.8);e.vd([0,DH],DW,7);e.hd([0,DW],0,7);e.hd([0,22.5],DH,-4,lab=['22,5'],sz=2.8)
tx(e.p(DW/2,0)[0],e.p(0,DH)[1]-13,'5. Фасад, 2 шт. (второй зеркально)',3.6,INK,'middle',700);tx(e.p(DW/2,0)[0],e.p(0,DH)[1]-9,'1003 × 297 × 18, тыльная сторона',3.2,INK,'middle')
y=182
for t,co in(('Чёрное: Ø5 насквозь под евровинт 5 × 40,',INK),('в торцах дна и крышки Ø4 × 25.',INK),('Точки: полкодержатель Ø5 × 12.',INK),('Синее на боку: планка петли, Ø5 × 12.',BL),('Синее на фасаде: чашка Ø35 × 12,5.',BL),('Красное: подтвердить по месту.',RED)):
    tx(262,y,t,3.2,co);y+=5.4
P.append(page('Детали: контур, вырезы, присадка',2))
# ---------- лист 3
def tab(x,y,cols,rows,rh=10,sz=4.2):
    w=sum(c[1] for c in cols);O.append(f'<rect x="{x}" y="{y}" width="{w}" height="{rh}" fill="{INK}"/>')
    q=x
    for n_,cw in cols:tx(q+2,y+rh*.66,n_,sz,'#fff','start',600);q+=cw
    for r in rows:
        y+=rh;q=x
        for (n_,cw),v_ in zip(cols,r):tx(q+2,y+rh*.66,v_,sz,INK);q+=cw
        ln(x,y+rh,x+w,y+rh,'#cfcfcf',.2)
    return y+rh
kr=.8;kf=1.0
f=lambda z:f'{z:g}'.replace('.',',')
parts=[('1','Бок',2,H,D,f(H-2*kr),f(D-kr),'ЛДСП 18 белая, 0101 PE','перед, верх, низ 0,8'),
('2','Дно с вырезом',1,IN,D,f(IN),f(D-kr),'ЛДСП 18 белая, 0101 PE','перед 0,8'),
('3','Крышка',1,IN,D,f(IN),f(D-kr),'ЛДСП 18 белая, 0101 PE','перед 0,8'),
('4','Полка съёмная',1,SHW,SHD,f(SHW),f(SHD-kr),'ЛДСП 18 белая, 0101 PE','перед 0,8'),
('5','Фасад',2,DH,DW,f(DH-2*kf),f(DW-2*kf),'ЛДСП 18, U119 Jasny Beż','по кругу 1,0'),
('6','Задняя стенка накладная',1,986,596,'986','596','ЛХДФ 3 белая','без кромки')]
y=tab(14,28,[('№',12),('Деталь',76),('Шт.',16),('Готовый размер',56),('Распил без кромки',62),('Материал',84),('Кромка',86)],[(p[0],p[1],str(p[2]),f'{p[3]} × {p[4]}',f'{p[5]} × {p[6]}',p[7],p[8]) for p in parts])
tx(14,y+13,'Фурнитура',4.4,INK,'start',700)
y2=tab(14,y+17,[('Позиция',90),('Шт.',16),('Примечание',84)],[('Петля накладная с доводчиком и планкой','6','Muller Clip-On, по 3 на дверь'),('Евровинт 5 × 40','12','по 3 на соединение'),('Полкодержатель Ø5','4',''),('Навес регулируемый','2','вырез в задней стенке по шаблону'),('Саморез 3,9 × 13','4','из комплекта вытяжки')])
x=218;y=y+13
for t,co,w in(('Что подтвердить, прежде чем пилить',INK,700),
('1. Модель вытяжки. Другая модель: другой вырез.',INK,400),('2. Выход воздуховода: вверх, в стену или без вывода.',RED,400),('3. Ниша рулеткой: от неё зависит ширина соседних шкафов.',INK,400),
('4. Карта сверления петли Muller: 22,5 и 37 взяты типовые.',INK,400),('5. Чем VIYAR собирает корпус: евровинт или эксцентрик.',INK,400),('6. Толщина кромки: в расчёте указан только материал.',INK,400),
('',INK,400),('На что смотреть при сборке',INK,700),
('Между вырезом и боком 34 мм. Поэтому евровинт 5 × 40:',INK,400),('обычный 7 × 50 вышел бы почти к самому вырезу.',INK,400),
('Нижняя петля рядом с вытяжкой: зазор проверить на образце.',INK,400),('Торцы выреза закрыть силиконом или лаком от пара.',INK,400)):
    if t:tx(x,y,t,4.2 if w==400 else 4.6,co,'start',w)
    y+=8 if t else 5
P.append(page('Список деталей для распила и фурнитура',3))
open('shkaf_pod_vytyazhku_LFG525K.html','w').write('<meta charset=utf-8><style>@page{size:420mm 297mm;margin:0}body{margin:0}svg{display:block;page-break-after:always}svg:last-child{page-break-after:auto}</style>'+''.join(P))
# ---------- DXF 1:1
d=ezdxf.new('R2010',setup=True);d.units=4;m=d.modelspace()
for n_,co in(('CONTOUR',7),('CUTOUT',5),('CUTOUT_CONFIRM',1),('DRILL_D5_THRU',3),('DRILL_D5_X12',4),('DRILL_D35_X12_5',6),('DRILL_EDGE_D4_X25',2),('TEXT',8)):d.layers.add(n_,color=co)
def R(x,y,w,h,L):m.add_lwpolyline([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],close=True,dxfattribs={'layer':L})
def Ci(x,y,di,L):m.add_circle((x,y),di/2,dxfattribs={'layer':L})
def Tt(x,y,s):m.add_text(s,height=18,dxfattribs={'layer':'TEXT'}).set_placement((x,y-40),align=TA.LEFT)
X=0
for i in(0,1):
    mx=(lambda q:X+q) if i==0 else (lambda q:X+D-q)
    R(X,0,D,H,'CONTOUR')
    for q in KX:
        for yy in(T/2,H-T/2):Ci(mx(q),yy,5,'DRILL_D5_THRU')
    for h in HY:
        for s in(-16,16):Ci(mx(37),h+s,5,'DRILL_D5_X12')
    for q in(57,281):Ci(mx(q),SHY-2.5,5,'DRILL_D5_X12')
    Tt(X,0,f'1 SIDE {"L" if i==0 else "R"} 990x318x18');X+=D+150
for nm,cut in(('2 BOTTOM 564x318x18',1),('3 TOP 564x318x18',0)):
    R(X,0,IN,D,'CONTOUR')
    if cut:R(X+CX,CY,CW,CD,'CUTOUT')
    else:Ci(X+DX,DYF,DUCT,'CUTOUT_CONFIRM')
    for q in KX:
        m.add_line((X,q),(X+25,q),dxfattribs={'layer':'DRILL_EDGE_D4_X25'});m.add_line((X+IN-25,q),(X+IN,q),dxfattribs={'layer':'DRILL_EDGE_D4_X25'})
    Tt(X,0,nm);X+=IN+150
R(X,0,SHW,SHD,'CONTOUR');Ci(X+SHW/2,DYF-20,DUCT,'CUTOUT_CONFIRM');Tt(X,0,'4 SHELF 562x298x18');X+=SHW+150
for i in(0,1):
    R(X,0,DW,DH,'CONTOUR')
    for h in HY:Ci(X+(22.5 if i==0 else DW-22.5),h+OV,35,'DRILL_D35_X12_5')
    Tt(X,0,f'5 DOOR {"L" if i==0 else "R"} 1003x297x18 (back side)');X+=DW+150
R(X,0,596,986,'CONTOUR');Tt(X,0,'6 BACK HDF 986x596x3')
d.saveas('shkaf_pod_vytyazhku_LFG525K.dxf');print(len(d.audit().errors),'ошибок DXF')
