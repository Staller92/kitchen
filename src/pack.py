# Список деталей CSV, README и zip с DXF. python3 pack.py ИМЯ ЗАГОЛОВОК  (папки dxf_all и dxf_hettich рядом)
import csv,zipfile,glob,os,sys,time
from geom import *
f=open('Lista_elementow.csv','w',encoding='utf-8-sig',newline='');w=csv.writer(f,delimiter=';')
n=lambda x:f'{x:g}'.replace('.',',')
w.writerow(['Kod','Nazwa','Название','Materiał','Sztuk','Szer. gotowa','Wys. gotowa','Grubość','Szer. cięcia','Wys. cięcia','Okleina lewa','Okleina prawa','Okleina dół','Okleina góra','Plik DXF','Uwagi'])
q_=0;ZIP=sys.argv[1]+'_DXF.zip';DATE=os.environ.get('DATE') or time.strftime('%d.%m.%Y');COUNT=len(glob.glob('dxf_all/*.dxf'));HC=len(glob.glob('dxf_hettich/*.dxf'))
for c,(p,q) in uniq().items():
    e=edgesides(p);cw,ch=cutsize(p);q_+=q;th=EDGE.get(p.mat,'')
    w.writerow([c,NM[p.name],p.name,MT[p.mat],q,n(p.w),n(p.h),n(p.t),n(cw),n(ch)]+[(n(th) if th else 'x') if s in e else '' for s in'LRBT']+[c+'.dxf',NT[p.note]])
f.close();print('CSV sztuk',q_,len(A))
HET='''DXF_fronty_Hettich    '''+str(HC)+''' frontów, zawiasy Hettich 52 x 5,5     /  замена фасадов, если петли Hettich
Wybrać jeden zestaw frontów. / Брать один из двух наборов фасадов. Blum: nie / нет.''' if HC else ''
PDF5='''
Przed cięciem sprawdzić listę na arkuszu 5 PDF.
До раскроя пройти список на листе 5 PDF.
''' if HC else ''
R=f'''{sys.argv[2]}   {DATE}

DXF: 1 plik = 1 element, skala 1:1, mm. Wymiary gotowe, z okleiną.
DXF: 1 файл = 1 деталь, масштаб 1:1, мм. Размеры чистовые, с кромкой.

DXF_Muller            {COUNT} plików, zawiasy Müller 45 x 9,5   /  все детали, петли Müller
{HET}

Warstwy / Слои:
OUTLINE_T18          kontur, grubość 18            контур, толщина 18
HOLE_D5_Z12          otwór Ø5, głębokość 12        отверстие Ø5, глубина 12
HOLE_D7_THRU         otwór Ø7 na wylot             отверстие Ø7 насквозь
EDGE_DRILL_D5_L35    wiercenie w czoło Ø5 x 35, w środku grubości (nie frezować)
                     сверление в торец Ø5 x 35, по середине толщины (не фрезеровать)
CUT_THRU             wycięcie na wylot             сквозной вырез
CUT_CONFIRM          wycięcie do sprawdzenia z szablonem urządzenia / вырез сверить с шаблоном техники
MILL_BACK_Z8         zebrać 8 mm z całego tyłu      снять 8 мм со всей тыльной стороны
INFO_...             opis i okleina, nie obrabiać  подписи и кромка, не обрабатывать
{PDF5}'''
open('README.txt','w',encoding='utf-8-sig').write(R)
z=zipfile.ZipFile(ZIP,'w',zipfile.ZIP_DEFLATED)
z.write('README.txt');z.write('Lista_elementow.csv')
for d,t in(('dxf_all','DXF_Muller'),('dxf_hettich','DXF_fronty_Hettich')):
    for g in sorted(glob.glob(d+'/*.dxf')):z.write(g,t+'/'+os.path.basename(g))
z.close();print(len(zipfile.ZipFile(ZIP).namelist()))
