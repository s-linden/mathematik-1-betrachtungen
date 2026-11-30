# 3.3 Eigenvektoren und Symmetrie

Schauen wir noch einmal auf {numref}`Abb. %s <einheitsquadrat_bild>`. Die Matrix $\mathbf{A}$ verändert nicht nur die Längen der Vektoren, sie dreht sie auch. Der Einheitsvektor $\vec{e}_1$ zeigt nach rechts, sein Bild $(2|1)$ zeigt schräg nach oben. Die meisten Vektoren ändern bei einer Abbildung ihre Richtung. Interessant sind deshalb die Ausnahmen: Gibt es Vektoren, die ihre Richtung behalten und nur gestreckt oder gestaucht werden?

Ein solcher Vektor $\vec{v}\neq\vec{0}$ heißt **Eigenvektor** der Matrix $\mathbf{A}$. Für ihn gilt

```{math}
:label: chap03sec03_eigenwertgleichung
\mathbf{A}\,\vec{v}=\lambda\cdot\vec{v}
```

mit einer Zahl $\lambda$, dem zugehörigen **Eigenwert**. Der Eigenwert sagt, um welchen Faktor der Eigenvektor gestreckt wird. Ist $\lambda$ negativ, dann zeigt das Bild in die entgegengesetzte Richtung, liegt aber immer noch auf derselben Geraden durch den Ursprung. Eigenvektoren beschreiben also die Richtungen, die eine Abbildung *unverändert lässt*. Sie sind gewissermaßen die Achsen, an denen die Abbildung „angreift“.

## Ein Beispiel: eine symmetrische Matrix

Wir betrachten die Matrix

```{math}
:label: chap03sec03_symmetrische_matrix
\mathbf{S}=\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}.
```

Sie ist *symmetrisch*: Spiegeln wir ihre Einträge an der Hauptdiagonalen, bleibt sie unverändert. Probieren wir die Vektoren $(1|1)$ und $(1|-1)$ aus:

$$\mathbf{S}\begin{pmatrix} 1 \\ 1 \end{pmatrix}=\begin{pmatrix} 3 \\ 3 \end{pmatrix}=3\cdot\begin{pmatrix} 1 \\ 1 \end{pmatrix}\qquad\text{und}\qquad\mathbf{S}\begin{pmatrix} 1 \\ -1 \end{pmatrix}=\begin{pmatrix} 1 \\ -1 \end{pmatrix}=1\cdot\begin{pmatrix} 1 \\ -1 \end{pmatrix}.$$

Beide Vektoren sind Eigenvektoren. Der erste wird um den Faktor $3$ gestreckt, der zweite bleibt, wie er ist. Und die beiden Eigenvektoren stehen senkrecht aufeinander.

```{figure} pics/eigenvektoren_symmetrisch.svg
---
width: 460px
name: eigenvektoren_symmetrisch
---
Die symmetrische Matrix $\mathbf{S}$ bildet den Einheitskreis (gestrichelt) auf eine Ellipse ab. Die grauen Pfeile zeigen, wohin einige Punkte des Kreises wandern. Nur in Richtung der Eigenvektoren $\vec{v}_1$ (blau) und $\vec{v}_2$ (rot) bleibt die Richtung erhalten. Die beiden Eigenrichtungen stehen senkrecht aufeinander
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

{numref}`Abb. %s <eigenvektoren_symmetrisch>` zeigt, was das bedeutet. Die Matrix $\mathbf{S}$ bildet den Einheitskreis auf eine Ellipse ab. Die Achsen der Ellipse liegen genau in den Richtungen der Eigenvektoren, und ihre Halbachsen sind die Eigenwerte $3$ und $1$. Die Abbildung ist also eine reine Streckung, nur nicht entlang der Koordinatenachsen, sondern entlang zweier anderer, senkrecht aufeinander stehender Achsen. Betrachten wir die Ebene in einem Koordinatensystem, dessen Achsen in die Eigenrichtungen zeigen, dann ist $\mathbf{S}$ eine ganz gewöhnliche Streckung wie in {numref}`Abb. %s <vier_abbildungen>`, mit den Faktoren $3$ und $1$.

## Wie findet man Eigenvektoren?

Formel {eq}`chap03sec03_eigenwertgleichung` können wir umschreiben zu $(\mathbf{A}-\lambda\,\mathbf{E}_{2})\,\vec{v}=\vec{0}$, wobei $\mathbf{E}_{2}$ die Einheitsmatrix ist. Die Matrix $\mathbf{A}-\lambda\,\mathbf{E}_{2}$ bildet also einen Vektor $\vec{v}\neq\vec{0}$ auf den Nullvektor ab. Das kann nur passieren, wenn sie die Ebene zusammendrückt, und das heißt nach Abschnitt 3.2: Ihre Determinante ist null. Die Eigenwerte sind also die Lösungen der Gleichung

```{math}
:label: chap03sec03_charakteristische_gleichung
\det(\mathbf{A}-\lambda\,\mathbf{E}_{2})=0.
```

Für die Matrix $\mathbf{S}$ lautet sie $(2-\lambda)^2-1=0$, mit den Lösungen $\lambda_1=3$ und $\lambda_2=1$. Das sind genau die Eigenwerte, die wir oben durch Ausprobieren gefunden haben.

## Was Symmetrie bedeutet

Dass die Eigenwerte von $\mathbf{S}$ reell sind und die Eigenvektoren senkrecht aufeinander stehen, ist kein Zufall. Das gilt für jede symmetrische Matrix.

```{admonition} Merke: Symmetrische Matrizen sind reine Streckungen
Eine symmetrische Matrix hat stets reelle Eigenwerte und senkrecht aufeinander stehende Eigenrichtungen. Sie streckt (oder staucht) die Ebene entlang zweier senkrechter Achsen und dreht dabei nichts.
```

```{admonition} Zusatz: Warum ist das so?
:class: dropdown, ohne-formelnummern
Für eine symmetrische Matrix $\begin{pmatrix} a & b \\ b & d \end{pmatrix}$ lautet Gleichung {eq}`chap03sec03_charakteristische_gleichung`

$$\lambda^2-(a+d)\,\lambda+a\cdot d-b^2=0.$$

Unter der Wurzel der $p$-$q$-Formel steht, bis auf den Faktor $\tfrac{1}{4}$, die Zahl $(a+d)^2-4\,(a\cdot d-b^2)=(a-d)^2+4\,b^2$. Sie ist als Summe von Quadraten nie negativ. Die Eigenwerte sind also immer reell.

Dass die Eigenvektoren senkrecht aufeinander stehen, liegt an der Symmetrie. Rechnen Sie nach, dass für eine symmetrische Matrix $(\mathbf{S}\,\vec{v})\cdot\vec{w}=\vec{v}\cdot(\mathbf{S}\,\vec{w})$ für alle Vektoren $\vec{v}$ und $\vec{w}$ gilt. Sind nun $\vec{v}_1$ und $\vec{v}_2$ Eigenvektoren zu verschiedenen Eigenwerten $\lambda_1\neq\lambda_2$, dann folgt daraus $\lambda_1\,\vec{v}_1\cdot\vec{v}_2=\lambda_2\,\vec{v}_1\cdot\vec{v}_2$. Das geht nur, wenn $\vec{v}_1\cdot\vec{v}_2=0$ ist, also wenn die beiden Eigenvektoren senkrecht aufeinander stehen.
```

Bei Matrizen, die nicht symmetrisch sind, ist das anders. Die Scherung aus {numref}`Abb. %s <vier_abbildungen>` hat nur eine einzige Eigenrichtung, nämlich die $1$-Achse. Alle anderen Vektoren werden zur Seite gekippt. Und die Drehung um einen Winkel $\varphi$, der kein Vielfaches von $\pi$ ist, hat gar keine Eigenrichtung: Sie dreht jeden Vektor, keiner behält seine Richtung.

Für die Technik ist die Aussage über symmetrische Matrizen sehr wichtig, denn viele Größen der Mechanik werden durch symmetrische Matrizen beschrieben. Ein Beispiel ist der Spannungszustand in einem Bauteil. Er wird durch eine symmetrische Matrix beschrieben, den Spannungstensor. Seine Eigenwerte sind die *Hauptspannungen* und seine Eigenrichtungen die *Hauptspannungsrichtungen*. In diesen senkrecht aufeinander stehenden Richtungen wird das Material nur gezogen oder gedrückt, aber nicht geschert. Ebenso hat jeder starre Körper drei senkrecht aufeinander stehende *Hauptträgheitsachsen*. Das sind die Eigenrichtungen seines (symmetrischen) Trägheitstensors.
