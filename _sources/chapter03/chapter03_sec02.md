# 3.2 Drehmatrix und Skalarmultiplikation

Wir drehen nun die Punkte des Einheitskreises um den Ursprung $\mathcal{O}$. Einen Vektor der Ebene drehen wir um den Winkel $\varphi$, indem wir ihn mit der Drehmatrix

```{math}
:label: chap03sec02_drehmatrix
\mathbf{R}(\varphi)=\begin{pmatrix} \cos\varphi & -\sin\varphi \\ \sin\varphi & \cos\varphi \end{pmatrix}
```

multiplizieren. Ihre Spalten lesen wir mit dem Merksatz aus Abschnitt 3.1 am Einheitskreis ab: Der Einheitsvektor $\vec{e}_1$ zeigt auf den Punkt $(1|0)$ des Einheitskreises. Nach der Drehung zeigt er auf den Punkt $(\cos\varphi\,|\,\sin\varphi)$. Der Einheitsvektor $\vec{e}_2$ zeigt auf den Punkt $(0|1)$. Nach der Drehung zeigt er auf den Punkt $(-\sin\varphi\,|\,\cos\varphi)$.

Für $\varphi=\tfrac{\pi}{2}$ erhalten wir die Vierteldrehung

$$\mathbf{R}\!\left(\tfrac{\pi}{2}\right)=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}.$$

Wir wenden sie immer wieder auf den Punkt $(1|0)$ des Einheitskreises an:

$$\mathbf{R}\!\left(\tfrac{\pi}{2}\right)\begin{pmatrix} 1 \\ 0 \end{pmatrix}=\begin{pmatrix} 0 \\ 1 \end{pmatrix},\qquad\mathbf{R}\!\left(\tfrac{\pi}{2}\right)\begin{pmatrix} 0 \\ 1 \end{pmatrix}=\begin{pmatrix} -1 \\ 0 \end{pmatrix},$$

$$\mathbf{R}\!\left(\tfrac{\pi}{2}\right)\begin{pmatrix} -1 \\ 0 \end{pmatrix}=\begin{pmatrix} 0 \\ -1 \end{pmatrix},\qquad\mathbf{R}\!\left(\tfrac{\pi}{2}\right)\begin{pmatrix} 0 \\ -1 \end{pmatrix}=\begin{pmatrix} 1 \\ 0 \end{pmatrix}.$$

Mit jeder Vierteldrehung wandert der Punkt einen Viertelkreis weiter ({numref}`Abb. %s <vierteldrehung>`). Nach vier Vierteldrehungen ist er wieder am Ausgangspunkt.

```{figure} pics/vierteldrehung.svg
---
width: 420px
name: vierteldrehung
---
Die Vierteldrehung $\mathbf{R}\!\left(\tfrac{\pi}{2}\right)$ am Einheitskreis: Zweimal angewendet, zeigt der Einheitsvektor $\vec{e}_1$ in die entgegengesetzte Richtung
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Nach zwei Vierteldrehungen, also nach einer Drehung um $180^\circ$, ist aus dem Punkt $(1|0)$ der Punkt $(-1|0)$ geworden. Das gilt nicht nur für diesen Punkt, denn

```{math}
:label: chap03sec02_r_quadrat
\mathbf{R}\!\left(\tfrac{\pi}{2}\right)^2=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}=\begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}.
```

Die Drehung um $180^\circ$ macht also aus jedem Vektor $\vec{v}$ den Vektor $-\vec{v}$. Dasselbe erhalten wir aber auch ohne Matrix, nämlich durch die Skalarmultiplikation des Vektors mit der Zahl $-1$:

```{math}
:label: chap03sec02_skalarmultiplikation
(-1)\cdot\vec{v}=-\vec{v}.
```

Für die Drehung um $180^\circ$ gibt es also eine Zahl, deren Multiplikation die Drehung bedeutet.

Wir fragen uns nun, ob wir auch für andere Drehwinkel Zahlen finden können, deren Multiplikation die Drehung um diesen Winkel bedeutet.
