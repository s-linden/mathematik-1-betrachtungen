# 3.2 Die Determinante

Wir haben gesehen, dass eine Matrix das Einheitsquadrat auf das Parallelogramm abbildet, das von ihren beiden Spalten aufgespannt wird. Das Einheitsquadrat hat den Flächeninhalt $1$. Welchen Flächeninhalt hat sein Bild?

Für eine $(2\times 2)$-Matrix mit den Spalten $(a|c)$ und $(b|d)$ ist der Flächeninhalt dieses Parallelogramms gleich dem Betrag der Zahl

```{math}
:label: chap03sec02_determinante
\det\mathbf{A}=\det\begin{pmatrix} a & b \\ c & d \end{pmatrix}=a\cdot d-b\cdot c.
```

Diese Zahl heißt die **Determinante** von $\mathbf{A}$. Für die Matrix $\mathbf{A}$ aus {numref}`Abb. %s <einheitsquadrat_bild>` ist $\det\mathbf{A}=2\cdot 1-(-1)\cdot 1=3$. Das Parallelogramm in der Abbildung ist also dreimal so groß wie das Einheitsquadrat.

```{admonition} Zusatz: Warum ist der Flächeninhalt gleich $a\cdot d-b\cdot c$?
:class: dropdown, ohne-formelnummern
Wir nehmen an, dass alle vier Zahlen $a$, $b$, $c$, $d$ positiv sind und die zweite Spalte links oberhalb der ersten liegt. Das Parallelogramm passt dann in ein Rechteck mit der Breite $a+b$ und der Höhe $c+d$. Vom Rechteck bleiben, wenn wir das Parallelogramm herausnehmen, zwei rechtwinklige Dreiecke mit den Katheten $a$ und $c$, zwei rechtwinklige Dreiecke mit den Katheten $b$ und $d$ und zwei kleine Rechtecke mit den Seiten $b$ und $c$ übrig. Der Flächeninhalt des Parallelogramms ist daher

$$(a+b)(c+d)-2\cdot\tfrac{1}{2}a\cdot c-2\cdot\tfrac{1}{2}b\cdot d-2\cdot b\cdot c=a\cdot d-b\cdot c.$$

Zeichnen Sie sich die Situation am besten einmal auf. Für andere Lagen der Spalten geht die Rechnung ähnlich.
```

## Der Flächenfaktor

Die Determinante sagt aber noch mehr. Wir haben in Abschnitt 3.1 gesehen, dass die Matrix das ganze Koordinatengitter mitnimmt und jedes Kästchen des Gitters auf ein gleich großes Parallelogramm abbildet. Jedes Kästchen wird dabei um denselben Faktor $|\det\mathbf{A}|$ größer oder kleiner. Und weil wir jede Fläche, etwa einen Kreis oder die Fläche eines Bauteils, beliebig genau mit kleinen Kästchen auslegen können, gilt:

```{admonition} Merke: Die Determinante ist ein Flächenfaktor
Bildet eine Matrix $\mathbf{A}$ eine Fläche mit dem Inhalt $F$ ab, dann hat die Bildfläche den Inhalt $|\det\mathbf{A}|\cdot F$.
```

Daraus folgt auch eine Rechenregel, die sonst eher unanschaulich wirkt. Führen wir zwei Abbildungen nacheinander aus, erst $\mathbf{B}$ und dann $\mathbf{A}$, dann wird jede Fläche erst um den Faktor $|\det\mathbf{B}|$ und dann um den Faktor $|\det\mathbf{A}|$ verändert. Die Hintereinanderausführung ist das Matrixprodukt $\mathbf{A}\,\mathbf{B}$, und es gilt $\det(\mathbf{A}\,\mathbf{B})=\det\mathbf{A}\cdot\det\mathbf{B}$.

Im Raum, für $(3\times 3)$-Matrizen, ist es genauso. Dort wird der Einheitswürfel auf den Spat abgebildet, der von den drei Spalten aufgespannt wird. Die Determinante ist das Volumen dieses Spats und damit ein Volumenfaktor.

## Das Vorzeichen: Die Orientierung

Die Determinante kann auch negativ sein. Was bedeutet das? Dazu schauen wir auf die Reihenfolge der beiden Spalten. Beim Einheitsquadrat liegt $\vec{e}_2$ vom Vektor $\vec{e}_1$ aus gesehen im mathematisch positiven Drehsinn, also entgegen dem Uhrzeigersinn. Ist $\det\mathbf{A}>0$, dann bleibt das so: Das Bild von $\vec{e}_2$ liegt vom Bild von $\vec{e}_1$ aus gesehen wieder entgegen dem Uhrzeigersinn. Ist dagegen $\det\mathbf{A}<0$, dann hat sich der Drehsinn umgekehrt. Die Ebene ist dann umgeklappt worden, so wie ein Blatt Papier, das wir umdrehen und von der Rückseite betrachten.

```{figure} pics/determinante_vorzeichen.svg
---
name: determinante_vorzeichen
---
Positive Determinante: Der Drehsinn von Blau nach Rot bleibt erhalten. Negative Determinante: Der Drehsinn kehrt sich um. Determinante null: Die Ebene wird auf eine Gerade zusammengedrückt
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

{numref}`Abb. %s <determinante_vorzeichen>` zeigt das für die drei Matrizen

$$\mathbf{A}=\begin{pmatrix} 2 & -1 \\ 1 & 1 \end{pmatrix},\qquad\mathbf{B}=\begin{pmatrix} 1 & 1{,}5 \\ 1 & 0 \end{pmatrix}\qquad\text{und}\qquad\mathbf{C}=\begin{pmatrix} 2 & 1 \\ 1 & 0{,}5 \end{pmatrix}.$$

Für die Spiegelung aus {numref}`Abb. %s <vier_abbildungen>` erhalten wir $\det=1\cdot(-1)-0\cdot 0=-1$. Sie ändert keine Flächeninhalte, klappt die Ebene aber um. Für die Drehung erhalten wir

$$\det\begin{pmatrix} \cos\varphi & -\sin\varphi \\ \sin\varphi & \cos\varphi \end{pmatrix}=\cos^2\varphi+\sin^2\varphi=1.$$

Das ist nichts anderes als der Satz des Pythagoras im Einheitskreis. Eine Drehung ändert weder Flächeninhalte noch den Drehsinn, so wie wir es erwarten.

## Determinante null

Besonders wichtig ist der Fall $\det\mathbf{A}=0$. Dann hat das Bild des Einheitsquadrats den Flächeninhalt null. Die beiden Spalten zeigen in dieselbe Richtung (oder in genau entgegengesetzte Richtungen), und die ganze Ebene wird auf eine Gerade durch den Ursprung zusammengedrückt (rechtes Bild in {numref}`Abb. %s <determinante_vorzeichen>`). Bei der Matrix $\mathbf{C}$ ist die zweite Spalte genau die Hälfte der ersten, und tatsächlich ist $\det\mathbf{C}=2\cdot 0{,}5-1\cdot 1=0$.

Dabei geht Information verloren: Viele verschiedene Punkte landen auf demselben Bildpunkt, und wir können aus dem Bildpunkt nicht mehr ablesen, woher er kam. Eine solche Abbildung lässt sich deshalb nicht umkehren. Das ist der anschauliche Grund dafür, dass eine Matrix mit Determinante null keine Inverse hat und dass ein lineares Gleichungssystem $\mathbf{A}\,\vec{x}=\vec{b}$ mit $\det\mathbf{A}=0$ keine eindeutige Lösung hat.
