# Посудомойки Bosch: почему не встаёт и какую брать под высоту ниши. Рисовалка взята из hood_electrolux_lfg525k.py
import re,html,os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hood_electrolux_lfg525k.py')).read();exec(src[src.index("INK='#1d1d1f'"):src.index("P=[]\n")])
GN='#2d7a4b'
def page(title,n):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 297" width="420mm" height="297mm" font-family="Inter"><rect width="420" height="297" fill="#fff"/><rect x="8" y="8" width="404" height="281" fill="none" stroke="{INK}" stroke-width=".4"/><text x="14" y="19" font-size="6" font-weight="700" fill="{INK}">{title}</text><text x="406" y="19" font-size="3.4" text-anchor="end" fill="{GR}">Лист {n} из 2 · мм</text>'
    r=s+''.join(O)+'</svg>';O.clear();return r
MOD={'SMV':(815,875,655,725),'SMH':(815,875,655,750),'SBV':(865,925,705,775),'SBH':(865,925,705,800)}
G=3 # зазор под столешницей
def ok(m,N,P):a,b,f0,f1=MOD[m];return a<=N<=b and f0<=N-P<=f1
def sec(x,N,PL,m,good,h1,h2,notes):
    v=V(x,214,.145);fr=N-PL-G;a,b,f0,f1=MOD[m];H=a
    col=GN if good else RED
    tx(x-20,34,h1,4.8,col,'start',700);tx(x-20,41,h2,3.6,INK)
    v.line(-120,0,640,0,INK,.6);v.rect(-20,N,640,38,'#a9a59e')
    # машина: перед слева, x=0 плоскость фасада сзади
    top=N-5
    O.append('<polygon points="'+' '.join('%.2f,%.2f'%v.p(*q) for q in((0,top),(550,top),(550,89),(497,89),(497,30),(100,30),(100,PL+5 if good else 147),(0,PL+5 if good else 147)))+f'" fill="#e6ebec" stroke="{INK}" stroke-width=".35"/>')
    for q in(130,470):v.rect(q,0,22,30,'#777',INK,.2)
    tx(v.p(290,0)[0],v.p(0,N*.55)[1],{'SMV':'SMV 815','SBV':'SBV 865 (XXL)'}[m],3.8,INK,'middle',700)
    v.rect(100-18,0,18,PL-3 if good else PL-3,'#cbbfae')
    v.rect(-18,PL,18,fr,'#ddd2c1')
    if not good:
        lim=N-G-f1;v.rect(-18,PL,18,lim-PL,RED,RED,.3);v.line(-110,lim,90,lim,RED,.35,'1.5 1')
    v.vd([0,PL,PL+fr,N],-18,-7,lab=[str(PL),str(fr),'']);v.vd([0,N],-18,-15)
    v.vd([0,N,N+38],620,6,lab=[str(N),'38'])
    v.hd([0,100],0,6,lab=['100']);v.hd([0,550],0,13)
    y=236
    for t,c,w in notes:tx(x-20,y,t,3.7,c,'start',w);y+=6.2
assert not ok('SMV',872,100) and ok('SMV',872,150) and ok('SBV',872,100) and not ok('SMH',872,100)
sec(38,872,100,'SMV',0,'Не встанет','Ниша 872, цоколь 100, машина SMV',[('Фасаду нужно 769, Bosch даёт до 725.',RED,700),('Лишние 44 снизу мешают у цоколя.',INK,400),('Укоротить фасад: щель над цоколем.',INK,400),('Похоже на то, что вышло у вас.',INK,400)])
sec(172,872,150,'SMV',1,'Встанет: выше цоколь','Ниша 872, цоколь 150, машина SMV',[('Фасад 597 × 719, в пределах 655–725.',GN,700),('Цоколь 150 по всему ряду,',INK,400),('иначе фасады не сойдутся по линии.',INK,400)])
sec(306,872,100,'SBV',1,'Встанет: другая машина','Ниша 872, цоколь 100, XXL-серия SBV',[('Фасад 597 × 769, в пределах 705–775.',GN,700),('Корпус машины выше на 50 мм.',INK,400),('Кухню менять не надо.',INK,400)])
tx(18,270,'100 внизу: отступ под цоколь по схеме Bosch. Зазор под столешницей принят 3.',3.3,GR)
tx(18,276,'Ширина ниши 600–608, глубина от 550, боковин и дна внутри ниши нет. Открытая дверца выходит на 1150 от задней стенки.',3.3,GR)
P=[page('Bosch SMV4HVX11E: почему могла не встать и как встроить',1)]
# таблица подбора
tx(14,32,'Какую машину брать: высота ниши и цоколь',4.8,INK,'start',700)
tx(14,39,'Высота ниши: от чистого пола до низа столешницы. Столешница сразу над фасадом, без профиля Gola.',3.7,INK)
Ns=list(range(815,926,10));Ps=list(range(60,221,10));x0,y0,cw,rh=44,56,18.6,9.2
C={'SMV':('#cfe6d6','SMV'),'SMH':('#fbe6b8','SMH'),'SBV':('#cddfea','SBV'),'SBH':('#ead9ee','SBH')}
tx(x0+cw*len(Ns)/2,50,'Высота ниши, мм',3.6,INK,'middle',700);tx(14,y0+4,'Цоколь, мм',3.4,INK,'start',700)
for i,N in enumerate(Ns):tx(x0+cw*(i+.5),y0+4,str(N),3.6,INK,'middle',700)
for j,p in enumerate(Ps):
    y=y0+7+rh*j;tx(38,y+6.2,str(p),3.6,INK,'end',700)
    for i,N in enumerate(Ns):
        m=next((k for k in('SMV','SBV','SMH','SBH') if ok(k,N,p)),None)
        f=C[m][0] if m else '#f4f4f4';O.append(f'<rect x="{x0+cw*i:.1f}" y="{y:.1f}" width="{cw}" height="{rh}" fill="{f}" stroke="#fff" stroke-width=".6"/>')
        tx(x0+cw*(i+.5),y+6.1,C[m][1] if m else '–',3.4,INK if m else '#aaa','middle',600)
x=282
for k,t1,t2 in(('SMV','SMV: обычная, 815','как SMV4HVX11E, фасад 655–725'),('SMH','SMH: 815, петля Vario','есть SMH4HVX11E, фасад 655–750'),('SBV','SBV: высокая XXL, 865','фасад 705–775'),('SBH','SBH: XXL, петля Vario','фасад 705–800')):
    y=60+{'SMV':0,'SMH':1,'SBV':2,'SBH':3}[k]*15
    O.append(f'<rect x="{x}" y="{y}" width="12" height="9" fill="{C[k][0]}"/>');tx(x+16,y+3.6,t1,3.9,INK,'start',700);tx(x+16,y+8.8,t2,3.5,INK)
y=130
for t,c,w in(('Правило для SMV4HVX11E',INK,700),('Высота ниши минус цоколь: от 655 до 725.',INK,400),('Фасад: ещё минус зазор 3 мм.',INK,400),('Ниша не ниже 815 и не выше 875.',INK,400),('',INK,400),
 ('Перед распилом',INK,700),('1. Нишу мерить от чистого пола с плиткой.',INK,400),('2. Фасад: вес 2,5–8,5 кг. У петли Vario 4,5–11.',INK,400),('3. Крепёж фасада сверлить по шаблону машины.',INK,400),('4. Вода, слив и розетка: в соседнем шкафу.',INK,400),('',INK,400),
 ('Откуда цифры',INK,700),('Схема SMV4HVX11E и техническая брошюра',GR,400),('Bosch 2019. Брошюра старше машины:',GR,400),('SMH, SBV и SBH сверить с картой модели.',GR,400)):
    if t:tx(x,y,t,3.7 if w==400 else 4.3,c,'start',w)
    y+=6.6 if t else 4
tx(14,236,'Пример: ниша 872, цоколь 100. Берём столбец 875 и строку 100: SBV. Обычная SMV подходит только от цоколя 147. Где подходят несколько машин, показана самая простая.',3.7,INK)
P.append(page('Подбор посудомойки 60 см под высоту кухни',2))
open('posudomoyka_Bosch_SMV4HVX11E.html','w').write('<meta charset=utf-8><style>@page{size:420mm 297mm;margin:0}body{margin:0}svg{display:block;page-break-after:always}svg:last-child{page-break-after:auto}</style>'+''.join(P))
print({(N,p):[k for k in MOD if ok(k,N,p)] for N,p in((875,100),(872,147),(815,90),(875,150),(872,136))})
