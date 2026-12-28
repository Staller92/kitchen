# Модель кухни 3655: каждая деталь с местом в сборке, вырезами, отверстиями и кромкой. мм.
from engine import *
BK=3;P=120;ZT=872;HB=ZT-P;DB=572;SB=DB-BK;HU=990;ZU=1510;SU=318;DU=SU+BK
# BK задняя стенка, P цоколь, ZT верх корпуса, DB/DU глубина низа/верха, ZU/HU низ и высота верхних
NL=(24.5,51);NC=(25.5,70)            # вырезы под Gola L и C (схемы Ferro Fiori)
FY=DB+T;FU=DU+T                                                  # передняя плоскость фасадов
ftop=ZT-30                                                       # верх нижних фасадов под Gola
def carcass(c,x,W,mat=W0,top='flat',back=True,ncs=()):
    L=add(c,'Бок левый',mat,'S',SB,HB,x,DB,P,edges='FBT',side='L');R=add(c,'Бок правый',mat,'S',SB,HB,x+W-T,DB,P,edges='FBT',side='R')
    for s in(L,R):
        s.notch(0,HB-NL[1],NL[0],HB)
        for v in ncs:s.notch(0,v,NC[0],v+NC[1])
    b=add(c,'Дно',mat,'H',W-2*T,SB,x+T,DB,P,edges='F')
    for s in(L,R):conf(s,b,[50,285,519])
    if top=='flat':
        a=add(c,'Царга верхняя передняя',mat,'H',W-2*T,100,x+T,DB-25,ZT-T,edges='F');r=add(c,'Царга верхняя задняя',mat,'H',W-2*T,100,x+T,BK+100,ZT-T,edges='F')
        for s in(L,R):conf(s,a,[32,68]);conf(s,r,[32,68])
    elif top=='solid':                                     # узкий шкаф: цельная крышка, царги короче 200 станок не сверлит
        a=add(c,'Крышка',mat,'H',W-2*T,SB-25,x+T,DB-25,ZT-T,edges='F')
        for s in(L,R):conf(s,a,[32,272,512])
    else:
        r=add(c,'Царга задняя на ребро',mat,'F',W-2*T,100,x+T,BK+T,ZT-100,edges='BT')
        if top=='edge':a=add(c,'Царга передняя на ребро',mat,'F',W-2*T,72,x+T,DB,P+HB-NL[1]-72,edges='BT')
        for s in(L,R):
            conf(s,r,[25,75])
            if top=='edge':conf(s,a,[20,50])
    if back:add(c,'Задняя стенка',HW,'F',W-4,HB-4,x+2,BK,P+2,t=BK)
    return L,R,b
# --- пенал холодильника
HT=2500-P;TN=1940
c='Т1';tl=add(c,'Бок левый',W0,'S',SB,HT,0,DB,P,edges='FBT',side='L');tr=add(c,'Бок правый (видимый)',BE,'S',SB,HT,600-T,DB,P,edges='FBTR',side='R')
for nm,z,f in(('Дно',P,'low'),('Полка над холодильником',P+T+TN,'up'),('Крышка',2500-T,'up')):
    h=add(c,nm,W0,'H',564,519,T,DB,z,edges='F',note='сзади канал 50 для воздуха')
    for s in(tl,tr):mini(s,h,[60,459],[100,419],f)
for z in(1000,1750):
    r=add(c,'Царга задняя',W0,'F',564,100,T,BK+T,z,edges='BT')
    for s in(tl,tr):mini(s,r,[50],[20,80],'back')
add(c,'Задняя стенка антресоли',HW,'F',560,400,T+2,DB-519,2098,t=BK)
d=add(c,'Фасад нижний',BE,'F',597,ftop-P,1.5,FY,P,edges='LRBT',note='линию стыка сверить с дверями холодильника');hinge(d,tl,[P+100,P+622])
d=add(c,'Фасад верхний',BE,'F',597,2117-ftop-3,1.5,FY,ftop+3,edges='LRBT',note='линию стыка сверить с дверями холодильника');hinge(d,tl,[945,1302,1660,2017])
for i,s in((0,tl),(1,tr)):
    d=add(c,'Фасад антресоли '+('левый','правый')[i],BE,'F',297,377,1.5+300*i,FY,2120,edges='LRBT');hinge(d,s,[2200,2417])
# --- посудомойка: только фасад
add('Н1','Фасад посудомойки',BE,'F',597,ftop-P,601.5,FY,P,edges='LRBT',note='крепёж сверлить по шаблону Bosch')
# --- карго 200
L,R,b=carcass('Н2',1200,200,top='solid');add('Н2','Фасад карго',BE,'F',197,ftop-P,1201.5,FY,P,edges='LRBT',note='крепёж по инструкции карго VIBO')
# --- мойка 600
L,R,b=carcass('Н3',1400,600,W3,'edge',False)
r=add('Н3','Царга задняя нижняя',W3,'F',564,100,1400+T,BK+T,P+T,edges='BT')
for s in(L,R):conf(s,r,[25,75])
for i,s in((0,L),(1,R)):
    d=add('Н3','Фасад '+('левый','правый')[i],BE,'F',297,ftop-P,1401.5+300*i,FY,P,edges='LRBT');hinge(d,s,[P+100,P+585])
# --- ящики 800
fh=(ftop-P-30)//2;nc=fh-21
L,R,b=carcass('Н4',2000,800,ncs=(nc,))
add('Н4','Фасад нижний',BE,'F',797,fh,2001.5,FY,P,edges='LRBT',note='к ящику изнутри, разметка по месту');add('Н4','Фасад верхний',BE,'F',797,fh,2001.5,FY,P+fh+30,edges='LRBT',note='к ящику изнутри, разметка по месту')
def box(nm,zb,h,off,ax):
    bw=764-26;x0=2000+T+13;y=DB-off
    l=add('Н4',f'{nm}: бок левый',W0,'S',500,h,x0,y,zb+10,edges='T',side='L');r=add('Н4',f'{nm}: бок правый',W0,'S',500,h,x0+bw-T,y,zb+10,edges='T',side='R')
    f=add('Н4',f'{nm}: перед',W0,'F',bw-2*T,h,x0+T,y,zb+10,edges='T');k=add('Н4',f'{nm}: зад',W0,'F',bw-2*T,h,x0+T,y-500+T,zb+10,edges='T')
    for s in(l,r):
        for q in(f,k):conf(s,q,[25,h-25])
    add('Н4',f'{nm}: дно',W10,'H',bw,500,x0,y,zb,t=10,edges='')
    for s in(L,R):
        for u in(37,101,229,293,492):s.hole(u+off,ax-P,3,12,tag='направляющая')   # Müller 25395, L500
    for s in(l,r):
        for u in(59.5,251.5,443.5):s.hole(u,ax-zb-10,3,12,'out','направляющая')
box('Ящик нижний',P+30,240,0,P+120);box('Ящик скрытый',P+nc+78,130,20,P+nc+78+10+45);box('Ящик для приборов',P+nc+228,90,0,P+nc+228+10+45)
# --- духовка + варочная 600
L,R,b=carcass('Н5',2800,600,W0,'back',False)
b.edges='F';b.note='кромка спереди в цвет фасада U119'
ov=P+T+600;r=add('Н5','Царга над духовкой',W0,'H',564,100,2800+T,DB,ov,edges='F')
for s in(L,R):conf(s,r,[32,68])
add('Н5','Планка над духовкой',BE,'F',597,ftop-ov-3,2801.5,FY,ov+3,edges='LRBT',note='крепить изнутри к царге')
# --- крайний 200
L,R,b=carcass('Н6',3400,200,top='solid');add('Н6','Полка съёмная',W0,'H',162,549,3400+T+1,DB-20,P+370,edges='F');pins((L,R),P+370,(57,480))
d=add('Н6','Фасад',BE,'F',197,ftop-P,3401.5,FY,P,edges='LRBT');hinge(d,R,[P+100,P+622])
# --- верхние
def upper(c,x,W,hood=False,hb=HW):
    L=add(c,'Бок левый',W0,'S',SU,HU,x,DU,ZU,edges='FBT',side='L');R=add(c,'Бок правый',W0,'S',SU,HU,x+W-T,DU,ZU,edges='FBT',side='R')
    b=add(c,'Дно',W0,'H',W-2*T,SU,x+T,DU,ZU,edges='F');t=add(c,'Крышка',W0,'H',W-2*T,SU,x+T,DU,ZU+HU-T,edges='F')
    for s in(L,R):conf(s,b,[18,300] if hood else [50,159,268]);conf(s,t,[50,159,268])   # вытяжка: по рамке вокруг выреза
    add(c,'Задняя стенка',hb,'F',W-4,HU-4,x+2,BK,ZU+2,t=BK);return L,R,b,t
HZ=[ZU+105,ZU+490,ZU+868]
def doors(c,x,W,L,R,mat=BE):
    for i,s in((0,L),(1,R)):
        d=add(c,'Фасад '+('левый','правый')[i],mat,'F',W/2-3,1003,x+1.5+W/2*i,FU,ZU-15,edges='LRBT' if mat==BE else '');hinge(d,s,HZ)
        if mat==GL:d.ops.clear();d.note='петли и отверстия ставит изготовитель рамки, высоты петель как у соседей'
L,R,b,t=upper('В1',600,800);doors('В1',600,800,L,R)
for z in(ZU+330,ZU+655):add('В1','Полка съёмная',W0,'H',762,298,600+T+1,DU-20,z,edges='F');pins((L,R),z,(57,261))
L,R,b,t=upper('В2',1400,600);doors('В2',1400,600,L,R);add('В2','Полка съёмная',W0,'H',562,298,1400+T+1,DU-20,ZU+655,edges='F',note='под ней сушка 600, крепить по её шаблону');pins((L,R),ZU+655,(57,261))
L,R,b,t=upper('В3',2000,800,hb=HO);doors('В3',2000,800,L,R,GL)
for z in(ZU+330,ZU+655):add('В3','Полка под дуб',OK_,'H',762,290,2000+T+1,DU-20,z,edges='F');pins((L,R),z,(57,261))
L,R,b,t=upper('В4',2800,600,hood=True);doors('В4',2800,600,L,R)
b.cut(34.5,27.5,529.5,290.5,3);t.round(282,123.5,160,True)
s=add('В4','Полка съёмная',W0,'H',562,308,2800+T+1,DU-10,ZU+560,edges='F');s.round(281,113.5,160,True);pins((L,R),ZU+560,(57,281))
L,R,b,t=upper('В5',3400,200);d=add('В5','Фасад',BE,'F',197,1003,3401.5,FU,ZU-15,edges='LRBT');hinge(d,R,HZ)
for z in(ZU+330,ZU+655):add('В5','Полка съёмная',W0,'H',162,298,3400+T+1,DU-20,z,edges='F');pins((L,R),z,(57,261))
# --- доборы, цоколь, столешница
add('Д','Добор нижний к стене',BE,'F',80,ftop-P,3601.5,FY,P,edges='LBT',note='на месте подрезать, по проекту 52');add('Д','Добор верхний к стене',BE,'F',80,1003,3601.5,FU,ZU-15,edges='LBT',note='на месте подрезать, по проекту 52')
PY=DB-82                                                         # 100 от лица фасада; низ посудомойки на 118 (фасад 18 + 100 по схеме Bosch)
q=add('Д','Цоколь под холодильником',BE,'F',597,P-3,1.5,PY,0,edges='BT');q.cut(56.5,28.5,540.5,88.5)
add('Д','Цоколь под посудомойкой',BE,'F',597,P-3,601.5,PY,0,edges='BT',back=8,note='съёмный; плита 10 мм или сзади снять 8 мм (VIYAR не фрезерует)');add('Д','Цоколь длинный',BE,'F',2455,P-3,1200,PY,0,edges='BT')
add('Д','Планка потолочная над холодильником',BE,'F',597,60,1.5,FY,2500,edges='B',note='на месте подрезать до 40, прорезать решётку для воздуха');add('Д','Планка потолочная 1',BE,'F',1400,60,600,FU,2500,edges='B',note='на месте подрезать до 40');add('Д','Планка потолочная 2',BE,'F',1655,60,2000,FU,2500,edges='B',note='на месте подрезать до 40')
w=add('Д','Столешница',ST,'H',3055,600,600,600,ZT,t=38,edges='F');w.cut(1100-280,60,1100+280,540,10,True);w.cut(2500-280,55,2500+280,545,10,True)
number()
# --- техника и профили: объёмы для проверки пересечений
EQ={'Посудомойка SMV 815':(601,DB-550,P,1199,DB,815),'Посудомойка, низ с нишей 100':(601,DB-550,0,1199,DB-100,P),'Холодильник (по нише)':(20,DB-550,P+T,580,DB,P+T+1935),'Духовка':(2820,DB-550,P+T,3380,DB,P+T+595),
 'Elica Lane 52':(2800+T+35,DU-289.5,ZU,2800+T+529,DU-28.5,ZU+322),'Gola L':(600,DB-24.5,ZT-51,3655,DB,ZT),'Gola C':(2000,DB-25.5,P+nc,2800,DB,P+nc+70)}
def own_checks():
    """проверки именно этой кухни; вызывает check.py, вернуть список ошибок"""
    e=[];f=ftop-P;z=next(p for p in A if p.name=='Цоколь под посудомойкой').box()[1]-(DB-100)
    print('фасад посудомойки',f,'(655-725) | цоколь',P,'(90-160) | верх машины 815 < низ Gola',ZT-51,'| зазор цоколь-машина',z)
    if not 655<=f<=725:e.append('фасад посудомойки')
    if not 90<=P<=160:e.append('высота цоколя')
    if z<5:e.append('цоколь упирается в низ посудомойки')
    return e
