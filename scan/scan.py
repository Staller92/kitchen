"""Чтение 3D-скана комнаты (OBJ + JPG) и ортогональные виды в масштабе.

Скан: из приложения телефона, метры, ось Y вверх. Растеризатор на C, чтобы не ждать.
    from scan import Scan
    s = Scan('моя_папка_со_сканом')      # внутри *.obj и картинка текстуры
"""
import ctypes
import glob
import os
import subprocess

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def _lib():
    so, c = os.path.join(HERE, 'raster.so'), os.path.join(HERE, 'raster.c')
    if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(c):
        subprocess.check_call(['gcc', '-O3', '-shared', '-fPIC', c, '-o', so, '-lm'])
    return ctypes.CDLL(so)


class Scan:
    def __init__(self, folder):
        obj = glob.glob(os.path.join(folder, '**', '*.obj'), recursive=True)[0]
        tex = [f for e in ('jpg', 'jpeg', 'png') for f in glob.glob(os.path.join(folder, '**', '*.' + e), recursive=True)][0]
        V, T, F, FT = [], [], [], []
        for line in open(obj):
            p = line.split()
            if not p:
                continue
            if p[0] == 'v':
                V.append([float(x) for x in p[1:4]])
            elif p[0] == 'vt':
                T.append([float(x) for x in p[1:3]])
            elif p[0] == 'f':
                ix = [q.split('/') for q in p[1:]]
                for k in range(1, len(ix) - 1):
                    F.append([int(ix[j][0]) - 1 for j in (0, k, k + 1)])
                    FT.append([int(ix[j][1]) - 1 for j in (0, k, k + 1)])
        self.V, self.T, self.F, self.FT = map(np.array, (V, T, F, FT))
        self.tex = np.ascontiguousarray(cv2.imread(tex))
        self.V[:, 1] -= self.floor()                      # пол на нуле
        self.lib = _lib()

    def faces(self):
        """треугольники, нормали, площади, центры"""
        t = self.V[self.F]
        n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        a = np.linalg.norm(n, axis=1) / 2
        return t, n / np.maximum(2 * a, 1e-12)[:, None], a, t.mean(1)

    def floor(self):
        """уровень пола: самая большая горизонтальная плоскость в нижней трети скана"""
        _, n, a, c = self.faces()
        lo, hi = self.V[:, 1].min(), self.V[:, 1].max()
        m = (np.abs(n[:, 1]) > .96) & (c[:, 1] < lo + (hi - lo) / 3)
        h, e = np.histogram(c[m, 1], bins=np.arange(lo, lo + (hi - lo) / 3 + .02, .02), weights=a[m])
        q = m & (np.abs(c[:, 1] - e[h.argmax()] - .01) < .03)
        return float(np.average(c[q, 1], weights=a[q]))

    def plane(self, axis, box, tol=.96):
        """положение плоскости: медиана и разброс 10-90 % по площади.
        axis: 0 x, 1 высота, 2 z; box: {ось: (от, до)} в метрах"""
        _, n, a, c = self.faces()
        m = np.abs(n[:, axis]) > tol
        for k, (lo, hi) in box.items():
            m &= (c[:, k] > lo) & (c[:, k] < hi)
        if not m.any():
            return None
        v, w = c[m, axis], a[m]
        o = np.argsort(v)
        cw = np.cumsum(w[o]) / w.sum()
        return tuple(float(v[o][np.searchsorted(cw, p)]) for p in (.5, .1, .9)) + (float(w.sum()),)

    def ortho(self, right, up, depth, rng, px, clip=None):
        """вид без перспективы. right/up/depth: (ось, знак); rng: (r0, r1, u0, u1) м; px: пикселей на метр"""
        t = self.V[self.F]
        r, u, z = (s * t[:, :, ax] for ax, s in (right, up, depth))
        n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])[:, depth[0]] * depth[1]
        m = n < 0                                         # только грани, обращённые к зрителю
        if clip:
            m &= (z.min(1) >= clip[0]) & (z.max(1) <= clip[1])
        P = np.ascontiguousarray(np.stack([(r - rng[0]) * px, (rng[3] - u) * px, z], -1)[m], np.float32)
        UV = np.ascontiguousarray(self.T[self.FT][m], np.float32)
        W, H = int((rng[1] - rng[0]) * px), int((rng[3] - rng[2]) * px)
        out, zb = np.full((H, W, 3), 255, np.uint8), np.full((H, W), 1e9, np.float32)
        sh = np.ones(len(P), np.float32)
        c = lambda a: a.ctypes.data_as(ctypes.c_void_p)
        self.lib.rast(len(P), c(P), c(UV), c(self.tex), self.tex.shape[1], self.tex.shape[0], W, H, c(out), c(zb), 0, c(sh))
        return out


def grid(im, rng, px, step=.5):
    """сетка с подписями в метрах"""
    for x in np.arange(np.ceil(rng[0] / step) * step, rng[1], step):
        X = int((x - rng[0]) * px)
        cv2.line(im, (X, 0), (X, im.shape[0]), (0, 0, 255), 1)
        cv2.putText(im, f'{x:g}', (X + 2, 12), 0, .45, (0, 0, 255), 1)
    for y in np.arange(np.ceil(rng[2] / step) * step, rng[3], step):
        Y = int((rng[3] - y) * px)
        cv2.line(im, (0, Y), (im.shape[1], Y), (255, 0, 0), 1)
        cv2.putText(im, f'{y:g}', (2, Y - 3), 0, .45, (255, 0, 0), 1)
    return im
