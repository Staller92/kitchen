"""Рендер: python3 go.py ВИД ШИРИНА ВЫСОТА СЭМПЛЫ ФАЙЛ.png [экспозиция] [day]
ВИД: a общий план, b крупно витрина и мойка. Нужен модуль bpy (Blender 5.x)."""
import sys,time,os
HERE=os.path.dirname(os.path.abspath(__file__))
DAY=len(sys.argv)>7 and sys.argv[7]=='day'
view,W_,H_,spp,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
exec(open(os.path.join(HERE,'scene.py')).read())
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.75,.85,1,1);bg.inputs[1].default_value=.02
if view[0]=='a':
    table();pendant(2.68,2.37,1.74);pendant(3.22,2.37,1.74);chair_(3.02,1.80,math.pi+.05)
if DAY:
    bg.inputs[1].default_value=.35
    area(W+.05,3.6,1.45,2.2,2.3,210,(.86,.93,1),(math.pi/2,0,math.pi/2)) # окно справа
    area(W+.12,1.1,1.3,.9,2.0,12,(.86,.93,1),(math.pi/2,0,math.pi/2))
    area(.8,5.6,2.3,4,2,45,(1,.97,.93),(-.7,0,0))
else:
    area(1.2,5.4,2.6,3.0,1.6,120,(1,.88,.74),(-.55,0,0))
    area(-1.6,3.2,2.65,.9,.9,16,(1,.86,.70),(0,0,0))
if view[0]=='a':cam((.55,4.45,1.36),(2.06,0,1.36),24.5,(0,-.012))
if view[0]=='b':cam((1.33,1.95,1.50),(2.37,0,1.50),25,(0,-.02))
S.view_settings.use_white_balance=not DAY
if not DAY:S.view_settings.white_balance_temperature=5150
S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=spp;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.012;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE'
cy.max_bounces=10;cy.diffuse_bounces=5;cy.glossy_bounces=5;cy.transmission_bounces=8;cy.transparent_max_bounces=12;cy.sample_clamp_indirect=6;cy.caustics_reflective=False;cy.caustics_refractive=False;cy.blur_glossy=.6
S.render.resolution_x=W_;S.render.resolution_y=H_;S.render.threads_mode='AUTO'
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(sys.argv[6]) if len(sys.argv)>6 else 0
S.render.image_settings.file_format='PNG';S.render.filepath=out;t0=time.time();bpy.ops.render.render(write_still=True);print('T',time.time()-t0)
