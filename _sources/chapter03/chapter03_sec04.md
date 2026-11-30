# 3.4 Die Vierteldrehung

Wir schauen uns nun eine besondere Drehung genauer an, nämlich die Drehung um einen Viertelkreis, also um den Winkel $\varphi=\tfrac{\pi}{2}$. Wegen $\cos\tfrac{\pi}{2}=0$ und $\sin\tfrac{\pi}{2}=1$ lautet ihre Drehmatrix

```{math}
:label: chap03sec04_vierteldrehung
\mathbf{R}=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}.
```

Wir können sie auch direkt mit dem Merksatz aus Abschnitt 3.1 ablesen. Der Einheitsvektor $\vec{e}_1$ zeigt nach rechts. Nach einer Vierteldrehung zeigt er nach oben, also auf $(0|1)$. Das ist die erste Spalte. Der Einheitsvektor $\vec{e}_2$ zeigt nach oben. Nach einer Vierteldrehung zeigt er nach links, also auf $(-1|0)$. Das ist die zweite Spalte.

## Keine Richtung bleibt erhalten

Die Vierteldrehung dreht jeden Vektor um einen rechten Winkel. Kein Vektor behält seine Richtung, und kein Vektor zeigt danach in die entgegengesetzte Richtung. Die Matrix $\mathbf{R}$ hat also keinen Eigenvektor. Das zeigt auch die Rechnung. Gleichung {eq}`chap03sec03_charakteristische_gleichung` lautet für $\mathbf{R}$

```{math}
:label: chap03sec04_charakteristische_gleichung
\det\begin{pmatrix} -\lambda & -1 \\ 1 & -\lambda \end{pmatrix}=\lambda^2+1=0.
```

Diese Gleichung hat keine reelle Lösung, denn $\lambda^2$ ist für jede reelle Zahl $\lambda$ größer oder gleich null, und $\lambda^2+1$ ist deshalb mindestens $1$. Rechnung und Anschauung passen zusammen.

## Zweimal drehen

Was passiert, wenn wir die Vierteldrehung zweimal hintereinander ausführen? Zwei Vierteldrehungen ergeben eine halbe Drehung. Jeder Vektor zeigt danach genau in die entgegengesetzte Richtung ({numref}`Abb. %s <vierteldrehung>`). Rechnen wir nach:

```{math}
:label: chap03sec04_r_quadrat
\mathbf{R}^2=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}=\begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}=-\mathbf{E}.
```

```{figure} pics/vierteldrehung.svg
---
width: 420px
name: vierteldrehung
---
Die Vierteldrehung $\mathbf{R}$ dreht jeden Vektor um einen rechten Winkel. Zweimal angewendet, zeigt der Vektor in die entgegengesetzte Richtung: $\mathbf{R}^2\vec{v}=-\vec{v}$. Nach vier Vierteldrehungen ist er wieder am Ausgangspunkt
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Die Matrix $-\mathbf{E}$ macht aus jedem Vektor $\vec{v}$ den Vektor $-\vec{v}$. Sie tut also mit der Ebene genau das, was die Multiplikation mit der Zahl $-1$ mit einem Vektor tut.

## Zahlen als Abbildungen

Diesen Gedanken wollen wir ernst nehmen. Eine reelle Zahl $r$ können wir als die Matrix $r\cdot\mathbf{E}$ auffassen. Diese Matrix streckt jeden Vektor um den Faktor $r$, in alle Richtungen gleich. Die Multiplikation zweier Zahlen entspricht dann dem Hintereinanderausführen zweier solcher Streckungen. Die Zahl $-1$ gehört zur Matrix $-\mathbf{E}$, und die ist, wie wir gesehen haben, eine halbe Drehung.

Nun fragen wir: Gibt es eine Zahl, die mit sich selbst multipliziert $-1$ ergibt? Unter den reellen Zahlen gibt es keine, denn das Quadrat einer reellen Zahl ist nie negativ. Aber als Abbildung gibt es eine Antwort: Wir suchen etwas, das zweimal hintereinander ausgeführt eine halbe Drehung ergibt. Das ist die Vierteldrehung $\mathbf{R}$, denn nach Gleichung {eq}`chap03sec04_r_quadrat` ist $\mathbf{R}^2=-\mathbf{E}$.

```{admonition} Merke: Die Vierteldrehung ist eine „Wurzel aus −1“
Die Multiplikation mit $-1$ ist eine halbe Drehung der Ebene. Die Vierteldrehung $\mathbf{R}$ ergibt zweimal angewendet eine halbe Drehung. In diesem Sinn ist $\mathbf{R}$ eine Wurzel aus $-1$.
```

(Auch die Vierteldrehung in die andere Richtung, also im Uhrzeigersinn, ergibt zweimal angewendet eine halbe Drehung. Ihre Matrix ist $-\mathbf{R}$, und auch für sie gilt $(-\mathbf{R})^2=-\mathbf{E}$. Es gibt also zwei solche Wurzeln, so wie $2$ und $-2$ beide Wurzeln aus $4$ sind.)
