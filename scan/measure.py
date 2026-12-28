"""Виды и основные размеры комнаты по скану.
    python3 measure.py ПАПКА_СКАНА ПАПКА_РЕЗУЛЬТАТА
Печатает размах скана и крупные плоскости по каждой оси; сохраняет план и четыре развёртки с сеткой 0,5 м.
Точные размеры отдельных мест: Scan.plane(ось, {ось: (от, до)}), границы взять с картинок."""
import os
import sys

import cv2
import numpy as np

from scan import Scan, grid

s, out = Scan(sys.argv[1]), sys.argv[2]
os.makedirs(out, exist_ok=True)
V = s.V
lo, hi = V.min(0), V.max(0)
print('размах, м: x %.2f, высота %.2f, z %.2f' % tuple(hi - lo))
_, n, a, c = s.faces()
for ax, name in enumerate(('x', 'высота', 'z')):
    m = np.abs(n[:, ax]) > .96
    h, e = np.histogram(c[m, ax], bins=np.arange(lo[ax], hi[ax] + .03, .03), weights=a[m])
    top = sorted(np.argsort(-h)[:8], key=lambda i: e[i])
    print(f'{name:7s} плоскости (м, площадь м²):', ', '.join(f'{e[i] + .015:.2f} ({h[i]:.1f})' for i in top))
px, p = 300, .1
views = {'plan': ((0, 1), (2, -1), (1, -1), (lo[0] - p, hi[0] + p, -hi[2] - p, -lo[2] + p)),
         'x_minus': ((2, -1), (1, 1), (0, -1), (-hi[2] - p, -lo[2] + p, -p, hi[1] + p)),
         'x_plus': ((2, 1), (1, 1), (0, 1), (lo[2] - p, hi[2] + p, -p, hi[1] + p)),
         'z_plus': ((0, -1), (1, 1), (2, 1), (-hi[0] - p, -lo[0] + p, -p, hi[1] + p)),
         'z_minus': ((0, 1), (1, 1), (2, -1), (lo[0] - p, hi[0] + p, -p, hi[1] + p))}
for name, (r, u, d, rng) in views.items():
    cv2.imwrite(os.path.join(out, name + '.png'), grid(s.ortho(r, u, d, rng, px), rng, px))
print('виды:', out)
