"""Abbildungen zu Kapitel 3 „Komplexe Zahlen als Drehungen in der Ebene verstehen“ (gedrehter Vektor, halbe Drehung, zweimal Vierteldrehung, Zahlenebene).
Stil wie Kapitel 2: Achsen hellgrau mit den Namen 1 und 2, Ursprung O, STIX-Schrift.
Beliebiger Vektor v grün; Cosinus rot, Sinus blau.
Aufruf: python3 kapitel3_abbildungen.py"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Arc

plt.rcParams.update({"font.family": "STIXGeneral", "mathtext.fontset": "stix",
                     "font.size": 15, "svg.fonttype": "path"})
HELL, GRAU, DGRAU = "#BFBFBF", "#808080", "#404040"
ROT, BLAU = "#C62828", "#1565C0"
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


# Abb.: Drehung eines Vektors v um den Winkel phi
GRUEN = "#2E7D32"
alpha, phi = np.radians(20), np.radians(50)
r = 0.85
v = r * np.array([np.cos(alpha), np.sin(alpha)])
w = r * np.array([np.cos(alpha + phi), np.sin(alpha + phi)])
fig = plt.figure(figsize=(6.0, 3.6))
ax = fig.add_axes([0, 0, 1, 1])
achsen(ax, (-1.75, 1.75), (-0.55, 1.25))
t = np.linspace(0, 2 * np.pi, 400)
pfeil(ax, v, GRUEN, lw=1.6)
pfeil(ax, w, GRUEN, lw=1.6)
ax.text(v[0] + 0.05, v[1] - 0.02, r"$\vec{v}$", color=GRUEN, ha="left", va="center")
ax.text(w[0] - 0.06, w[1] - 0.02, r"$\mathbf{R}_{\varphi}\,\vec{v}$", color=GRUEN, ha="right", va="center")
ax.add_patch(Arc((0, 0), 0.7, 0.7, theta1=np.degrees(alpha), theta2=np.degrees(alpha + phi), color=GRAU, lw=0.8))
m = alpha + phi / 2
ax.text(0.47 * np.cos(m), 0.47 * np.sin(m), r"$\varphi$", color=GRAU, ha="center", va="center")
fig.savefig(os.path.join(ORDNER, "drehung_vektor.svg"), transparent=True)


# Abb. 3.2: Halbe Drehung R(pi) am Einheitskreis: e1 -> -e1
fig = plt.figure(figsize=(6.0, 5.4))
ax = fig.add_axes([0, 0, 1, 1])
achsen(ax, (-1.75, 1.75), (-1.45, 1.55))
t = np.linspace(0, 2 * np.pi, 400)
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
ax.text(-v[0] + 0.1, -v[1] + 0.02, r"$\mathbf{R}_{\pi}\,\vec{v}=-\vec{v}$", color=GRUEN, ha="left", va="center")
fig.savefig(os.path.join(ORDNER, "halbdrehung.svg"), transparent=True)


# Abb.: Vektor v aus der halben Drehung zweimal um pi/2 gedreht
GRUEN = "#2E7D32"
fig = plt.figure(figsize=(6.0, 5.4))
ax = fig.add_axes([0, 0, 1, 1])
achsen(ax, (-1.75, 1.75), (-1.45, 1.55))
t = np.linspace(0, 2 * np.pi, 400)
w = np.radians(55); r = 0.85
for k, (name, ha, va, dx, dy) in enumerate([(r"$\vec{v}$", "left", "bottom", 0.05, 0.02),
                                            (r"$\vec{v}\,'=\mathbf{R}_{\pi/2}\,\vec{v}$", "right", "bottom", -0.05, 0.02),
                                            (r"$\mathbf{R}_{\pi/2}^2\,\vec{v}=-\vec{v}$", "left", "top", 0.08, 0.0)]):
    a = w + k * np.pi / 2
    P = r * np.array([np.cos(a), np.sin(a)])
    pfeil(ax, P, GRUEN, lw=1.6)
    ax.text(P[0] + dx, P[1] + dy, name, color=GRUEN, ha=ha, va=va)
    if k < 2:
        bog = np.linspace(a + 0.15, a + np.pi / 2 - 0.15, 40)
        ax.plot(0.5 * np.cos(bog), 0.5 * np.sin(bog), color=GRAU, lw=0.9)
        ende = a + np.pi / 2 - 0.15
        P2 = 0.5 * np.array([np.cos(ende), np.sin(ende)]); T = np.array([-np.sin(ende), np.cos(ende)])
        ax.add_patch(FancyArrowPatch(P2 - 0.04 * T, P2, arrowstyle="->", mutation_scale=9, color=GRAU, lw=0.9))
        m = a + np.pi / 4
        ax.text(0.68 * np.cos(m), 0.68 * np.sin(m), r"$\pi/2$", color=GRAU, ha="center", va="center", fontsize=13)
fig.savefig(os.path.join(ORDNER, "zweimal_viertel.svg"), transparent=True)

# Abb. 3.4: Gaußsche Zahlenebene mit Einheitskreis: 1, i, -1, -i und a + b i
ROT2, BLAU2 = "#C62828", "#1565C0"

def zahlenebene(punkt, kath1, kath2, datei, kreis=True, r=1.0, hyp=None):
    phi = np.radians(30)
    fig = plt.figure(figsize=(6.6, 5.4))
    ax = fig.add_axes([0, 0, 1, 1])
    achsen(ax, (-1.75, 2.35), (-1.45, 1.55), namen=("", ""))
    ax.text(2.2, -0.1, r"$\mathrm{Re}(z)$", color=HELL, ha="right", va="top", fontsize=14)
    ax.text(-0.1, 1.4, r"$\mathrm{Im}(z)$", color=HELL, ha="right", va="top", fontsize=14)
    if kreis:
        ax.plot(np.cos(t), np.sin(t), "k", lw=0.8, ls=(0, (4, 3)))
    for P, n, ha, va, dx, dy in [((1, 0), "$1$", "left", "top", 0.05, -0.05), ((0, 1), r"$\mathrm{i}$", "left", "bottom", 0.06, 0.04),
                                  ((-1, 0), "$-1$", "right", "top", -0.05, -0.05), ((0, -1), r"$-\mathrm{i}$", "left", "top", 0.06, -0.04)]:
        if kreis:
            ax.plot(*P, "o", ms=5, mfc="k", mec="k", zorder=6)
            ax.text(P[0] + dx, P[1] + dy, n, ha=ha, va=va)
        elif P[1] == 0:
            ax.plot([P[0], P[0]], [-0.05, 0.05], color=DGRAU, lw=1.0, zorder=6)
            ax.text(P[0], -0.09, n, ha="center", va="top")
        else:
            ax.plot([-0.05, 0.05], [P[1], P[1]], color=DGRAU, lw=1.0, zorder=6)
            ax.text(-0.09, P[1], n, ha="right", va="center")
    C, S = r * np.cos(phi), r * np.sin(phi)
    ax.plot([0, C], [0, S], "k", lw=1.0)
    ax.plot([0, C], [0, 0], color=ROT2, lw=2.2, zorder=5)
    ax.plot([C, C], [0, S], color=BLAU2, lw=2.2, zorder=5)
    ax.add_patch(Arc((0, 0), 0.5, 0.5, theta1=0, theta2=np.degrees(phi), color=GRAU, lw=0.8))
    ax.text(0.36 * np.cos(phi / 2), 0.36 * np.sin(phi / 2), r"$\varphi$", color=GRAU, ha="center", va="center")
    ax.plot(C, S, "o", ms=5, mfc="white", mec="k", zorder=6)
    ax.text(C + 0.06, S + 0.04, punkt, ha="left", va="bottom", fontsize=14)
    ax.text(C / 2, -0.06, kath1, ha="center", va="top", color=ROT2, fontsize=13)
    ax.text(C + 0.05, S / 2, kath2, ha="left", va="center", color=BLAU2, fontsize=13)
    if hyp:
        ax.text(C / 2 - 0.05, S / 2 + 0.05, hyp, ha="right", va="bottom", fontsize=14)
    fig.savefig(os.path.join(ORDNER, datei), transparent=True)


zahlenebene(r"$a+b\,\mathrm{i}$", r"$a$", r"$b$", "zahlenebene_einheitskreis.svg", kreis=False, r=1.5)

# Polardarstellung: Betrag r und Argument phi (fett), dazu die Drehung um psi
GRUEN = "#2E7D32"
fig = plt.figure(figsize=(6.6, 5.0))
ax = fig.add_axes([0, 0, 1, 1])
achsen(ax, (-1.75, 2.35), (-0.55, 1.95), namen=("", ""))
ax.text(2.2, -0.1, r"$\mathrm{Re}(z)$", color=HELL, ha="right", va="top", fontsize=14)
ax.text(-0.1, 1.8, r"$\mathrm{Im}(z)$", color=HELL, ha="right", va="top", fontsize=14)
for P, n in [((1, 0), "$1$"), ((-1, 0), "$-1$"), ((0, 1), r"$\mathrm{i}$")]:
    if P[1] == 0:
        ax.plot([P[0], P[0]], [-0.05, 0.05], color=DGRAU, lw=1.0, zorder=6)
        ax.text(P[0], -0.09, n, ha="center", va="top")
    else:
        ax.plot([-0.05, 0.05], [P[1], P[1]], color=DGRAU, lw=1.0, zorder=6)
        ax.text(-0.09, P[1], n, ha="right", va="center")
phi, psi, r = np.radians(30), np.radians(75), 1.5
C, S = r * np.cos(phi), r * np.sin(phi)
ax.plot([0, C], [0, 0], color=ROT2, lw=2.2, zorder=5)
ax.plot([C, C], [0, S], color=BLAU2, lw=2.2, zorder=5)
ax.plot([0, C], [0, S], "k", lw=2.4, zorder=5)
ax.add_patch(Arc((0, 0), 0.6, 0.6, theta1=0, theta2=np.degrees(phi), color="k", lw=1.8))
ax.text(0.42 * np.cos(phi / 2), 0.42 * np.sin(phi / 2), r"$\mathbfit{\varphi}$", ha="center", va="center", fontsize=15)
ax.text(C / 2 - 0.02, S / 2 + 0.06, r"$\mathbfit{r}$", ha="right", va="bottom", fontsize=16)
ax.plot(C, S, "o", ms=5, mfc="white", mec="k", zorder=7)
ax.text(C + 0.06, S + 0.04, r"$z$", ha="left", va="bottom", fontsize=14)
ax.text(C / 2, -0.06, r"$r\,\cos\varphi$", ha="center", va="top", color=ROT2, fontsize=13)
ax.text(C + 0.05, S / 2, r"$r\,\sin\varphi$", ha="left", va="center", color=BLAU2, fontsize=13)
# gedrehter Vektor
G = r * np.array([np.cos(phi + psi), np.sin(phi + psi)])
pfeil(ax, G, GRUEN, lw=1.6)
ax.plot(*G, "o", ms=5, mfc="white", mec="k", zorder=7)
ax.text(G[0] - 0.08, G[1] + 0.02, r"$(\cos\psi+\mathrm{i}\,\sin\psi)\cdot z$", color=GRUEN, ha="right", va="bottom", fontsize=13)
ax.add_patch(Arc((0, 0), 1.7, 1.7, theta1=np.degrees(phi), theta2=np.degrees(phi + psi), color=GRAU, lw=0.9))
m = phi + psi / 2
ax.text(0.98 * np.cos(m), 0.98 * np.sin(m), r"$\psi$", color=GRAU, ha="center", va="center")
fig.savefig(os.path.join(ORDNER, "zahlenebene_polar.svg"), transparent=True)

# z_1 auf dem Einheitskreis und um psi weitergedreht
phi, psi = np.radians(30), np.radians(75)
fig = plt.figure(figsize=(6.6, 5.4))
ax = fig.add_axes([0, 0, 1, 1])
achsen(ax, (-1.75, 2.35), (-1.45, 1.55), namen=("", ""))
ax.text(2.2, -0.1, r"$\mathrm{Re}(z)$", color=HELL, ha="right", va="top", fontsize=14)
ax.text(-0.1, 1.4, r"$\mathrm{Im}(z)$", color=HELL, ha="right", va="top", fontsize=14)
ax.plot(np.cos(t), np.sin(t), "k", lw=0.8, ls=(0, (4, 3)))
for P, n, ha, va, dx, dy in [((1, 0), "$1$", "left", "top", 0.05, -0.05), ((0, 1), r"$\mathrm{i}$", "left", "bottom", 0.06, 0.04),
                              ((-1, 0), "$-1$", "right", "top", -0.05, -0.05), ((0, -1), r"$-\mathrm{i}$", "left", "top", 0.06, -0.04)]:
    ax.plot(*P, "o", ms=5, mfc="k", mec="k", zorder=6)
    ax.text(P[0] + dx, P[1] + dy, n, ha=ha, va=va)
Z1 = np.array([np.cos(phi), np.sin(phi)])
Z2 = np.array([np.cos(phi + psi), np.sin(phi + psi)])
ax.plot([0, Z1[0]], [0, Z1[1]], "k", lw=1.2)
ax.plot([0, Z2[0]], [0, Z2[1]], color=GRUEN, lw=1.6)
for P in (Z1, Z2):
    ax.plot(*P, "o", ms=5, mfc="white", mec="k", zorder=7)
ax.text(Z1[0] + 0.06, Z1[1] + 0.04, r"$z_1$", ha="left", va="bottom", fontsize=14)
ax.text(Z2[0] - 0.06, Z2[1] + 0.06, r"$z_{1,\mathrm{gedreht}}$", color=GRUEN, ha="right", va="bottom", fontsize=14)
ax.add_patch(Arc((0, 0), 0.5, 0.5, theta1=0, theta2=np.degrees(phi), color=GRAU, lw=0.8))
ax.text(0.36 * np.cos(phi / 2), 0.36 * np.sin(phi / 2), r"$\varphi$", color=GRAU, ha="center", va="center")
ax.add_patch(Arc((0, 0), 0.9, 0.9, theta1=np.degrees(phi), theta2=np.degrees(phi + psi), color=GRAU, lw=0.8))
m = phi + psi / 2
ax.text(0.58 * np.cos(m), 0.58 * np.sin(m), r"$\psi$", color=GRAU, ha="center", va="center")
fig.savefig(os.path.join(ORDNER, "z1_gedreht.svg"), transparent=True)
# Abb.: Drehung in n kleinen Schritten (1 + i phi/n)^n nähert sich cos(phi) + i sin(phi)
phi = 2.0
fig = plt.figure(figsize=(6.4, 5.0))
ax = fig.add_axes([0, 0, 1, 1])
achsen(ax, (-1.75, 1.85), (-0.55, 2.0), namen=("", ""))
ax.text(1.7, -0.1, r"$\mathrm{Re}(z)$", color=HELL, ha="right", va="top", fontsize=14)
ax.text(-0.1, 1.85, r"$\mathrm{Im}(z)$", color=HELL, ha="right", va="top", fontsize=14)
ax.plot(np.cos(t), np.sin(t), lw=0.6, ls=(0, (4, 3)), color=HELL)
bog = np.linspace(0, phi, 200)
ax.plot(np.cos(bog), np.sin(bog), "k", lw=1.6, zorder=4)
for n, farbe, ms in [(3, ROT, 4.5), (8, BLAU, 3.5)]:
    z = (1 + 1j * phi / n) ** np.arange(n + 1)
    ax.plot(z.real, z.imag, "-o", color=farbe, lw=1.1, ms=ms, zorder=5)
zn = (1 + 1j * phi / 3) ** 3
ax.text(zn.real - 0.06, zn.imag, r"$\left(1+\mathrm{i}\,\frac{\varphi}{3}\right)^3$", color=ROT, ha="right", va="center", fontsize=13)
zn = (1 + 1j * phi / 8) ** 8
ax.text(zn.real - 0.06, zn.imag, r"$\left(1+\mathrm{i}\,\frac{\varphi}{8}\right)^8$", color=BLAU, ha="right", va="center", fontsize=13)
ax.plot(np.cos(phi), np.sin(phi), "o", ms=5, mfc="white", mec="k", zorder=7)
ax.text(np.cos(phi) - 0.02, np.sin(phi) - 0.1, r"$\cos\varphi+\mathrm{i}\,\sin\varphi$", ha="right", va="top", fontsize=13)
ax.plot(1, 0, "o", ms=5, mfc="k", mec="k", zorder=7)
ax.text(1.04, -0.06, "$1$", ha="left", va="top")
ax.add_patch(Arc((0, 0), 0.5, 0.5, theta1=0, theta2=np.degrees(phi), color=GRAU, lw=0.8))
ax.text(0.33 * np.cos(phi / 2), 0.33 * np.sin(phi / 2), r"$\varphi$", color=GRAU, ha="center", va="center")
fig.savefig(os.path.join(ORDNER, "euler_schritte.svg"), transparent=True)

print("ok")
