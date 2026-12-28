# Движок: деталь, её операции (отверстия, вырезы, пазы) и типовые соединения. Про конкретную кухню здесь ничего нет. мм.
# Мир: X вправо (вид из комнаты), Y от стены в комнату, Z вверх.
import os
HINGE=os.environ.get('HINGE','muller')      # muller: 45/9,5, чашка 12; hettich: Sensys 8645i, 52/5,5, чашка 12,8
CS,CO,CDP=(45,9.5,12) if HINGE=='muller' else (52,5.5,12.8)
from dataclasses import dataclass,field
T=18                                       # толщина плиты
W0='ЛДСП 18 белая 0101 PE';W3='ЛДСП 18 белая 0101 PE влагостойкая';BE='ЛДСП 18 U119 Jasny Beż';OK_='ЛДСП 18 K003 Dąb Craft Złoty'
HW='ЛХДФ 3 белая';HO='ЛХДФ 3 K003 Dąb Craft Złoty';W10='ЛДСП 10 белая';GL='Рамка алюминиевая чёрная со стеклом (заказная)';ST='Столешница Egger F186, 38 мм'
EDGE={W0:.8,W3:.8,BE:1.0,OK_:.8}
@dataclass
class Pt:
    cab:str;name:str;mat:str;kind:str;w:float;h:float;x:float;y:float;z:float;t:float=T
    edges:str='';ops:list=field(default_factory=list);side:str='';note:str='';code:str='';back:float=0   # back: снять с тыльной стороны, мм
    # kind: S боковина (u от переда, v вверх), H горизонталь (u вправо, v от переда), F вертикаль (u вправо, v вверх)
    def box(s):
        if s.kind=='S':return(s.x,s.y-s.w,s.z,s.x+s.t,s.y,s.z+s.h)      # y = передняя грань
        if s.kind=='H':return(s.x,s.y-s.h,s.z,s.x+s.w,s.y,s.z+s.t)
        return(s.x,s.y-s.t+s.back,s.z,s.x+s.w,s.y,s.z+s.h)
    def hole(s,u,v,d,dep=None,face='in',tag=''):s.ops.append(('hole',u,v,d,dep,face,tag))
    def end(s,e,v,d,dep,tag=''):s.ops.append(('end',e,v,d,dep,tag))       # торец L/R, координата v; или B/T, координата u
    def cut(s,u0,v0,u1,v1,r=0,confirm=False):s.ops.append(('cut',u0,v0,u1,v1,r,confirm))
    def round(s,u,v,d,confirm=False):s.ops.append(('round',u,v,d,confirm))
    def notch(s,u0,v0,u1,v1,r=5):s.ops.append(('notch',u0,v0,u1,v1,r))
A=[]
def add(*a,**k):p=Pt(*a,**k);A.append(p);return p
def conf(sd,pn,us,v=None,small=False):
    """евровинт: сквозное в боковине sd, глухое в торце горизонтали/царги pn"""
    e='L' if sd.side=='L' else 'R';d1,d2,dp=(5,4,25) if small else (7,5,35)
    for q in us:
        if pn.kind=='H':u=sd.y-pn.y+q;vv=pn.z-sd.z+pn.t/2      # q от переда панели
        else:u=sd.y-pn.y+pn.t/2;vv=pn.z-sd.z+q                  # q от низа царги
        sd.hole(u,vv,d1,None,tag='евровинт 5×40' if small else 'евровинт 7×50');pn.end(e,q,d2,dp,'евровинт 5×40' if small else 'евровинт 7×50')
def mini(sd,pn,ecc,dow,face):
    e='L' if sd.side=='L' else 'R'
    for q in ecc+dow:
        u,vv=(sd.y-pn.y+q,pn.z-sd.z+pn.t/2) if pn.kind=='H' else (sd.y-pn.y+pn.t/2,pn.z-sd.z+q)
        if q in ecc:
            sd.hole(u,vv,5,12,tag='шток эксцентрика');pn.end(e,q,8,34,'шток эксцентрика');pn.hole(34 if e=='L' else pn.w-34,q,15,13,face,'эксцентрик')
        else:sd.hole(u,vv,8,12,tag='шкант');pn.end(e,q,8,28,'шкант')
def hinge(door,sd,zs):
    for z in zs:                                                # z в мире
        e=lambda q:q if sd.side=='L' else door.w-q
        door.hole(e(22),z-door.z,35,CDP,'back','чашка петли')      # C=4,5: Müller H0 A=C+12, Hettich D0 A=C+12,5
        for k in(-CS/2,CS/2):door.hole(e(22+CO),z-door.z+k,3,10,'back','саморез чашки')
        for s in(-16,16):sd.hole(37,z-sd.z+s,5,12,tag='планка петли')
def pins(sds,z,us):
    for sd in sds:
        for u in us:sd.hole(u,z-sd.z-2.5,5,12,tag='полкодержатель')
# --- номера
from collections import defaultdict
def sig(p):
    o=[]
    for q in p.ops:o.append(tuple(round(z,2) if isinstance(z,(int,float)) and not isinstance(z,bool) else z for z in q))
    return(p.cab,p.name,p.mat,round(p.w,2),round(p.h,2),p.t,p.edges,p.back,tuple(sorted(map(str,o))))
def number():
    """одинаковым деталям один код: шкаф-номер"""
    n=defaultdict(int);seen={}
    for p in A:
        k=sig(p)
        if k not in seen:n[p.cab]+=1;seen[k]=f'{p.cab}-{n[p.cab]:02d}'
        p.code=seen[k]
