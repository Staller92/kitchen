# Узел: цоколь и низ посудомойки Bosch SMV4HVX11E, разрез сбоку
k=2.1
INK='#1b1b1b';BL='#1f5a70';RED='#b8321e';GR='#2f7a4f'
o=[]
def tx(x,y,s,sz=17,c=INK,a='start',w=400):o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{sz}" fill="{c}" text-anchor="{a}" font-weight="{w}">{s}</text>')
def panel(ox,title,tc,pt,gap):
    X=lambda v:ox+v*k
    Y=lambda z:640-z*k
    def r(x0,z0,x1,z1,f,st=INK,sw=1.6,d=''):o.append(f'<rect x="{X(x0):.1f}" y="{Y(z1):.1f}" width="{(x1-x0)*k:.1f}" height="{(z1-z0)*k:.1f}" fill="{f}" stroke="{st}" stroke-width="{sw}" {d}/>')
    tx(ox-10,110,title,23,tc,w=700)
    o.append(f'<path d="M{X(18)} {Y(238)} V{Y(150)} H{X(118)} V{Y(14)} H{X(265)} V{Y(238)} Z" fill="#d5dde0" stroke="{INK}" stroke-width="1.6"/>')
    r(128,0,146,14,'#777')
    r(0,120,18,238,'#dfd0bb');r(100,0,100+pt,117,'#dfd0bb')
    o.append(f'<path d="M{X(-20)} {Y(0)} H{X(270)}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<path d="M{X(-8)} {Y(238)} H{X(270)}" stroke="#fff" stroke-width="5"/>')
    tx(X(192),Y(195),'машина',19,INK,'middle');tx(X(192),Y(75),'низ машины',19,INK,'middle')
    def dim(x0,x1,y,s,c,ty0,ty1,sx=None):
        for x,t in((x0,ty0),(x1,ty1)):o.append(f'<path d="M{X(x)} {Y(t)} V{y+6}" stroke="{c}" stroke-width="1" stroke-dasharray="3 3"/>')
        o.append(f'<path d="M{X(x0)} {y} H{X(x1)}" stroke="{c}" stroke-width="1.6"/>')
        for x in(x0,x1):o.append(f'<path d="M{X(x)-5} {y+5} l10 -10" stroke="{c}" stroke-width="1.8"/>')
        tx(sx or X((x0+x1)/2),y-7,s,17,c,'middle',700)
    dim(0,100,678,'100 до цоколя',BL,120,0)
    dim(0,118,716,'118 до низа машины',BL,120,0)
    # размер Bosch
    y=Y(136);o.append(f'<path d="M{X(18)} {y} H{X(118)}" stroke="{INK}" stroke-width="1.6"/>')
    for x in(18,118):o.append(f'<path d="M{X(x)-5} {y+5} l10 -10" stroke="{INK}" stroke-width="1.8"/>')
    tx(X(68),y+21,'100 по Bosch',17,INK,'middle',700)
    tx(X(0)-8,Y(180),'фасад 18',17,INK,'end')
    # выноска цоколя
    tx(X(92),Y(52),f'цоколь {pt}',17,INK,'end')
    c=RED if gap==0 else GR
    if gap:o.append(f'<rect x="{X(100+pt)}" y="{Y(117)}" width="{gap*k}" height="{117*k}" fill="#cfe8d8"/>')
    else:o.append(f'<path d="M{X(118)} {Y(117)} V{Y(14)}" stroke="{RED}" stroke-width="5"/>')
    o.append(f'<path d="M{X(118-gap/2)} {Y(25)} L{X(72)} {Y(25)}" stroke="{c}" stroke-width="1.6"/>')
    tx(X(70),Y(25)+6,f'зазор {gap}',19,c,'end',700)
tx(60,50,'Посудомойка SMV4HVX11E: цоколь и низ машины, разрез сбоку',27,w=700)
panel(170,'Было: цоколь 18 мм, впритык',RED,18,0)
panel(890,'Стало: цоколь у машины 10 мм',GR,10,8)
tx(60,775,'Размер 100 на схеме Bosch идёт от дверцы машины, не от мебельного фасада. Высота ниши под дверцей показана условно. Размеры в мм.',17,'#555')
open('posudomoyka_uzel_cokolya.html','w').write('<html><body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" width="1500" height="800" font-family="Inter,DejaVu Sans,Arial">'+''.join(o)+'</svg></body></html>')
