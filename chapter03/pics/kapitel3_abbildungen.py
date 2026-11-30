"""Abbildungen zu Kapitel 3 „Drehen durch Multiplizieren“ (Abb. 3.1 Einheitsquadrat, 3.2 halbe Drehung, 3.3 Vierteldrehung, 3.4 Zahlenebene).
Stil wie Kapitel 2: Achsen hellgrau mit den Namen 1 und 2, Ursprung O, STIX-Schrift.
Bild des ersten Einheitsvektors (erste Spalte) blau, Bild des zweiten (zweite Spalte) rot.
Aufruf: python3 matrizen_abbildungen.py"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyArrowPatch, Arc

plt.rcParams.update({"font.family": "STIXGeneral", "mathtext.fontset": "stix",
                     "font.size": 15, "svg.fonttype": "path"})
HELL, GRAU, DGRAU = "#BFBFBF", "#808080", "#404040"
ROT, BLAU = "#C62828", "#1565C0"
FUELLUNG = "#E3EAF2"
ORDNER = os.path.dirname(os.path.abspath(__file__))


def achsen(ax, xlim, ylim, namen=("1", "2")):
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    x0, x1 = xlim[0] + 0.15, xlim[1] - 0.15
    y0, y1 = ylim[0] + 0.15, ylim[1] - 0.15
    ax.annotate("", xy=(x1, 0), xytext=(x0, 0), arrowprops=dict(arrowstyle="->", color=HELL, lw=1))
    ax.annotate("", xy=(0, y1), xytext=(0, y0), arrowprops=dict(arrowstyle="->", color=HELL, lw=1))
    ax.text(x1, -0.1, namen[0], color=HELL, ha="center", va="top", fontsize=14)
    ax.text(-0.1, y1, namen[1], color=HELL, ha="right", va="top", fontsize=14)
    ax.text(-0.06, -0.06, r"$\mathcal{O}$", color=DGRAU, ha="right", va="top", fontsize=14)


def pfeil(ax, ende, farbe, lw=2.0, start=(0, 0), ms=14, zorder=4):
    ax.add_patch(FancyArrowPatch(start, ende, arrowstyle="-|>", mutation_scale=ms,
                                 color=farbe, lw=lw, shrinkA=0, shrinkB=0, zorder=zorder))


def quadrat_und_bild(ax, A, fuellung=True, quadrat=True):
    Q = np.array([[0, 0], [1, 0], [1, 1], [0, 1]])
    if quadrat:
        ax.add_patch(Polygon(Q, closed=True, fill=False, ec=GRAU, lw=0.9, ls=(0, (4, 3)), zorder=2))
    B = Q @ A.T
    ax.add_patch(Polygon(B, closed=True, fc=FUELLUNG if fuellung else "none", ec=DGRAU, lw=1.0, zorder=1))
    pfeil(ax, A[:, 0], BLAU)
    pfeil(ax, A[:, 1], ROT)


# Abb. 3.1: Das Einheitsquadrat und sein Bild; das Gitter wird mit abgebildet
A = np.array([[2.0, -1.0], [1.0, 1.0]])
fig = plt.figure(figsize=(6.4, 5.2))
ax = fig.add_axes([0, 0, 1, 1])
achsen(ax, (-1.9, 3.0), (-1.0, 3.0))
for k in range(-3, 5):
    for (p, q) in [((k, -3), (k, 5)), ((-3, k), (5, k))]:
        P = A @ np.array(p); R = A @ np.array(q)
        ax.plot([P[0], R[0]], [P[1], R[1]], color="#E6E6E6", lw=0.7, zorder=0)
quadrat_und_bild(ax, A)
pfeil(ax, (1, 0), BLAU, lw=1.0, ms=10)
pfeil(ax, (0, 1), ROT, lw=1.0, ms=10)
ax.text(0.5, -0.08, r"$\vec{e}_1$", color=BLAU, ha="center", va="top")
ax.text(-0.08, 0.5, r"$\vec{e}_2$", color=ROT, ha="right", va="center")
ax.text(2.08, 1.0, r"$\mathbf{A}\,\vec{e}_1$", color=BLAU, ha="left", va="center")
ax.text(-1.08, 1.05, r"$\mathbf{A}\,\vec{e}_2$", color=ROT, ha="right", va="bottom")
fig.savefig(os.path.join(ORDNER, "einheitsquadrat_bild.svg"), transparent=True)

# Abb.: Drehung der Einheitsvektoren um einen spitzen Winkel phi
phi = np.radians(35)
c, s = np.cos(phi), np.sin(phi)
fig = plt.figure(figsize=(6.4, 3.9))
ax = fig.add_axes([0, 0, 1, 1])
achsen(ax, (-1.75, 1.85), (-0.55, 1.6))
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), "k", lw=0.8, ls=(0, (4, 3)))
pfeil(ax, (1, 0), BLAU, lw=1.2, ms=11)
pfeil(ax, (0, 1), ROT, lw=1.2, ms=11)
pfeil(ax, (c, s), BLAU, lw=2.0)
pfeil(ax, (-s, c), ROT, lw=2.0)
for P in [(1, 0), (0, 1), (c, s), (-s, c)]:
    ax.plot(*P, "o", ms=5, mfc="white", mec="k", zorder=6)
ax.text(0.5, -0.06, r"$\vec{e}_1$", color=BLAU, ha="center", va="top")
ax.text(1.06, -0.06, r"$(1|0)$", ha="left", va="top", fontsize=13, color=GRAU)
ax.text(0.06, 0.5, r"$\vec{e}_2$", color=ROT, ha="left", va="center")
ax.text(0.06, 1.06, r"$(0|1)$", ha="left", va="bottom", fontsize=13, color=GRAU)
ax.text(0.55 * c + 0.05, 0.55 * s - 0.07, r"$\mathbf{R}(\varphi)\,\vec{e}_1$", color=BLAU, ha="left", va="top", fontsize=14)
ax.text(c + 0.06, s + 0.02, r"$(\cos\varphi\,|\,\sin\varphi)$", ha="left", va="bottom", fontsize=13, color=GRAU)
ax.text(-0.55 * s - 0.06, 0.55 * c, r"$\mathbf{R}(\varphi)\,\vec{e}_2$", color=ROT, ha="right", va="center", fontsize=14)
ax.text(-s - 0.06, c + 0.04, r"$({-\sin\varphi}\,|\,\cos\varphi)$", ha="right", va="bottom", fontsize=13, color=GRAU)
ax.add_patch(Arc((0, 0), 0.6, 0.6, theta1=0, theta2=np.degrees(phi), color=GRAU, lw=0.8))
ax.text(0.42 * np.cos(phi / 2), 0.42 * np.sin(phi / 2), r"$\varphi$", color=GRAU, ha="center", va="center")
ax.add_patch(Arc((0, 0), 0.6, 0.6, theta1=90, theta2=90 + np.degrees(phi), color=GRAU, lw=0.8))
ax.text(0.42 * np.cos(np.pi / 2 + phi / 2), 0.42 * np.sin(np.pi / 2 + phi / 2), r"$\varphi$", color=GRAU, ha="center", va="center")
fig.savefig(os.path.join(ORDNER, "drehung_einheitsvektoren.svg"), transparent=True)


# Abb. 3.2: Halbe Drehung R(pi) am Einheitskreis: e1 -> -e1
fig = plt.figure(figsize=(6.0, 5.4))
ax = fig.add_axes([0, 0, 1, 1])
achsen(ax, (-1.75, 1.75), (-1.45, 1.55))
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), "k", lw=0.8, ls=(0, (4, 3)))
pfeil(ax, (1, 0), "k", lw=1.6)
pfeil(ax, (-1, 0), DGRAU, lw=1.6)
for P in [(1, 0), (-1, 0)]:
    ax.plot(*P, "o", ms=5, mfc="white", mec="k", zorder=6)
ax.text(0.5, 0.06, r"$\vec{e}_1$", ha="center", va="bottom")
ax.text(1.06, 0.06, r"$(1|0)$", ha="left", va="bottom", fontsize=13, color=GRAU)
ax.text(-0.5, 0.06, r"$\mathbf{R}(\pi)\,\vec{e}_1=-\vec{e}_1$", ha="center", va="bottom")
ax.text(-1.06, -0.06, r"$({-1}|0)$", ha="right", va="top", fontsize=13, color=GRAU)
bog = np.linspace(0.2, np.pi - 0.2, 80)
ax.plot(1.22 * np.cos(bog), 1.22 * np.sin(bog), color=GRAU, lw=0.9)
ende = np.pi - 0.2
P2 = 1.22 * np.array([np.cos(ende), np.sin(ende)]); T = np.array([-np.sin(ende), np.cos(ende)])
ax.add_patch(FancyArrowPatch(P2 - 0.05 * T, P2, arrowstyle="->", mutation_scale=9, color=GRAU, lw=0.9))
ax.text(1.32 * np.cos(1.1), 1.32 * np.sin(1.1), r"$\pi$", color=GRAU, ha="left", va="bottom")
GRUEN = "#2E7D32"
w = np.radians(55); v = 0.85 * np.array([np.cos(w), np.sin(w)])
pfeil(ax, v, GRUEN, lw=1.6)
pfeil(ax, -v, GRUEN, lw=1.6)
ax.text(v[0] + 0.05, v[1] + 0.02, r"$\vec{v}$", color=GRUEN, ha="left", va="bottom")
ax.text(-v[0] + 0.1, -v[1] + 0.02, r"$\mathbf{R}(\pi)\,\vec{v}=-\vec{v}$", color=GRUEN, ha="left", va="center")
fig.savefig(os.path.join(ORDNER, "halbdrehung.svg"), transparent=True)


# Abb. 3.3: Vierteldrehung am Einheitskreis: e1, R e1, R^2 e1 = -e1, R^3 e1
fig = plt.figure(figsize=(6.0, 5.4))
ax = fig.add_axes([0, 0, 1, 1])
achsen(ax, (-1.75, 1.75), (-1.45, 1.55))
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), "k", lw=0.8, ls=(0, (4, 3)))
punkte = [(1, 0), (0, 1), (-1, 0), (0, -1)]
namen = [r"$\vec{e}_1$", r"$\mathbf{R}(\pi/2)\,\vec{e}_1$", r"$\mathbf{R}^2(\pi/2)\,\vec{e}_1=-\vec{e}_1$", r"$\mathbf{R}^3(\pi/2)\,\vec{e}_1$"]
koord = [r"$(1|0)$", r"$(0|1)$", r"$({-1}|0)$", r"$(0|{-1})$"]
for k, (P, n, kd) in enumerate(zip(punkte, namen, koord)):
    pfeil(ax, P, "k" if k == 0 else DGRAU, lw=1.6)
    ax.plot(*P, "o", ms=5, mfc="white", mec="k", zorder=6)
    if k == 0:
        ax.text(0.5, 0.06, n, ha="center", va="bottom"); ax.text(1.06, 0.06, kd, ha="left", va="bottom", fontsize=13, color=GRAU)
    elif k == 1:
        ax.text(0.06, 0.5, n, ha="left", va="center"); ax.text(0.06, 1.08, kd, ha="left", va="bottom", fontsize=13, color=GRAU)
    elif k == 2:
        ax.text(-0.5, 0.06, n, ha="center", va="bottom"); ax.text(-1.06, -0.06, kd, ha="right", va="top", fontsize=13, color=GRAU)
    else:
        ax.text(0.06, -0.5, n, ha="left", va="center"); ax.text(0.06, -1.08, kd, ha="left", va="top", fontsize=13, color=GRAU)
    a = k * np.pi / 2
    bog = np.linspace(a + 0.2, a + np.pi / 2 - 0.2, 40)
    ax.plot(1.22 * np.cos(bog), 1.22 * np.sin(bog), color=GRAU, lw=0.9)
    ende = a + np.pi / 2 - 0.2
    P2 = 1.22 * np.array([np.cos(ende), np.sin(ende)]); T = np.array([-np.sin(ende), np.cos(ende)])
    ax.add_patch(FancyArrowPatch(P2 - 0.05 * T, P2, arrowstyle="->", mutation_scale=9, color=GRAU, lw=0.9))
fig.savefig(os.path.join(ORDNER, "vierteldrehung.svg"), transparent=True)

# Abb. 3.4: Gaußsche Zahlenebene mit Einheitskreis: 1, i, -1, -i und cos(phi) + i sin(phi)
ROT2, BLAU2 = "#C62828", "#1565C0"
phi = np.radians(30)
fig = plt.figure(figsize=(6.6, 5.4))
ax = fig.add_axes([0, 0, 1, 1])
achsen(ax, (-1.75, 2.35), (-1.45, 1.55), namen=("", ""))
ax.text(2.2, -0.1, "reelle Achse", color=HELL, ha="right", va="top", fontsize=14)
ax.text(-0.1, 1.4, "imaginäre Achse", color=HELL, ha="right", va="top", fontsize=14)
ax.plot(np.cos(t), np.sin(t), "k", lw=0.8, ls=(0, (4, 3)))
for P, n, ha, va, dx, dy in [((1, 0), "$1$", "left", "top", 0.05, -0.05), ((0, 1), r"$\mathrm{i}$", "left", "bottom", 0.06, 0.04),
                              ((-1, 0), "$-1$", "right", "top", -0.05, -0.05), ((0, -1), r"$-\mathrm{i}$", "left", "top", 0.06, -0.04)]:
    ax.plot(*P, "o", ms=5, mfc="k", mec="k", zorder=6)
    ax.text(P[0] + dx, P[1] + dy, n, ha=ha, va=va)
C, S = np.cos(phi), np.sin(phi)
ax.plot([0, C], [0, S], "k", lw=1.0)
ax.plot([0, C], [0, 0], color=ROT2, lw=2.2, zorder=5)
ax.plot([C, C], [0, S], color=BLAU2, lw=2.2, zorder=5)
ax.add_patch(Arc((0, 0), 0.5, 0.5, theta1=0, theta2=np.degrees(phi), color=GRAU, lw=0.8))
ax.text(0.36 * np.cos(phi / 2), 0.36 * np.sin(phi / 2), r"$\varphi$", color=GRAU, ha="center", va="center")
ax.plot(C, S, "o", ms=5, mfc="white", mec="k", zorder=6)
ax.text(C + 0.06, S + 0.04, r"$\cos\varphi+\mathrm{i}\,\sin\varphi$", ha="left", va="bottom", fontsize=14)
ax.text(C / 2, -0.06, r"$\cos\varphi$", ha="center", va="top", color=ROT2, fontsize=13)
ax.text(C + 0.05, S / 2, r"$\sin\varphi$", ha="left", va="center", color=BLAU2, fontsize=13)
fig.savefig(os.path.join(ORDNER, "zahlenebene_einheitskreis.svg"), transparent=True)
print("ok")
