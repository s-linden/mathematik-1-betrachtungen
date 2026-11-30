# 3.2 Drehmatrix und Skalarmultiplikation

Einen Vektor der Ebene drehen wir um den Winkel $\varphi$, indem wir ihn mit der Drehmatrix

```{math}
:label: chap03sec02_drehmatrix
\mathbf{D}(\varphi)=\begin{pmatrix} \cos\varphi & -\sin\varphi \\ \sin\varphi & \cos\varphi \end{pmatrix}
```

multiplizieren. Ihre Spalten können wir mit dem Merksatz aus Abschnitt 3.1 am Einheitskreis ablesen: Der Einheitsvektor $\vec{e}_1$ landet nach der Drehung auf dem Punkt $(\cos\varphi\,|\,\sin\varphi)$ des Einheitskreises, und der Einheitsvektor $\vec{e}_2$ landet auf dem Punkt $(-\sin\varphi\,|\,\cos\varphi)$.

Für $\varphi=\tfrac{\pi}{2}$ erhalten wir die Vierteldrehung $\mathbf{R}=\mathbf{D}\!\left(\tfrac{\pi}{2}\right)$. Zweimal hintereinander angewendet dreht sie jeden Vektor um $180^\circ$ ({numref}`Abb. %s <vierteldrehung>`):

```{math}
:label: chap03sec02_r_quadrat
\mathbf{R}^2=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}=\begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}.
```

```{figure} pics/vierteldrehung.svg
---
width: 420px
name: vierteldrehung
---
Die Vierteldrehung $\mathbf{R}$ dreht jeden Vektor um einen rechten Winkel. Zweimal angewendet, zeigt der Vektor in die entgegengesetzte Richtung: $\mathbf{R}^2\vec{v}=-\vec{v}$
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Die Drehung um $180^\circ$ macht aus jedem Vektor $\vec{v}$ den Vektor $-\vec{v}$. Dasselbe erhalten wir aber auch ohne Matrix, nämlich durch die Skalarmultiplikation des Vektors mit der Zahl $-1$:

$$(-1)\cdot\vec{v}=-\vec{v}.$$

Für die Drehung um $180^\circ$ gibt es also eine Zahl, deren Multiplikation die Drehung bedeutet.

Wir fragen uns nun, ob wir auch für andere Drehwinkel Zahlen finden können, deren Multiplikation die Drehung um diesen Winkel bedeutet.
