"""Abbildungen zu Kapitel 3 „Matrizen als Abbildungen“.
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

# Abb. 3.2: Vier typische Abbildungen
phi = np.radians(30)
beispiele = [
    ("Streckung", np.array([[1.6, 0], [0, 0.7]]), r"$\left(\begin{matrix}1{,}6&0\\0&0{,}7\end{matrix}\right)$"),
    ("Scherung", np.array([[1.0, 0.8], [0, 1.0]]), r"$\left(\begin{matrix}1&0{,}8\\0&1\end{matrix}\right)$"),
    ("Spiegelung an der 1-Achse", np.array([[1.0, 0], [0, -1.0]]), r"$\left(\begin{matrix}1&0\\0&-1\end{matrix}\right)$"),
    (r"Drehung um $\varphi=\pi/6$", np.array([[np.cos(phi), -np.sin(phi)], [np.sin(phi), np.cos(phi)]]),
     r"$\left(\begin{matrix}\cos\varphi&-\sin\varphi\\\sin\varphi&\cos\varphi\end{matrix}\right)$"),
]
fig, axs = plt.subplots(1, 4, figsize=(13.0, 3.9))
fig.subplots_adjust(left=0.01, right=0.99, top=0.90, bottom=0.02, wspace=0.08)
for ax, (titel, M, formel) in zip(axs, beispiele):
    achsen(ax, (-1.0, 2.1), (-1.3, 1.7))
    quadrat_und_bild(ax, M)
    ax.set_title(titel, fontsize=15, color=DGRAU, pad=4)
fig.savefig(os.path.join(ORDNER, "vier_abbildungen.svg"), transparent=True)

# Abb. 3.3: Vorzeichen der Determinante: positiv, negativ, null
faelle = [
    (np.array([[2.0, -1.0], [1.0, 1.0]]), r"$\det\mathbf{A}=3$"),
    (np.array([[1.0, 1.5], [1.0, 0.0]]), r"$\det\mathbf{B}=-1{,}5$"),
    (np.array([[2.0, 1.0], [1.0, 0.5]]), r"$\det\mathbf{C}=0$"),
]
fig, axs = plt.subplots(1, 3, figsize=(11.5, 4.0))
fig.subplots_adjust(left=0.01, right=0.99, top=0.88, bottom=0.02, wspace=0.08)
for ax, (M, titel) in zip(axs, faelle):
    achsen(ax, (-1.6, 3.2), (-0.8, 2.3))
    quadrat_und_bild(ax, M)
    # Drehsinn vom blauen zum roten Pfeil andeuten
    w1 = np.degrees(np.arctan2(M[1, 0], M[0, 0])); w2 = np.degrees(np.arctan2(M[1, 1], M[0, 1]))
    if abs(w1 - w2) > 1:
        a, b = (w1, w2) if ((w2 - w1) % 360) < 180 else (w2, w1)
        ax.add_patch(Arc((0, 0), 1.0, 1.0, theta1=a, theta2=b, color=GRAU, lw=0.9))
        ende = w2
        e = np.radians(ende); r = 0.5
        richtung = 1 if ((w2 - w1) % 360) < 180 else -1
        P = np.array([r * np.cos(e), r * np.sin(e)])
        T = richtung * np.array([-np.sin(e), np.cos(e)])
        ax.add_patch(FancyArrowPatch(P - 0.06 * T, P, arrowstyle="->", mutation_scale=9, color=GRAU, lw=0.9))
    ax.set_title(titel, fontsize=15, color=DGRAU)
fig.savefig(os.path.join(ORDNER, "determinante_vorzeichen.svg"), transparent=True)

# Abb. 3.4: Symmetrische Matrix (2 1; 1 2): Kreis -> Ellipse, Eigenrichtungen senkrecht
S = np.array([[2.0, 1.0], [1.0, 2.0]])
fig = plt.figure(figsize=(6.4, 6.0))
ax = fig.add_axes([0, 0, 1, 1])
achsen(ax, (-3.0, 3.3), (-3.0, 3.0))
t = np.linspace(0, 2 * np.pi, 400)
K = np.vstack([np.cos(t), np.sin(t)])
ax.plot(K[0], K[1], "k", lw=0.8, ls=(0, (4, 3)))
E = S @ K
ax.plot(E[0], E[1], color=DGRAU, lw=1.2)
for s in [-1, 1]:
    ax.plot([-3.0 * s, 3.0 * s], [-3.0 * s, 3.0 * s], color=BLAU, lw=0.6, ls=(0, (1, 3)))
    ax.plot([-2.2 * s, 2.2 * s], [2.2 * s, -2.2 * s], color=ROT, lw=0.6, ls=(0, (1, 3)))
for w in np.radians([10, 70, 100, 160]):
    v = np.array([np.cos(w), np.sin(w)])
    pfeil(ax, v, GRAU, lw=0.9, ms=9)
    pfeil(ax, S @ v, GRAU, lw=0.9, ms=9, start=v, zorder=3)
u1 = np.array([1, 1]) / np.sqrt(2); u2 = np.array([1, -1]) / np.sqrt(2)
pfeil(ax, S @ u1, BLAU); pfeil(ax, S @ u2, ROT)
ax.text(*(S @ u1 + [0.1, -0.15]), r"$3\,\vec{v}_1$", color=BLAU, ha="left", va="top")
ax.text(*(u1 + [0.12, -0.1]), r"$\vec{v}_1$", color=BLAU, ha="left", va="top")
ax.plot(*u1, "o", ms=5, mfc="white", mec=BLAU, zorder=6)
ax.text(*(S @ u2 + [0.12, 0.0]), r"$1\cdot\vec{v}_2$", color=ROT, ha="left", va="top")
q = 0.18
ax.plot([q * u1[0], q * (u1[0] + u2[0]), q * u2[0]], [q * u1[1], q * (u1[1] + u2[1]), q * u2[1]], "k", lw=0.6)
fig.savefig(os.path.join(ORDNER, "eigenvektoren_symmetrisch.svg"), transparent=True)

# Abb. 3.5: Vierteldrehung R: v, Rv, R^2 v = -v, R^3 v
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

# Abb. 3.6: Multiplikation mit z = 2 + i in der Gaußschen Zahlenebene
a, b = 2.0, 1.0
Z = np.array([[a, -b], [b, a]])
fig = plt.figure(figsize=(6.8, 4.9))
ax = fig.add_axes([0, 0, 1, 1])
achsen(ax, (-2.6, 4.2), (-0.9, 3.1), namen=("", ""))
ax.text(4.0, -0.1, "reelle Achse", color=HELL, ha="right", va="top", fontsize=14)
ax.text(-0.1, 2.95, "imaginäre Achse", color=HELL, ha="right", va="top", fontsize=14)
quadrat_und_bild(ax, Z)
pfeil(ax, (1, 0), BLAU, lw=1.0, ms=10)
pfeil(ax, (0, 1), ROT, lw=1.0, ms=10)
ax.text(0.5, -0.08, r"$1$", color=BLAU, ha="center", va="top")
ax.text(-0.1, 0.5, r"$\mathrm{i}$", color=ROT, ha="right", va="center")
ax.text(a + 0.08, b, r"$z\cdot 1=2+\mathrm{i}$", color=BLAU, ha="left", va="center")
ax.text(-b - 0.08, a + 0.05, r"$z\cdot\mathrm{i}=-1+2\,\mathrm{i}$", color=ROT, ha="right", va="bottom")
fw = np.arctan2(b, a)
ax.add_patch(Arc((0, 0), 1.3, 1.3, theta1=0, theta2=np.degrees(fw), color=GRAU, lw=0.8))
ax.text(0.85 * np.cos(fw / 2), 0.85 * np.sin(fw / 2), r"$\varphi$", color=GRAU, ha="center", va="center")
ax.text(0.75 * a + 0.1, 0.75 * b - 0.2, r"$|z|$", color=BLAU, ha="center", va="center", fontsize=14, rotation=np.degrees(fw))
fig.savefig(os.path.join(ORDNER, "multiplikation_mit_z.svg"), transparent=True)
print("ok")
