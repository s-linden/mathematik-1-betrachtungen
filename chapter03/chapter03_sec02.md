# 3.2 Drehmatrix und Skalarmultiplikation

Wir drehen nun die Punkte des Einheitskreises um den Ursprung $\mathcal{O}$. Einen Vektor der Ebene drehen wir um den Winkel $\varphi$, indem wir ihn mit der Drehmatrix

```{math}
:label: chap03sec02_drehmatrix
\mathbf{R}(\varphi)=\begin{pmatrix} \cos\varphi & -\sin\varphi \\ \sin\varphi & \cos\varphi \end{pmatrix}
```

multiplizieren. Ihre Spalten lesen wir mit dem Merksatz aus Abschnitt 3.1 am Einheitskreis ab: Der Einheitsvektor $\vec{e}_1$ zeigt auf den Punkt $(1|0)$ des Einheitskreises. Nach der Drehung zeigt er auf den Punkt $(\cos\varphi\,|\,\sin\varphi)$. Der Einheitsvektor $\vec{e}_2$ zeigt auf den Punkt $(0|1)$. Nach der Drehung zeigt er auf den Punkt $(-\sin\varphi\,|\,\cos\varphi)$ ({numref}`Abb. %s <drehung_einheitsvektoren>`).

```{figure} pics/drehung_einheitsvektoren.svg
---
width: 460px
name: drehung_einheitsvektoren
---
Drehung der Einheitsvektoren $\vec{e}_1$ (blau) und $\vec{e}_2$ (rot) um den Winkel $\varphi$
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Für $\varphi=\pi$, also für eine Drehung um $180^\circ$, erhalten wir wegen $\cos\pi=-1$ und $\sin\pi=0$ die Matrix

```{math}
:label: chap03sec02_r_pi
\mathbf{R}(\pi)=\begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}.
```

Sie dreht den Punkt $(1|0)$ des Einheitskreises einen halben Kreis weiter auf den Punkt $(-1|0)$:

$$\mathbf{R}(\pi)\begin{pmatrix} 1 \\ 0 \end{pmatrix}=\begin{pmatrix} -1 \\ 0 \end{pmatrix}.$$

Das gilt nicht nur für diesen Punkt. Die Drehung um $180^\circ$ macht aus jedem Vektor $\vec{v}$ den Vektor $-\vec{v}$. Dasselbe erhalten wir aber auch ohne Matrix, nämlich durch die Skalarmultiplikation des Vektors mit der Zahl $-1$:

```{math}
:label: chap03sec02_skalarmultiplikation
(-1)\cdot\vec{v}=-\vec{v}.
```

Das zeigt {numref}`Abb. %s <halbdrehung>` für den Einheitsvektor $\vec{e}_1$ und einen beliebigen Vektor $\vec{v}$.

```{figure} pics/halbdrehung.svg
---
width: 420px
name: halbdrehung
---
Die Drehung $\mathbf{R}(\pi)$ am Einheitskreis: Der Einheitsvektor $\vec{e}_1$ und ein beliebiger Vektor $\vec{v}$ (grün) zeigen danach in die entgegengesetzte Richtung
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Für die Drehung um $180^\circ$ gibt es also eine Zahl $s=-1$, deren Skalarmultiplikation die Drehung bedeutet.

Wir fragen uns nun, ob wir auch für andere Drehwinkel Zahlen finden können, deren Skalarmultiplikation die Drehung um diesen Winkel bedeutet.
