# Один DXF на деталь, 1:1. python3 dxf.py ПАПКА [x]  (второй аргумент: только фасады с петлями)
import ezdxf,os,sys,unicodedata
asc=lambda s:unicodedata.normalize('NFKD',s.replace('ł','l').replace('Ł','L')).encode('ascii','ignore').decode()
from geom import *
out=sys.argv[1];only=sys.argv[2:]
os.makedirs(out,exist_ok=True)
def num(x):return f'{x:g}'.replace('.','_')
n=0
for code,(p,q) in uniq().items():
    H,E,C=prims(p)
    if only and not any(h[4]=='чашка петли' for h in H):continue
    d=ezdxf.new('R2000');d.header['$INSUNITS']=4;ms=d.modelspace()
    def L(nm,c):
        if nm not in d.layers:d.layers.add(nm,color=c)
        return{'layer':nm}
    pl=ms.add_lwpolyline([(x,y,b) for x,y,b in outline(p)],format='xyb',close=True,dxfattribs=L(f'OUTLINE_T{num(p.t)}',7))
    for x,y,dd,dep,tag,main in H:
        assert main,(code,tag)
        ms.add_circle((x,y),dd/2,dxfattribs=L(f'HOLE_D{num(dd)}_'+('THRU' if dep is None else f'Z{num(dep)}'),1 if dep is None else 5))
    for e,v,dd,dep,tag in E:
        a={'L':(0,v-dd/2,dep,v+dd/2),'R':(p.w-dep,v-dd/2,p.w,v+dd/2)}[e]
        ms.add_lwpolyline([(a[0],a[1]),(a[2],a[1]),(a[2],a[3]),(a[0],a[3])],close=True,dxfattribs=L(f'EDGE_DRILL_D{num(dd)}_L{num(dep)}',3))
    for c in C:
        if c[0]=='r':
            _,x0,y0,x1,y1,r,cf=c;b=.41421356
            pts=[(x0+r,y0,0),(x1-r,y0,b),(x1,y0+r,0),(x1,y1-r,b),(x1-r,y1,0),(x0+r,y1,b),(x0,y1-r,0),(x0,y0+r,b)] if r else [(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)]
            ms.add_lwpolyline(pts,format='xyb',close=True,dxfattribs=L('CUT_CONFIRM' if cf else 'CUT_THRU',6 if cf else 1))
        else:ms.add_circle((c[1],c[2]),c[3]/2,dxfattribs=L('CUT_CONFIRM' if c[4] else 'CUT_THRU',6 if c[4] else 1))
    if p.back:ms.add_lwpolyline([(0,0),(p.w,0),(p.w,p.h),(0,p.h)],close=True,dxfattribs=L(f'MILL_BACK_Z{num(p.back)}',4))
    S={'L':((-6,0),(-6,p.h)),'R':((p.w+6,0),(p.w+6,p.h)),'B':((0,-6),(p.w,-6)),'T':((0,p.h+6),(p.w,p.h+6))}
    for s in edgesides(p):ms.add_line(*S[s],dxfattribs=L('INFO_EDGEBAND',30))
    ms.add_text(asc(f'{code}  {NM[p.name]}  {p.w:g}x{p.h:g}x{p.t:g}  szt. {q}  {VN[view(p)[1]][1]}'),height=12,dxfattribs=L('INFO_TEXT',8)).set_placement((0,-40))
    a=d.audit();assert not a.has_errors
    d.saveas(f'{out}/{code}.dxf');n+=1
print(out,n)
