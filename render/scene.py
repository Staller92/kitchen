# Сцена итоговой кухни 3655 (раскладка как в src/model.py). Запускается из go.py.
import bpy,bmesh,math,sys,random,os
HERE=globals().get('HERE') or os.path.dirname(os.path.abspath(__file__))
from mathutils import Vector
random.seed(3)
# оси: x вправо, y_ = расстояние от задней стены к зрителю (в Blender -y), z вверх, метры
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;C=bpy.context.collection
def lin(h):
    h=h.lstrip('#');v=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(n,col='#808080',r=.5,m=0,**k):
    M=bpy.data.materials.new(n);M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=lin(col);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return M
def bump(M,scale,st,dist=.001,kind='ShaderNodeTexNoise'):
    t=M.node_tree;n=t.nodes.new(kind);n.inputs['Scale'].default_value=scale;c=t.nodes.new('ShaderNodeTexCoord');b=t.nodes.new('ShaderNodeBump')
    b.inputs['Strength'].default_value=st;b.inputs['Distance'].default_value=dist
    t.links.new(c.outputs['Object'],n.inputs['Vector']);t.links.new(n.outputs[0],b.inputs['Height']);t.links.new(b.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
def img(M,f,sx,sy,rough=None,plane='xz',off=(0,0),rot=0):
    t=M.node_tree;i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(os.path.join(HERE,f))
    g=t.nodes.new('ShaderNodeNewGeometry');s=t.nodes.new('ShaderNodeSeparateXYZ');c=t.nodes.new('ShaderNodeCombineXYZ');mp=t.nodes.new('ShaderNodeMapping')
    t.links.new(g.outputs['Position'],s.inputs[0]);a,b={'xz':('X','Z'),'xy':('X','Y')}[plane]
    if rot:a,b=b,a
    def src(k):
        if plane=='xy' and k=='Y':
            q=t.nodes.new('ShaderNodeMath');t.links.new(s.outputs['Y'],q.inputs[0]);t.links.new(s.outputs['Z'],q.inputs[1]);return q.outputs[0]
        return s.outputs[k]
    t.links.new(src(a),c.inputs[0]);t.links.new(src(b),c.inputs[1]);t.links.new(c.outputs[0],mp.inputs[0])
    mp.inputs['Scale'].default_value=(1/sx,1/sy,1);mp.inputs['Location'].default_value=(*off,0)
    t.links.new(mp.outputs[0],i.inputs[0]);p=t.nodes['Principled BSDF'];t.links.new(i.outputs[0],p.inputs['Base Color'])
    if rough:
        r=t.nodes.new('ShaderNodeMapRange');r.inputs[3].default_value=rough[0];r.inputs[4].default_value=rough[1]
        t.links.new(i.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],p.inputs['Roughness'])
    return i,c
def brick(M,w,h,mort,c_m,base=None,var=.03,plane='xz',bumpst=.6,off=.5):
    t=M.node_tree;p=t.nodes['Principled BSDF'];b=t.nodes.new('ShaderNodeTexBrick');g=t.nodes.new('ShaderNodeNewGeometry')
    s=t.nodes.new('ShaderNodeSeparateXYZ');c=t.nodes.new('ShaderNodeCombineXYZ');t.links.new(g.outputs['Position'],s.inputs[0])
    if plane=='wall':
        ad=t.nodes.new('ShaderNodeMath');t.links.new(s.outputs['X'],ad.inputs[0]);t.links.new(s.outputs['Y'],ad.inputs[1]);t.links.new(ad.outputs[0],c.inputs[0]);t.links.new(s.outputs['Z'],c.inputs[1])
    else:t.links.new(s.outputs['X'],c.inputs[0]);t.links.new(s.outputs['Y'],c.inputs[1])
    t.links.new(c.outputs[0],b.inputs[0]);b.offset=off
    b.inputs['Scale'].default_value=1;b.inputs['Brick Width'].default_value=w;b.inputs['Row Height'].default_value=h;b.inputs['Mortar Size'].default_value=mort;b.inputs['Mortar Smooth'].default_value=.3
    b.inputs['Mortar'].default_value=lin(c_m)
    if base is None:
        v=lin('#ffffff');b.inputs['Color1'].default_value=(1-var,)*3+(1,);b.inputs['Color2'].default_value=(1+var,)*3+(1,)
        mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1
        lk=p.inputs['Base Color'].links[0].from_socket;t.links.new(lk,mx.inputs[6]);t.links.new(b.outputs[0],mx.inputs[7]);t.links.new(mx.outputs[2],p.inputs['Base Color'])
    else:
        a=lin(base);b.inputs['Color1'].default_value=tuple(x*(1-var) for x in a[:3])+(1,);b.inputs['Color2'].default_value=a;t.links.new(b.outputs[0],p.inputs['Base Color'])
    bu=t.nodes.new('ShaderNodeBump');bu.invert=True;bu.inputs['Strength'].default_value=bumpst;bu.inputs['Distance'].default_value=.002;t.links.new(b.outputs['Fac'],bu.inputs['Height'])
    if kindnoise:=(plane=='wall'):
        n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=9;b2=t.nodes.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.12;b2.inputs['Distance'].default_value=.01
        t.links.new(g.outputs['Position'],n.inputs[0]);t.links.new(n.outputs[0],b2.inputs['Height']);t.links.new(b2.outputs[0],bu.inputs['Normal'])
    t.links.new(bu.outputs[0],p.inputs['Normal'])
def em(n,col,s):
    M=bpy.data.materials.new(n);M.use_nodes=True;t=M.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');o=t.nodes.new('ShaderNodeOutputMaterial')
    e.inputs[0].default_value=lin(col);e.inputs[1].default_value=s;t.links.new(e.outputs[0],o.inputs[0]);return M
wall=mat('wall','#e9e4dd',.85);bump(wall,160,.08,.0006)
ceilm=mat('ceil','#efebe5',.9)
front=mat('front','#d2c6b4',.42);bump(front,420,.05,.0004)
white=mat('carc','#f0eee9',.45)
blk=mat('blk','#17171a',.38,.6);dark=mat('dark','#050506',.6)
gl=mat('oven','#08080a',.07,0,Coat_Weight=1.0,Coat_Roughness=.03)
steel=mat('steel','#d2d2d0',.30,1);chrome=mat('chrome','#e6e6e6',.07,1);brass=mat('brass','#c49a4a',.22,1)
top=mat('top','#9a968f',.45);img(top,'top.png',1.6,1.6,(.36,.52),'xy')
flo=mat('floor','#777777',.4);img(flo,'floor.png',2.6,2.6,(.5,.28),'xy');brick(flo,.6,.3,.0022,'#8d8b88',None,.05,'xy',.35)
lam=mat('lam','#b08a60',.42);img(lam,'lam.png',1.95,1.95,(.5,.34),'xy')
oak=mat('oak','#c09060',.45);img(oak,'oak.jpg',.75,1.7,(.55,.36),'xz',(.1,.33),1)
oaks=mat('oaks','#c09060',.45);img(oaks,'oak.jpg',.75,1.7,(.55,.36),'xy',(.4,.1),1)
brd=mat('brd','#c09060',.5);img(brd,'oak.jpg',.62,1.3,(.6,.45),'xz',(.3,.2),0)
brd2=mat('brd2','#c09060',.5);i_,_c=img(brd2,'oak.jpg',.62,1.3,(.6,.45),'xz',(.55,.6),1)
tab=mat('tab','#c09060',.3);img(tab,'oak.jpg',.9,2.0,(.4,.22),'xy',(.2,.0),1)
bt=mat('btile','#f1eee7',.13,0,Coat_Weight=.3,Coat_Roughness=.08);brick(bt,.2,.1,.0018,'#cfcac1','#f1eee7',.035,'wall',.7)
cur=mat('cur','#365a68',.85,0,Sheen_Weight=.6,Sheen_Roughness=.4)
cer=mat('cer','#f3efe7',.18);cerb=mat('cerb','#cdbfa9',.35);cerd=mat('cerd','#4a4b4c',.4)
leaf=mat('leaf','#5d7550',.55);org=mat('org','#e08a2a',.4);bump(org,300,.2,.0008);bot=mat('bot','#2c3a1c',.08,0,Transmission_Weight=.6)
chair=mat('chair','#efece6',.35);seat=mat('seat','#2b3550',.9,0,Sheen_Weight=.4)
def glass(n,col='#ffffff',r=0):
    M=mat(n,col,r,0,Transmission_Weight=1.0,IOR=1.5);t=M.node_tree;p=t.nodes['Principled BSDF'];o=t.nodes['Material Output'];lp=t.nodes.new('ShaderNodeLightPath');tr=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader')
    tr.inputs[0].default_value=(.94,.95,.95,1);t.links.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]);t.links.new(p.outputs[0],mx.inputs[1]);t.links.new(tr.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o.inputs[0]);return M
gpan=glass('pane');gware=glass('ware');thin=gware.node_tree
# тонкое стекло витрины: прозрачность + отражение без преломления
t=gpan.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');tr=t.nodes.new('ShaderNodeBsdfTransparent');gy=t.nodes.new('ShaderNodeBsdfGlossy');gy.inputs['Roughness'].default_value=0;lw=t.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;pw=t.nodes.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=5;t.links.new(lw.outputs['Facing'],pw.inputs[0]);fr=t.nodes.new('ShaderNodeMath');fr.operation='MULTIPLY_ADD';fr.inputs[1].default_value=.9;fr.inputs[2].default_value=.035;t.links.new(pw.outputs[0],fr.inputs[0]);mx=t.nodes.new('ShaderNodeMixShader')
t.links.new(fr.outputs[0],mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(gy.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o.inputs[0])
t=gware.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');tr=t.nodes.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.965,.975,.975,1);gy=t.nodes.new('ShaderNodeBsdfGlossy');gy.inputs['Roughness'].default_value=.02;fr=t.nodes.new('ShaderNodeLayerWeight');fr.inputs[0].default_value=.28;mx=t.nodes.new('ShaderNodeMixShader')
t.links.new(fr.outputs['Facing'],mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(gy.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o.inputs[0])
def obj(n,me,m):
    ob=bpy.data.objects.new(n,me);C.objects.link(ob);me.materials.append(m);return ob
def box(x0,x1,y0,y1,z0,z1,m,bv=0,n='b'):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);sx,sy,sz=x1-x0,y1-y0,z1-z0
    for v in bm.verts:v.co=(v.co.x*sx,v.co.y*sy,v.co.z*sz)
    me=bpy.data.meshes.new(n);bm.to_mesh(me);bm.free();ob=obj(n,me,m);ob.location=((x0+x1)/2,-(y0+y1)/2,(z0+z1)/2)
    if bv:
        b=ob.modifiers.new('b','BEVEL');b.width=bv;b.segments=2;b.limit_method='NONE';ob.modifiers.new('w','WEIGHTED_NORMAL')
        for p in me.polygons:p.use_smooth=True
    return ob
def moved(before,dx,dz=0):
    """сдвинуть всё, что создано после снимка before"""
    for o in set(C.objects)-before:o.location.x+=dx;o.location.z+=dz
def lathe(pr,m,x,y,z,seg=48,rib=0,s=1,ribn=0):
    vs=[];fs=[];n=len(pr)
    for i in range(seg):
        a=2*math.pi*i/seg
        for r,h in pr:
            k=1+rib*math.cos(ribn*a) if ribn else 1
            vs.append((r*s*k*math.cos(a),r*s*k*math.sin(a),h*s))
    for i in range(seg):
        for j in range(n-1):
            a,b=i*n+j,((i+1)%seg)*n+j;fs.append((a,b,b+1,a+1))
    me=bpy.data.meshes.new('l');me.from_pydata(vs,[],fs);me.update();ob=obj('l',me,m);ob.location=(x,-y,z)
    for p in me.polygons:p.use_smooth=True
    return ob
def tube(pts,r,m,cyc=False):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;c.use_fill_caps=True;s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(q[0],-q[1],q[2],1)
    s.use_smooth=True;ob=bpy.data.objects.new('c',c);C.objects.link(ob);c.materials.append(m);return ob
DAY=globals().get('DAY',False)
W=3.68
# ---------- комната
box(0,W,-.1,0,0,2.75,bt)                      # задняя стена: плитка
box(W,W+.2,-.1,.62,.0,1.56,bt);box(W,W+.2,-.1,.62,1.56,2.75,wall)
box(-.9,0,-.1,.835,0,2.75,wall,.004)          # колонна слева
box(-.9,.012,.835,.847,0,.08,chair,.003)      # плинтус
box(0,.012,.62,.835,0,.08,chair,.003)
box(-3,-2.2,-3,-.1,0,2.75,wall)
box(-2.6,-.9,-2.2,-2.1,0,2.75,wall)
box(0,W+.2,-.1,.835,2.54,2.76,ceilm,.002)     # опущенный потолок
box(-3,8,-3,6.5,2.73,2.85,ceilm)
box(0,W+.6,-.1,6.5,-.05,0,flo)
box(-3,-.004,-3,6.5,-.05,0,lam);box(-.006,.002,.835,6.5,-.02,.001,chair)
box(-3,8,6.5,6.6,0,2.75,wall);box(-3.1,-3,-3,6.6,0,2.75,wall)
box(W-.16,W+.35,1.62,1.95,0,2.73,wall,.004)   # белый простенок между окнами
box(W,W+.2,.62,1.62,2.32,2.75,wall)
box(W,W+.2,1.95,6.5,2.5,2.75,wall);box(W,W+.2,4.9,6.5,0,2.75,wall)
def curtain(y0,y1,x,z0,z1,m,wv,am):
    n=int((y1-y0)*160);vs=[];fs=[];rows=8
    ph=[random.uniform(-.5,.5) for _ in range(400)]
    for j in range(rows+1):
        z=z1+(z0-z1)*j/rows;k=.75+.35*j/rows
        for i in range(n+1):
            y=y0+(y1-y0)*i/n;u=(y-y0)/wv;p=ph[int(u)]*(1-(u%1))+ph[int(u)+1]*(u%1)
            vs.append((x+am*k*math.sin(2*math.pi*u+p)+.3*am*math.sin(5*u+j*.12),-(y+.012*math.sin(4*math.pi*u)),z))
    for j in range(rows):
        for i in range(n):
            a=j*(n+1)+i;fs.append((a,a+1,a+n+2,a+n+1))
    me=bpy.data.meshes.new('cu');me.from_pydata(vs,[],fs);me.update();ob=obj('cu',me,m)
    for p in me.polygons:p.use_smooth=True
    ob.modifiers.new('s','SOLIDIFY').thickness=.003
curtain(.80,1.55,W-.05,.03,2.48,cur,.115,.035)
curtain(2.0,2.55,W-.10,.03,2.62,cur,.095,.05)
# ---------- нижний ряд
YF=.60;G=.0016
box(.0,.6-.0015,.02,.49,.0,.117,front)
box(.6,W,.02,.49,0,.117,front)                 # цоколь
box(.6,1.44,.02,.56,.12,.835,dark);box(1.96,W,.02,.56,.12,.835,dark);box(1.44,1.96,.02,.56,.12,.70,dark)                # корпус в тени
def fr_(x0,x1,z0,z1,y=YF,m=front):return box(x0+G,x1-G,y-.018,y,z0+G,z1-G,m,.0011,'front')
box(.6,W,.535,.562,.832,.872,blk)             # Gola под столешницей
box(.6,W,.555,.575,.826,.8325,blk,.001)
for a,b in((.6,1.2),(1.2,1.4),(1.4,1.7),(1.7,2.0),(3.4,3.6)):fr_(a,b,.12,.836)
fr_(3.6,W+.0015,.12,.836)
fr_(2.0,2.8,.496,.836);fr_(2.0,2.8,.12,.466)
box(2.0,2.8,.535,.562,.457,.502,blk);box(2.0,2.8,.555,.575,.4905,.4965,blk,.001)
fr_(2.8,3.4,.742,.836)
# духовка
_b=set(C.objects)
box(2.653,3.247,.05,.598,.106,.707,gl,.002)
box(2.655,3.245,.598,.603,.106,.608,gl,.0025);box(2.655,3.245,.598,.601,.614,.705,gl,.002)
tube([(2.72,.64,.568),(3.18,.64,.568)],.0075,steel)
for x in(2.74,3.16):tube([(x,.603,.568),(x,.64,.568)],.005,steel)
for x in(2.80,3.10):
    o=lathe([(0,.022),(.017,.022),(.019,.019),(.019,0)],steel,0,0,0,40);o.rotation_euler=(math.pi/2,0,0);o.location=(x,-.601,.66)
box(2.915,2.985,.6011,.6014,.648,.672,em('disp','#ffb070',1.2) if False else em('disp','#dfe9ff',1.0))
moved(_b,.15,.032)
# столешница с вырезом под мойку
sx0,sx1,sy0,sy1=1.455,1.945,.10,.50
for a in((.6,sx0,0,.615),(sx1,W,0,.615),(sx0,sx1,0,sy0),(sx0,sx1,sy1,.615)):box(*a,.872,.910,top)
# мойка сталь
box(sx0-.012,sx0+.012,sy0-.012,sy1+.012,.9095,.9125,steel,.001);box(sx1-.012,sx1+.012,sy0-.012,sy1+.012,.9095,.9125,steel,.001)
box(sx0+.012,sx1-.012,sy0-.012,sy0+.012,.9095,.9125,steel,.001);box(sx0+.012,sx1-.012,sy1-.012,sy1+.012,.9095,.9125,steel,.001)
for a in((sx0,sx0+.010,sy0,sy1),(sx1-.010,sx1,sy0,sy1),(sx0+.010,sx1-.010,sy0,sy0+.010),(sx0+.010,sx1-.010,sy1-.010,sy1)):box(*a,.7225,.9093,steel)
lathe([(0,.002),(.03,.002),(.042,.004),(.045,.0)],chrome,1.70,.30,.7222)
box(sx0,sx1,sy0,sy1,.715,.722,steel)
# смеситель чёрный
fx,fy=1.70,.055
lathe([(0,.0),(.027,0),(.027,.008),(.02,.012),(.0195,.17),(.0,.17)],blk,fx,fy,.91)
P=[(fx,fy,1.05),(fx,fy,1.25)]+[(fx,fy+.075-.075*math.cos(a),1.25+.075*math.sin(a)) for a in[math.pi*i/16 for i in range(1,17)]]+[(fx,fy+.15,1.20)]
tube(P,.0115,blk);tube([(fx+.018,fy,1.0),(fx+.075,fy+.0,1.035)],.006,blk)
# индукция
box(2.815,3.385,.06,.56,.910,.9145,gl,.0018)
# ---------- холодильник
def fd(x0,x1,z0,z1):return fr_(x0,x1,z0,z1,.60)
box(.0,.6,.02,.58,.12,2.5,front);fd(.0,.6,.12,.808);fd(.0,.6,.812,2.119)
fd(0,.3,2.122,2.499);fd(.3,.6,2.122,2.499)
box(.40,.52,.598,.618,.806,.812,blk,.001);box(.40,.52,.612,.618,.796,.822,blk,.001)
box(.06,.54,.488,.492,.02,.078,blk,.001)
for i in range(7):box(.075,.525,.492,.4935,.026+i*.0072,.0295+i*.0072,dark)
# ---------- верхний ряд
YU=.339;ZB,ZT=1.51,2.5
for a,b in((.6,2.0),(2.8,W)):box(a,b,.0,YU-.02,ZB,ZT,front)
def ud(a,b):return fr_(a,b,ZB-.015,ZT-.001,YU)
for a,b in((.6,1.0),(1.0,1.4),(1.4,1.7),(1.7,2.0),(2.8,3.1),(3.1,3.4),(3.4,3.6)):ud(a,b)
ud(3.6,W+.0015)
box(.6,W+.001,.0,YU,2.5005,2.54,front,.0008);box(0,.6,.0,.6,2.5005,2.54,front,.0008) # планка до потолка
box(2.843,3.357,.04,.323,1.5045,1.511,steel,.001)   # вытяжка Elica Lane, видна снизу
# витрина
vx0,vx1=2.0,2.8
box(vx0,vx0+.018,.0,YU-.022,ZB,ZT,white);box(vx1-.018,vx1,.0,YU-.022,ZB,ZT,white)
box(vx0,vx1,0,YU-.022,ZB,ZB+.018,white);box(vx0,vx1,0,YU-.022,ZT-.018,ZT,white)
box(vx0+.018,vx1-.018,.016,.019,ZB+.018,ZT-.018,oak)
vm=(vx0+vx1)/2                                        # без вертикальной стойки
SH=[ZB+.018,ZB+.34,ZB+.665]
for z in SH[1:]:
    box(vx0+.0185,vx1-.0185,.02,YU-.045,z-.018,z,oaks,.0006)
def alu(a,b):
    z0,z1=ZB-.015,ZT-.001;a+=G;b-=G;w=.020;y0,y1=YU-.02,YU
    box(a,a+w,y0,y1,z0,z1,blk,.0008);box(b-w,b,y0,y1,z0,z1,blk,.0008);box(a+w,b-w,y0,y1,z0,z0+w,blk,.0008);box(a+w,b-w,y0,y1,z1-w,z1,blk,.0008)
    box(a+w,b-w,YU-.012,YU-.0115,z0+w,z1-w,gpan)
alu(vx0,vm);alu(vm,vx1)
LED=em('led','#ffe3c4',34 if not DAY else 26)
for x in(vx0+.0185,vx1-.0235):box(x,x+.005,.262,.272,ZB+.03,ZT-.03,LED)
# подсветка столешницы
UL=em('ul','#ffe1bf',62 if not DAY else 40);box(.62,2.78,.262,.274,ZB-.0085,ZB-.007,UL);box(.61,2.79,.255,.281,ZB-.007,ZB,blk)
# споты
SP=em('sp','#ffeedd',1.5 if DAY else 60)
for x in(.55,1.42,2.29,3.16):
    lathe([(.028,0),(.043,-.003),(.045,0)],steel,x,.715,2.54,40);lathe([(0,-.0005),(.028,-.0005)],SP,x,.715,2.54,32)
    l=bpy.data.lights.new('s','SPOT');l.energy=0 if DAY else 40;l.color=(1,.84,.66);l.spot_size=1.75;l.spot_blend=.9;l.shadow_soft_size=.03;o=bpy.data.objects.new('s',l);o.location=(x,-.715,2.53);C.objects.link(o)
# ---------- посуда и декор
def plate(x,y,z,r=.105,n=1,m=cer):
    for i in range(n):lathe([(0,.003),(r*.62,.003),(r*.98,.017),(r,.0185),(r*.98,.0145),(r*.6,0),(0,0)],m,x,y,z+i*.0075)
def bowl(x,y,z,r=.065,n=1,m=cer):
    for i in range(n):lathe([(0,.004),(r*.55,.008),(r*.92,.045),(r,.062),(r*.97,.0625),(r*.88,.045),(r*.5,.003),(r*.45,0),(0,0)][:],m,x,y,z+i*.021)
def cup(x,y,z,m=cer,r=.038,h=.085):
    lathe([(0,.005),(r*.9,.006),(r,.02),(r,h),(r-.003,h),(r-.004,.02),(0,.009)],m,x,y,z);tube([(x+r*.95,y,z+h*.8)]+[(x+r+.024*math.sin(a),y,z+h*.5+h*.3*math.cos(a)) for a in[math.pi*i/10 for i in range(1,10)]]+[(x+r*.95,y,z+h*.2)],.0042,m)
def wine(x,y,z,s=1):lathe([(0,.0),(.034,.0012),(.033,.003),(.006,.007),(.0036,.02),(.0036,.085),(.012,.095),(.034,.118),(.040,.145),(.036,.18),(.031,.20),(.0302,.20),(.035,.18),(.039,.145),(.033,.1185),(.010,.097),(0,.095)],gware,x,y,z,48,s=s)
def tumb(x,y,z):lathe([(0,0),(.030,0),(.034,.10),(.0325,.10),(.0285,.006),(0,.006)],gware,x,y,z)
_b=set(C.objects);a,b,c=SH
plate(1.965,.15,a,.105,6);plate(2.12,.17,a,.08,5,cerb);bowl(2.36,.15,a,.068,4);bowl(2.52,.16,a,.062,3,cerb)
cup(1.93,.17,b);cup(2.03,.15,b,cerb);cup(2.135,.17,b)
for x,y in((2.33,.12),(2.42,.17),(2.51,.12),(2.585,.19)):tumb(x,y,b)
for x,y in((1.93,.13),(2.02,.18),(2.11,.13),(2.19,.19)):wine(x,y,c)
lathe([(0,0),(.045,0),(.062,.05),(.055,.11),(.022,.16),(.02,.20),(.024,.21),(.02,.21),(.017,.165),(0,.15)],cerd,2.38,.15,c);bowl(2.54,.16,c,.06,2,cer)
moved(_b,.15)
# столешница: доска, масло, растение, апельсины
_b=set(C.objects)
o=box(0,.27,0,.02,0,.40,brd,.006);o.location=(2.33,-.052,.91+.203);o.rotation_euler=(-.13,0,0)
o=lathe([(0,0),(.15,0),(.153,.006),(.15,.018),(0,.018)],brd2,0,0,0,64);o.rotation_euler=(math.pi/2-.16,0,0);o.location=(2.52,-.065,.91+.155)
lathe([(0,0),(.030,0),(.031,.004),(.031,.15),(.024,.18),(.0125,.205),(.0125,.25),(0,.25)],bot,2.09,.09,.91);lathe([(0,0),(.013,0),(.013,.03),(0,.03)],blk,2.09,.09,1.158)
lathe([(0,0),(.028,0),(.028,.085),(.024,.09),(0,.09)],cer,2.005,.10,.91)
moved(_b,.15)
lathe([(0,.0),(.055,.0),(.066,.04),(.07,.11),(.066,.115),(.062,.11),(.05,.09),(0,.09)],cerb,.86,.17,.91)
for i in range(46):
    a=random.uniform(0,6.28);l=random.uniform(.10,.25);el=random.uniform(.5,1.35);bx,by=.86+.02*math.cos(a),.17+.02*math.sin(a)
    ex,ey,ez=bx+l*math.cos(a)*math.cos(el),max(.02,by+l*math.sin(a)*math.cos(el)),1.0+l*math.sin(el);tube([(bx,by,1.0),((bx+ex)/2,(by+ey)/2,1.0+(ez-1.0)*.62),(ex,ey,ez)],.0011,leaf)
    for t_ in(.55,.75,.95):
        px,py,pz=bx+(ex-bx)*t_,by+(ey-by)*t_,1.0+(ez-1.0)*t_;bm=bmesh.new();bmesh.ops.create_circle(bm,cap_ends=True,segments=10,radius=.013);me=bpy.data.meshes.new('lf');bm.to_mesh(me);bm.free();q=obj('lf',me,leaf);q.location=(px,-py,pz);q.scale=(1,.62,1);q.rotation_euler=(random.uniform(-.9,.9),random.uniform(-.9,.9),random.uniform(0,6.28))
def orange(x,y,z,r=.036):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,-y,z),segments=40,ring_count=24);q=bpy.context.object;q.data.materials.append(org)
    for p in q.data.polygons:p.use_smooth=True
# ---------- стол, лампы, стулья
tx0,tx1,ty0,ty1=2.35,3.50,2.02,2.72
def table():
    box(tx0,tx1,ty0,ty1,.722,.75,tab,.008)
    for x in(tx0+.10,tx1-.10):
        for y in(ty0+.09,ty1-.09):
            o=lathe([(0,0),(.013,0),(.022,.722),(0,.722)],tab,x,y,0,24)
    bowl_=lathe([(0,.004),(.06,.006),(.12,.045),(.135,.075),(.131,.076),(.115,.047),(.055,.0),(0,.0)],cerd,2.95,2.34,.75,64)
    for dx,dy,dz in((0,0,.045),(.062,.02,.055),(-.055,.035,.054),(-.01,-.064,.055),(.02,.02,.105)):orange(2.95+dx,2.34+dy,.75+dz)
def chair_(x,y,rot):
    pts=[];w=.21;e=bpy.data.objects.new('ch',None);C.objects.link(e);b0=set(C.objects)
    for sx in(-1,1):
        box(sx*w-.017,sx*w+.017,-.21,-.176,0,.45,chair,.005);box(sx*w-.017,sx*w+.017,.176,.21,0,.93,chair,.005)
        box(sx*w-.012,sx*w+.012,-.18,.18,.40,.44,chair,.003);box(sx*w-.01,sx*w+.01,-.18,.18,.16,.185,chair,.003)
    for y_ in(-.193,.193):box(-w,w,y_-.012,y_+.012,.40,.44,chair,.003)
    box(-w,w,.181,.205,.85,.93,chair,.006);box(-w,w,.183,.203,.50,.535,chair,.004);box(-.225,.225,-.215,.175,.445,.485,seat,.016)
    L=math.hypot(2*w,.32)
    for s_ in(-1,1):
        o=box(-L/2,L/2,.186,.200,-.012,.012,chair,.003);o.location=(0,-.193,.692);o.rotation_euler=(0,s_*math.atan2(.32,2*w),0)
    for o in set(C.objects)-b0:o.parent=e
    e.location=(x,-y,0);e.rotation_euler=(0,0,rot)
pend=mat('pend','#fff6ea',.35,0,Transmission_Weight=.35,Emission_Color=lin('#ffdcb0'),Emission_Strength=.0 if DAY else 2.6)
def pendant(x,y,z):
    pr=[(.045,.115)]+[(.045+.062*math.sin(math.pi*t)**.55,.115-.19*t) for t in[i/20 for i in range(1,20)]]+[(.045,-.075),(0,-.075)]
    lathe(pr,pend,x,y,z,216,.014,1,36);lathe([(0,0),(.03,0),(.03,.02),(.0165,.026),(.0165,.115),(0,.118)],brass,x,y,z+.112);tube([(x,y,z+.225),(x,y,2.73)],.0025,blk)
    l=bpy.data.lights.new('p','POINT');l.energy=0 if DAY else 10;l.color=(1,.84,.66);l.shadow_soft_size=.09;o=bpy.data.objects.new('p',l);o.location=(x,-y,z-.13);C.objects.link(o)
def area(x,y,z,sx,sy,e,col,rot):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=col;o=bpy.data.objects.new('a',l);o.location=(x,-y,z);o.rotation_euler=rot;C.objects.link(o);o.visible_camera=False;return o
def cam(e,t,lens,sh=(0,0)):
    c=bpy.data.cameras.new('c');c.lens=lens;c.shift_x,c.shift_y=sh;c.dof.use_dof=False;o=bpy.data.objects.new('cam',c);C.objects.link(o);e=Vector((e[0],-e[1],e[2]));t=Vector((t[0],-t[1],t[2]));o.location=e;o.rotation_euler=(t-e).to_track_quat('-Z','Y').to_euler();S.camera=o
