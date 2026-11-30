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

Warum reichen diese zwei Spalten aus, um die ganze Abbildung zu kennen? Jeder Vektor $\vec{x}$ setzt sich aus den beiden Einheitsvektoren zusammen: Wir gehen $x$ Stücke nach rechts und $y$ Stücke nach oben, also $\vec{x}=x\cdot\vec{e}_1+y\cdot\vec{e}_2$. Ein Blick auf Formel {eq}`chap03sec01_matrix_mal_vektor` zeigt, dass die Matrix diese Zusammensetzung erhält:

$$\mathbf{A}\,\vec{x}=x\cdot\mathbf{A}\,\vec{e}_1+y\cdot\mathbf{A}\,\vec{e}_2.$$

Der Bildpunkt entsteht also, indem wir $x$ Stücke in Richtung der ersten Spalte gehen und $y$ Stücke in Richtung der zweiten Spalte. Die Spalten übernehmen die Rolle der Einheitsvektoren. Man nennt eine Abbildung mit dieser Eigenschaft *linear*.

```{figure} pics/einheitsquadrat_bild.svg
---
width: 460px
name: einheitsquadrat_bild
---
Die Matrix $\mathbf{A}$ aus Formel {eq}`chap03sec01_beispielmatrix` bildet das Einheitsquadrat (gestrichelt) auf ein Parallelogramm ab. Das Koordinatengitter wird mit abgebildet (hellgrau)
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Ein Beispiel zeigt {numref}`Abb. %s <einheitsquadrat_bild>` mit der Matrix

```{math}
:label: chap03sec01_beispielmatrix
\mathbf{A}=\begin{pmatrix} {\color{#1565C0}2} & {\color{#C62828}-1} \\ {\color{#1565C0}1} & {\color{#C62828}1} \end{pmatrix}.
```

Der Einheitsvektor $\vec{e}_1$ wird auf den blauen Pfeil $(2|1)$ abgebildet, der Einheitsvektor $\vec{e}_2$ auf den roten Pfeil $(-1|1)$. Das Einheitsquadrat, das von $\vec{e}_1$ und $\vec{e}_2$ aufgespannt wird, geht dabei in das Parallelogramm über, das von den beiden Spalten aufgespannt wird. Und weil jeder Punkt sich aus den Einheitsvektoren zusammensetzt, wird das ganze Koordinatengitter mitgenommen: Aus den Kästchen des Gitters werden lauter gleiche Parallelogramme. Geraden bleiben Geraden, parallele Geraden bleiben parallel, und der Ursprung bleibt, wo er ist.

## Vier typische Abbildungen

Mit dem Merksatz können wir Matrizen nun „lesen“. In {numref}`Abb. %s <vier_abbildungen>` sind vier typische Abbildungen dargestellt, jeweils mit dem Einheitsquadrat (gestrichelt) und seinem Bild.

```{figure} pics/vier_abbildungen.svg
---
name: vier_abbildungen
---
Streckung, Scherung, Spiegelung und Drehung, jeweils angewendet auf das Einheitsquadrat (gestrichelt). Blau ist das Bild von $\vec{e}_1$, rot das Bild von $\vec{e}_2$
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

$$\underbrace{\begin{pmatrix} 1{,}6 & 0 \\ 0 & 0{,}7 \end{pmatrix}}_{\text{Streckung}}\qquad\underbrace{\begin{pmatrix} 1 & 0{,}8 \\ 0 & 1 \end{pmatrix}}_{\text{Scherung}}\qquad\underbrace{\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}}_{\text{Spiegelung}}\qquad\underbrace{\begin{pmatrix} \cos\varphi & -\sin\varphi \\ \sin\varphi & \cos\varphi \end{pmatrix}}_{\text{Drehung}}$$

Die **Streckung** lässt die Richtungen der Einheitsvektoren unverändert und ändert nur ihre Längen: $\vec{e}_1$ wird auf das $1{,}6$-Fache gestreckt, $\vec{e}_2$ auf das $0{,}7$-Fache gestaucht. Bei der **Scherung** bleibt $\vec{e}_1$, wie es ist, während $\vec{e}_2$ zur Seite gekippt wird. Das Quadrat wird dabei schief, wie ein Stapel Papier, den man seitlich anschiebt. Die **Spiegelung** an der $1$-Achse lässt $\vec{e}_1$ ebenfalls unverändert und klappt $\vec{e}_2$ nach unten.

Die **Drehung** um den Winkel $\varphi$ kennen wir schon aus dem Einheitskreis. Drehen wir $\vec{e}_1$ um $\varphi$, landet seine Spitze auf dem Punkt $P\,(\cos\varphi\,|\,\sin\varphi)$ des Einheitskreises ({numref}`Abb. %s <dreieck_ankathete_gegenkathete>`). Das ist die erste Spalte der Drehmatrix. Der Einheitsvektor $\vec{e}_2$ steht senkrecht auf $\vec{e}_1$ und wird um denselben Winkel gedreht. Seine Spitze landet deshalb auf dem Punkt $(-\sin\varphi\,|\,\cos\varphi)$, und das ist die zweite Spalte. Die Drehmatrix müssen wir uns also nicht merken. Wir können sie jederzeit aus dem Einheitskreis ablesen.
