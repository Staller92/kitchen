# Проверка модели: пересечения деталей и техники, отверстия, ответные части соединений.
from geom import *
bad=0;EQ_=globals().get('EQ',{})
def iv(a,b,i):return min(a[i+3],b[i+3])-max(a[i],b[i])
def inter(a,b):return min(iv(a,b,i) for i in range(3))
def notched(p,o):   # пересечение только внутри выреза под Gola?
    if p.kind!='S':return False
    ov=[max(p.box()[i],o[i]) for i in range(3)]+[min(p.box()[i+3],o[i+3]) for i in range(3)]
    return any(q[0]=='notch' and p.y-ov[1]<=q[3]+.01 and ov[2]-p.z>=q[2]-.01 and ov[5]-p.z<=q[4]+.01 for q in p.ops)
B=[(p,p.box()) for p in A]
for i,(p,a) in enumerate(B):
    for q,b in B[i+1:]:
        if inter(a,b)>.05:
            if {p.name[:5],q.name[:5]}=={'Добор'} : continue
            bad+=1;print('ПЕРЕСЕЧЕНИЕ',p.code,p.name,'|',q.code,q.name,[round(iv(a,b,k),1) for k in range(3)])
    for n_,e in EQ_.items():
        if inter(a,e)>.05 and not notched(p,e):
            if n_=='Elica Lane 52' and p.name=='Дно':continue
            bad+=1;print('ТЕХНИКА/ПРОФИЛЬ',n_,'|',p.code,p.name,[round(iv(a,e,k),1) for k in range(3)])
E_=list(EQ_.items())
for i,(m,a) in enumerate(E_):
    for k,b in E_[i+1:]:
        if inter(a,b)>.05:bad+=1;print('ТЕХНИКА',m,k)
# отверстия: внутри детали, не в вырезе, не друг на друге
for p in A:
    hs=[q for q in p.ops if q[0]=='hole'];cs=[(q[1],q[2],q[3],q[4]) for q in p.ops if q[0] in('cut','notch')]
    for k,h in enumerate(hs):
        u,v,d=h[1:4]
        if not(d/2+.5<=u<=p.w-d/2-.5 and d/2+.5<=v<=p.h-d/2-.5):bad+=1;print('КРАЙ',p.code,p.name,h)
        for c in cs:
            du=max(c[0]-u,0,u-c[2]);dv=max(c[1]-v,0,v-c[3])
            if (du*du+dv*dv)**.5<d/2+5:bad+=1;print('У ВЫРЕЗА',p.code,p.name,h,c)
        for g in hs[k+1:]:
            r=((u-g[1])**2+(v-g[2])**2)**.5
            if r<(d+g[3])/2+2:bad+=1;print('ОТВЕРСТИЯ',p.code,p.name,h,g)
        if h[4] and h[4]>p.t-2:bad+=1;print('ГЛУБИНА',p.code,h)
    for e in(q for q in p.ops if q[0]=='end'):
        for c in cs:
            if e[1] in'LR' and c[1]-e[3]/2-3<e[2]<c[3]+e[3]/2+3:
                g=c[0] if e[1]=='L' else p.w-c[2]
                if g<e[4]+4:bad+=1;print('ТОРЕЦ В ВЫРЕЗ',p.code,e,c)
# соединения независимо: каждое сквозное/штоковое отверстие боковины смотрит в центр торца, у которого есть ответное
nj=0
for s in A:
    if s.kind!='S' or s.side not in'LR':continue
    for h in s.ops:
        if h[0]!='hole' or h[6] not in('евровинт 7×50','евровинт 5×40','шток эксцентрика','шкант'):continue
        y=s.y-h[1];z=s.z+h[2];xf=s.x+T if s.side=='L' else s.x;ok=False
        for p in A:
            if p.cab!=s.cab or p.kind=='S':continue
            xe=p.x if s.side=='L' else p.x+p.w
            if abs(xe-xf)>.6:continue
            for e in p.ops:
                if e[0]=='end' and e[1]==s.side:
                    pc=(p.y-e[2],p.z+p.t/2) if p.kind=='H' else (p.y-p.t/2,p.z+e[2])
                    if abs(pc[0]-y)<.05 and abs(pc[1]-z)<.05:ok=True
        nj+=1
        if not ok:bad+=1;print('НЕТ ПАРЫ',s.code,h)
for d in A:                                   # петли: чашка напротив планки
    for h in d.ops:
        if h[0]=='hole' and h[6]=='чашка петли':
            z=d.z+h[2];sd=[s for s in A if s.cab==d.cab and s.kind=='S' and any(q[0]=='hole' and q[6]=='планка петли' and abs(s.z+q[2]+16-z)<.05 for q in s.ops)]
            nj+=1
            if not sd:bad+=1;print('ПЕТЛЯ',d.code,h)
rn=0                                          # направляющие: ось на боку ящика = ось на боковине
for s in A:
    if ': бок' in s.name:
        zs={round(s.z+h[2],2) for h in s.ops if h[0]=='hole' and h[6]=='направляющая'}
        cs={round(q.z+h[2],2) for q in A if q.cab==s.cab and q.name in('Бок левый','Бок правый') and q.side==s.side for h in q.ops if h[0]=='hole' and h[6]=='направляющая'}
        rn+=1
        if not zs<=cs:bad+=1;print('НАПРАВЛЯЮЩАЯ',s.code,zs,cs)
bl=[p.code for p in A if 'Стойка' in p.name];print('вертикальные стойки:',bl or 'нет')
for m in globals().get('own_checks',list)():bad+=1;print('СВОЯ ПРОВЕРКА',m)
print('деталей',len(A),'видов',len({p.code for p in A}),'соединений проверено',nj,'ошибок',bad)

import sys;sys.exit(bool(bad))
