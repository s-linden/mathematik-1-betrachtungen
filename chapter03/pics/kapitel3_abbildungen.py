"""Abbildungen zu Kapitel 3 „Drehen durch Multiplizieren“ (Abb. 3.1 Einheitsquadrat, Abb. 3.2 Vierteldrehung).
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

# Abb. 3.2: Vierteldrehung R: v, Rv, R^2 v = -v, R^3 v
R = np.array([[0.0, -1.0], [1.0, 0.0]])
v = np.array([1.5, 0.6])
fig = plt.figure(figsize=(6.4, 5.4))
ax = fig.add_axes([0, 0, 1, 1])
achsen(ax, (-2.9, 2.5), (-2.0, 2.2))
r = np.hypot(*v); w0 = np.arctan2(v[1], v[0])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(r * np.cos(t), r * np.sin(t), color=HELL, lw=0.8, ls=(0, (4, 3)))
farben = [DGRAU, DGRAU, DGRAU, DGRAU]
namen = [r"$\vec{v}$", r"$\mathbf{R}\,\vec{v}$", r"$\mathbf{R}^2\vec{v}=-\vec{v}$", r"$\mathbf{R}^3\vec{v}$"]
lagen = [("left", "bottom"), ("left", "bottom"), ("right", "top"), ("left", "top")]
w = v.copy()
for k in range(4):
    pfeil(ax, w, DGRAU if k else "k", lw=1.6)
    ax.text(w[0] * 1.08 + (0.05 if lagen[k][0] == "left" else -0.05), w[1] * 1.08, namen[k],
            ha=lagen[k][0], va=lagen[k][1], fontsize=14)
    a = w0 + k * np.pi / 2
    bog = np.linspace(a + 0.12, a + np.pi / 2 - 0.12, 40)
    ax.plot(0.7 * np.cos(bog), 0.7 * np.sin(bog), color=GRAU, lw=0.9)
    ende = a + np.pi / 2 - 0.12
    P = 0.7 * np.array([np.cos(ende), np.sin(ende)]); T = np.array([-np.sin(ende), np.cos(ende)])
    ax.add_patch(FancyArrowPatch(P - 0.05 * T, P, arrowstyle="->", mutation_scale=9, color=GRAU, lw=0.9))
    w = R @ w
fig.savefig(os.path.join(ORDNER, "vierteldrehung.svg"), transparent=True)

print("ok")
