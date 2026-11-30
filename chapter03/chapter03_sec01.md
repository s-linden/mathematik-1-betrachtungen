# 3.1 Die Spalten einer Matrix

Wir arbeiten wieder mit einem kartesischen Koordinatensystem mit den Achsen $1$ und $2$ und dem Ursprung $\mathcal{O}$. Jeden Punkt $P\,(x|y)$ der Ebene beschreiben wir durch seinen Ortsvektor, also den Pfeil vom Ursprung zum Punkt $P$:

$$\vec{x}=\begin{pmatrix} x \\ y \end{pmatrix}.$$

Eine $(2\times 2)$-Matrix $\mathbf{A}$ macht aus jedem solchen Vektor einen neuen Vektor. Wir multiplizieren dazu die Matrix mit dem Vektor, „Zeile mal Spalte“:

```{math}
:label: chap03sec01_matrix_mal_vektor
\mathbf{A}\,\vec{x}=\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix}=\begin{pmatrix} a\cdot x+b\cdot y \\ c\cdot x+d\cdot y \end{pmatrix}.
```

Der Punkt $P$ wird also auf einen neuen Punkt abgebildet, dessen Ortsvektor $\mathbf{A}\,\vec{x}$ ist. Das gilt für jeden Punkt der Ebene. Die Matrix $\mathbf{A}$ ist damit eine *Abbildung*: Sie verschiebt alle Punkte der Ebene an neue Orte.

## Wohin gehen die Einheitsvektoren?

Um zu verstehen, was eine Matrix mit der Ebene macht, müssen wir zum Glück nicht alle Punkte einzeln ausrechnen. Es reicht, zwei Vektoren zu betrachten, nämlich die beiden Einheitsvektoren

$$\vec{e}_1=\begin{pmatrix} 1 \\ 0 \end{pmatrix}\qquad\text{und}\qquad\vec{e}_2=\begin{pmatrix} 0 \\ 1 \end{pmatrix}.$$

Sie zeigen vom Ursprung aus genau ein Stück nach rechts und genau ein Stück nach oben. Setzen wir sie in Formel {eq}`chap03sec01_matrix_mal_vektor` ein, erhalten wir

$$\mathbf{A}\,\vec{e}_1=\begin{pmatrix} {\color{#1565C0}a} \\ {\color{#1565C0}c} \end{pmatrix}\qquad\text{und}\qquad\mathbf{A}\,\vec{e}_2=\begin{pmatrix} {\color{#C62828}b} \\ {\color{#C62828}d} \end{pmatrix}.$$

Das Bild von $\vec{e}_1$ ist also die erste Spalte der Matrix, und das Bild von $\vec{e}_2$ ist die zweite Spalte:

$$\mathbf{A}=\begin{pmatrix} {\color{#1565C0}a} & {\color{#C62828}b} \\ {\color{#1565C0}c} & {\color{#C62828}d} \end{pmatrix}.$$

```{admonition} Merke: Die Spalten einer Matrix sind die Bilder der Einheitsvektoren
In der ersten Spalte einer Matrix steht, wohin die Matrix den Einheitsvektor $\vec{e}_1$ abbildet. In der zweiten Spalte steht, wohin sie den Einheitsvektor $\vec{e}_2$ abbildet.
```

```{figure} pics/einheitsquadrat_bild.svg
---
width: 460px
name: einheitsquadrat_bild
---
Die Matrix $\mathbf{A}$ aus Formel {eq}`chap03sec01_beispielmatrix` bildet die Einheitsvektoren $\vec{e}_1$ und $\vec{e}_2$ auf ihre beiden Spalten ab
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Ein Beispiel zeigt {numref}`Abb. %s <einheitsquadrat_bild>` mit der Matrix

```{math}
:label: chap03sec01_beispielmatrix
\mathbf{A}=\begin{pmatrix} {\color{#1565C0}2} & {\color{#C62828}-1} \\ {\color{#1565C0}1} & {\color{#C62828}1} \end{pmatrix}.
```

Der Einheitsvektor $\vec{e}_1$ wird auf den blauen Pfeil $(2|1)$ abgebildet, der Einheitsvektor $\vec{e}_2$ auf den roten Pfeil $(-1|1)$.

