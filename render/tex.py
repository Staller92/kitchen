"""Текстуры для рендера. Все сгенерированы программой, чужих фото нет.
Запуск: python3 tex.py  ->  oak.jpg, floor.png, top.png, lam.png рядом со скриптом."""
import os

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(4)


def noise(h, w, sy, sx, octaves=5):
    """Плавный шум с разным размером пятна по вертикали (sy) и горизонтали (sx)."""
    r, a = np.zeros((h, w), np.float32), 1
    for i in range(octaves):
        gh, gw = max(2, int(h / sy * 2**i)), max(2, int(w / sx * 2**i))
        if gh > h or gw > w:
            break
        r += a * cv2.resize(rng.standard_normal((gh, gw)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
        a *= .55
    return (r - r.mean()) / r.std()


def save(name, rgb):
    cv2.imwrite(os.path.join(HERE, name), np.clip(rgb, 0, 255).astype(np.uint8)[:, :, ::-1])


def oak(W=620, H=1500):
    """Дуб: годичные кольца с вытянутыми дугами, прямой рисунок между ними, поры."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    f = np.zeros((H, W), np.float32)
    for c, s in ((.22, 1.), (.55, .8), (.87, 1.)):
        d = x - W * c - 9 * noise(H, W, 700, 400, 2)
        f += s * np.exp(-(d / 46)**2)
    phase = y / 62 * np.clip(f, 0, 1.2)**.5 * .35 + 5.2 * f + x * .055 + .9 * noise(H, W, 420, 60, 3)
    saw = (phase * 1.15) % 1                                     # резкий край кольца, мягкий спад
    ring = np.clip(1 - saw / .42, 0, 1)**1.6
    pores = np.clip(noise(H, W, 46, 2.2, 2) - .9, 0, 2)
    v = 1.03 - .13 * ring - 0.075 * pores * (.4 + ring) + .022 * noise(H, W, 300, 5, 3) + .02 * noise(H, W, 900, 160, 3)
    o = v[..., None]**np.array([1., 1.18, 1.5], np.float32) * np.array([203, 161, 114], np.float32)
    return np.vstack([o, o[::-1]])


def main():
    save('oak.jpg', oak())
    N = 2048
    v = 118 + 7 * noise(N, N, 500, 1100, 6) + 5 * noise(N, N, 60, 900, 4) + 2 * noise(N, N, 5, 9, 2)      # плитка пола, швы рисует шейдер
    save('floor.png', np.stack([v * .985, v * .99, v], -1))
    v = 150 + 9 * noise(N, N, 420, 420, 7) + 4 * noise(N, N, 45, 45, 4) + 2.5 * noise(N, N, 6, 6, 2)      # столешница под бетон
    save('top.png', np.stack([v, v * .985, v * .96], -1))
    P, pw = np.zeros((N, N, 3), np.float32), N // 10                                                     # ламинат
    for i in range(10):
        off = int(rng.integers(0, 900))
        for x0, x1 in ((0, off + 200), (off + 200, N)):
            b = np.array([176, 141, 104]) * (1 + rng.uniform(-.09, .09))
            t = b * (1 + .055 * noise(pw, N, 10, 700, 5)[..., None] + .05 * noise(pw, N, 70, 500, 3)[..., None])
            t[:2] *= .55
            P[i * pw:(i + 1) * pw, x0:x1] = t[:, :x1 - x0]
            P[i * pw:(i + 1) * pw, x0:x0 + 2] *= .55
    save('lam.png', P)


if __name__ == '__main__':
    main()
