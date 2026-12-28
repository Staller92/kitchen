# Общая геометрия вида: стороны, контуры, координаты отверстий. Модель берётся из переменной MODEL (по умолчанию model.py).
import importlib,os
globals().update({k:v for k,v in vars(importlib.import_module(os.environ.get('MODEL','model'))).items() if not k.startswith('__')})
from tr import *
from collections import Counter,OrderedDict
LAT=lambda p:CB[p.cab][2]+p.code[p.code.index('-'):]
def uniq():
    d=OrderedDict()
    for p in A:d.setdefault(LAT(p),[p,0])[1]+=1
    return d
def view(p):
    """(зеркалить u, ключ стороны)"""
    if p.kind=='S':
        if ': бок' in p.name:return p.side=='L','out'
        return p.side=='R','in'
    fs={q[5] for q in p.ops if q[0]=='hole'}|({'back'} if p.back else set())
    if p.kind=='H':return ('low' in fs,'low' if 'low' in fs else 'up')
    return ('back' in fs,'back' if 'back' in fs else 'front')
VN={'in':('вид изнутри шкафа','widok od środka szafki'),'out':('вид снаружи ящика','widok od zewnątrz szuflady'),'up':('вид сверху, перед внизу','widok z góry, przód na dole'),'low':('вид снизу, перед внизу','widok od dołu, przód na dole'),'back':('вид с тыльной стороны','widok od tyłu'),'front':('вид спереди','widok z przodu')}
def outline(p):
    """контур с пазами под Gola: [(x,y,bulge)] в координатах вида"""
    ns=sorted((q for q in p.ops if q[0]=='notch'),key=lambda q:q[2]);b=.41421356;P_=[(0,0,0)]
    for q in ns:
        u1,v0,v1,r=q[3],q[2],q[4],q[5];P_+=[(0,v0,0),(u1-r,v0,b),(u1,v0+r,0)]
        if v1>=p.h-.01:P_+=[(u1,p.h,0)]
        else:P_+=[(u1,v1-r,b),(u1-r,v1,0),(0,v1,0)]
    if not ns or ns[-1][4]<p.h-.01:P_.append((0,p.h,0))
    P_+=[(p.w,p.h,0),(p.w,0,0)]
    if view(p)[0]:P_=[(p.w-x,y,-g) for x,y,g in P_]
    return P_
def prims(p):
    """отверстия и вырезы в координатах вида"""
    m,face=view(p);X=lambda u:p.w-u if m else u;H=[];E=[];C=[]
    for q in p.ops:
        if q[0]=='hole':
            _,u,v,d,dep,f,tag=q
            f2='in' if p.kind=='S' and f=='in' else f
            H.append((X(u),v,d,dep,tag,dep is None or f2==face or(p.kind!='S')))
        elif q[0]=='end':
            _,e,v,d,dep,tag=q
            if m and e in'LR':e='R' if e=='L' else 'L'
            E.append((e,v,d,dep,tag))
        elif q[0]=='cut':x=sorted((X(q[1]),X(q[3])));C.append(('r',x[0],q[2],x[1],q[4],q[5],q[6]))
        elif q[0]=='round':C.append(('c',X(q[1]),q[2],q[3],q[4]))
    return H,E,C
def edgesides(p):
    m=view(p)[0];M={'S':{'F':'L','R':'R','B':'B','T':'T'},'H':{'F':'B','L':'L','R':'R'},'F':{'L':'L','R':'R','B':'B','T':'T'}}[p.kind];o=[]
    for c in p.edges:
        s=M[c]
        if m and s in'LR':s='R' if s=='L' else 'L'
        o.append(s)
    return o
def cutsize(p):
    if p.mat==ST:return p.w,p.h
    e=EDGE.get(p.mat,0);s=edgesides(p);return round(p.w-e*sum(x in'LR' for x in s),1),round(p.h-e*sum(x in'BT' for x in s),1)
