# Экспорт деталей в GibLab XML (.project) для страницы "Import" в ViyarPro.
# Координаты: x от левого края, y от низа, мм, по чистовому размеру.
import sys
import time
import uuid
import xml.etree.ElementTree as ET
from geom import *

BAND = {'B': 'elb', 'T': 'elt', 'L': 'ell', 'R': 'elr'}
EDGE_TAG = {'L': ('bl', 'y'), 'R': ('br', 'y'), 'B': ('bt', 'x'), 'T': ('bb', 'x')}
TURN = {'L': 'T', 'T': 'R', 'R': 'B', 'B': 'L'}


def turned(p):
    return p.h > 2050          # длиннее ширины листа: повернуть вдоль


def n(v):
    return f'{round(float(v), 2):g}'


def program(p):
    holes, ends, _ = prims(p)
    W, H = p.w, p.h
    if turned(p):              # поворот на 90 градусов без отражения: (x, y) -> (y, w - x)
        holes = [(y, p.w - x, d, dep, t, m) for x, y, d, dep, t, m in holes]
        assert not ends
        W, H = p.h, p.w
    ends = [(s, v, 4.5 if d == 4 else d, dep, tag) for s, v, d, dep, tag in ends]   # VIYAR не сверлит торцевые Ø4
    if not holes and not ends:
        return None, 0
    r = ET.Element('program', dx=n(W), dy=n(H), dz=n(p.t))
    for d in sorted({h[2] for h in holes} | {e[2] for e in ends}):
        ET.SubElement(r, 'tool', name=f'D{n(d)}', d=n(d))
    for x, y, d, dep, tag, main in holes:
        ET.SubElement(r, 'bf', x=n(x), y=n(y), dp=n(p.t + 2 if dep is None else dep), ac='1', av='false', name=f'D{n(d)}')
    for s, v, d, dep, tag in ends:
        tag_, ax = EDGE_TAG[s]
        ET.SubElement(r, tag_, {'ver': '2', ax: n(v)}, dp=n(dep), ac='1', m='true', name=f'D{n(d)}')
    return '<?xml version="1.0" encoding="UTF-8"?>' + ET.tostring(r, encoding='unicode'), len(holes) + len(ends)


def build(items, title):
    now = str(int(time.time() * 1000))
    root = ET.Element('project', {'project.uuid': str(uuid.uuid4()), 'version': '21052101', 'costOperation': '0', 'costMaterial': '0', 'cost': '0', 'date': now, 'orderDate': now})
    ids = {'good': 0, 'part': 0, 'op': 0}

    def nxt(k):
        ids[k] += 1
        return str(ids[k])
    prod = ET.SubElement(root, 'good', typeId='product', count='1', id=nxt('good'), name=title, costMaterial='0', costOperation='0', cost='0')
    cut = nxt('good')
    ET.SubElement(root, 'good', typeId='tool.cutting', swSawthick='4.4', swSawthickDiv='-1', swPackageHeight='40', swMaxturns='6', swComplexBand='true', swTrimIncludeSaw='false', swSort='0', swSortInBand='3', swMinSizeBand='0', swMaxSizeBand='0', swMinPruning='0', swMaxLengthBand='0', id=cut)
    mats, bands = {}, {}
    for _, p, _q in items:
        if p.mat not in mats:
            mats[p.mat] = dict(t=p.t, good=nxt('good'), stock=nxt('part'), op=nxt('op'), parts=[])
        if p.edges and p.mat not in bands:
            bands[p.mat] = dict(t=EDGE[p.mat], tool=nxt('good'), good=nxt('good'), op=nxt('op'), parts=[], name=f'Okleina {n(EDGE[p.mat])}x{n(p.t + 4)} {MT[p.mat]}')
    xnc = []
    for code, p, q in items:
        pid = nxt('part')
        mats[p.mat]['parts'].append(pid)
        cw, ch = cutsize(p)
        fw, fh, sides = p.w, p.h, edgesides(p)
        if turned(p):
            cw, ch, fw, fh, sides = ch, cw, fh, fw, [TURN[s] for s in sides]
        a = dict(l=n(cw), w=n(ch), dl=n(fw), dw=n(fh), jl=n(cw), jw=n(ch), cl=n(cw), cw=n(ch), minusCount='0', count=str(q), usedCount='0', txt='true' if p.mat == OK_ else 'false', id=pid, name=f'{code} {NM[p.name]}')
        for s in sides:
            b = bands[p.mat]
            a[BAND[s]] = f"@operation#{b['op']}"
            a[BAND[s] + 'Mat'] = b['name']
            if pid not in b['parts']:
                b['parts'].append(pid)
        ET.SubElement(prod, 'part', a)
        prg, k = program(p)
        if prg:
            xnc.append((prg, k, pid))
    for b in bands.values():
        ET.SubElement(root, 'good', typeId='tool.edgeline', elRestSide='0', elMinSize='0', elWidthPreJoint='0', elCost='0', id=b['tool'])
    for m, v in mats.items():
        g = ET.SubElement(root, 'good', typeId='sheet', w='2070', l='2800', t=n(v['t']), count='0', cost='0', name=MT[m], id=v['good'])
        ET.SubElement(g, 'part', l='2800', w='2070', count='1000', usedCount='0', id=v['stock'])
    for m, b in bands.items():
        ET.SubElement(root, 'good', typeId='band', w=n(mats[m]['t'] + 4), t=n(b['t']), count='0', cost='0', name=b['name'], id=b['good'])
    for m, v in mats.items():
        o = ET.SubElement(root, 'operation', l='2800', w='2070', t=n(v['t']), tool1=cut, cFillRep='0.9', cCPF='0.9', cCostCut='0', cCostType='0', cSizeMode='1', cTrimL='10', cTrimW='10', cMinDimRegWaste1='400', cMinDimRegWaste2='100', cBusinessWaste='10', cTrimWaste='true', cSaveDrawCut='false', cMinDimDetail='0', cMaxPartsOnPattern='0', cCostByItem='false', cCostByItemRound='11', cPrefLargePacket='false', cCombiningParts='false', cGroupParts='0', cAllowanceWorkpiece='0', typeId='CS', costMaterial='0', costOperation='0', costTotal='0', printable='true', startNewPage='true', id=v['op'], csDirectCut='0', csTexture='true')
        ET.SubElement(o, 'material', id=v['good'], count='0')
        for i in v['parts'] + [v['stock']]:
            ET.SubElement(o, 'part', id=i)
    for i, b in enumerate(bands.values()):
        o = ET.SubElement(root, 'operation', elWastePRC='0', elCalcMat='true', elLength='0', tool1=b['tool'], elSymbol='ABCDEF'[i], elColor='#D2691E', elLineMark='0', elRoundMat='20', elRoundLength='20', elMinDimDetail='0', typeId='EL', costMaterial='0', costOperation='0', costTotal='0', printable='true', startNewPage='true', id=b['op'])
        ET.SubElement(o, 'material', id=b['good'], count='0')
        for j in b['parts']:
            ET.SubElement(o, 'part', id=j)
    for prg, k, pid in xnc:
        o = ET.SubElement(root, 'operation', program=prg, count='1', side='true', turn='0', mirHor='false', mirVert='true', bySizeDetail='true', priceBore='0', countBore=str(k), costBore='0', priceMill='0', countMill='0', costMill='0', priceCut='0', countCut='0', costCut='0', price='0', cost='0', typeId='XNC', costMaterial='0', costOperation='0', costTotal='0', printable='true', startNewPage='true', id=nxt('op'))
        ET.SubElement(o, 'part', id=pid)
    return root


if __name__ == '__main__':
    want = sys.argv[2:]
    skip = {GL, ST}
    items = [(c, p, q) for c, (p, q) in uniq().items() if p.mat not in skip and (not want or c in want)]
    root = build(items, 'Kuchnia 3655')
    ET.ElementTree(root).write(sys.argv[1], encoding='UTF-8', xml_declaration=True)
    print(sys.argv[1], 'деталей', sum(q for *_, q in items), 'видов', len(items))
    small = [c for c, p, q in items if max(p.w, p.h) < 200 and p.ops]
    print('короче 200 мм с присадкой:', small)
