# 3.5 Die imaginäre Einheit als Drehung

Im vorherigen Abschnitt haben wir eine Abbildung gefunden, die zweimal ausgeführt dasselbe bewirkt wie die Multiplikation mit $-1$. Jetzt führen wir eine neue Zahl ein, deren Multiplikation genau diese Abbildung ist.

## Die Gaußsche Zahlenebene

Die reellen Zahlen stellen wir uns als Zahlenstrahl vor. Wir legen diesen Zahlenstrahl auf die $1$-Achse unseres Koordinatensystems. Die Zahl $1$ ist dann der Einheitsvektor $\vec{e}_1$, und die Multiplikation mit einer reellen Zahl $r$ streckt diesen Zahlenstrahl um den Faktor $r$. Die Multiplikation mit $-1$ ist, wie wir gesehen haben, eine halbe Drehung um den Ursprung. Sie dreht die Zahl $1$ auf die Zahl $-1$.

Nun führen wir eine neue Zahl $\mathrm{i}$ ein, die **imaginäre Einheit**, und legen fest: Die Multiplikation mit $\mathrm{i}$ ist die Vierteldrehung. Sie dreht also zum Beispiel die Zahl $1$ um einen Viertelkreis. Wir erhalten den Punkt $(0|1)$ auf der $2$-Achse. Diesen Punkt nennen wir ebenfalls $\mathrm{i}$, denn es ist $\mathrm{i}\cdot 1=\mathrm{i}$. Eine weitere Multiplikation mit $\mathrm{i}$ dreht noch einmal um einen Viertelkreis, und wir landen bei $-1$:

```{math}
:label: chap03sec05_i_quadrat
\mathrm{i}^2=-1.
```

Das ist genau Gleichung {eq}`chap03sec04_r_quadrat`, nur in der Sprache der Zahlen statt der Matrizen. Die $1$-Achse heißt jetzt **reelle Achse**, die $2$-Achse heißt **imaginäre Achse**, und die Ebene heißt **Gaußsche Zahlenebene**. Jeder Punkt $(a|b)$ dieser Ebene entspricht der **komplexen Zahl**

$$z=a+b\,\mathrm{i}.$$

Wir gehen $a$ Stücke in Richtung der $1$ und $b$ Stücke in Richtung von $\mathrm{i}$, genau wie wir es in Abschnitt 3.1 mit den Einheitsvektoren getan haben.

## Multiplikation mit einer komplexen Zahl

Was macht die Multiplikation mit einer komplexen Zahl $z=a+b\,\mathrm{i}$ mit der Ebene? Wir betrachten sie als Abbildung und benutzen den Merksatz aus Abschnitt 3.1: Wir schauen, wohin die beiden „Einheitsvektoren“ $1$ und $\mathrm{i}$ abgebildet werden. Mit Gleichung {eq}`chap03sec05_i_quadrat` erhalten wir

$$z\cdot 1=a+b\,\mathrm{i}\qquad\text{und}\qquad z\cdot\mathrm{i}=a\,\mathrm{i}+b\,\mathrm{i}^2=-b+a\,\mathrm{i}.$$

Die Bilder sind also die Punkte $(a|b)$ und $(-b|a)$. Das sind die Spalten der Matrix

```{math}
:label: chap03sec05_matrix_von_z
\mathbf{Z}=\begin{pmatrix} {\color{#1565C0}a} & {\color{#C62828}-b} \\ {\color{#1565C0}b} & {\color{#C62828}a} \end{pmatrix}=a\cdot\mathbf{E}_{2}+b\cdot\mathbf{R}.
```

Die Multiplikation mit $z$ ist also eine Abbildung der Ebene, und ihre Matrix ist $a\cdot\mathbf{E}_{2}+b\cdot\mathbf{R}$: Die Multiplikation mit der reellen Zahl $1$ ist die Einheitsmatrix $\mathbf{E}_{2}$, und die Multiplikation mit der imaginären Einheit $\mathrm{i}$ ist die Vierteldrehung $\mathbf{R}$.

```{figure} pics/multiplikation_mit_z.svg
---
width: 480px
name: multiplikation_mit_z
---
Die Multiplikation mit $z=2+\mathrm{i}$ bildet das Einheitsquadrat (gestrichelt) auf ein gedrehtes und vergrößertes Quadrat ab. Sie ist eine Drehung um den Winkel $\varphi$ mit einer Streckung um den Faktor $|z|$
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

{numref}`Abb. %s <multiplikation_mit_z>` zeigt das für $z=2+\mathrm{i}$. Die Zahl $1$ geht über in $2+\mathrm{i}$, und die Zahl $\mathrm{i}$ geht über in $-1+2\,\mathrm{i}$. Das Einheitsquadrat wird nicht verzerrt, sondern bleibt ein Quadrat. Es wird nur gedreht und vergrößert. Das gilt für jede komplexe Zahl. Bezeichnen wir mit $|z|=\sqrt{a^2+b^2}$ den Abstand des Punkts $(a|b)$ vom Ursprung und mit $\varphi$ seinen Winkel zur reellen Achse, dann ist nach dem Einheitskreis $a=|z|\cdot\cos\varphi$ und $b=|z|\cdot\sin\varphi$, und Formel {eq}`chap03sec05_matrix_von_z` wird zu

```{math}
:label: chap03sec05_drehstreckung
\mathbf{Z}=|z|\cdot\begin{pmatrix} \cos\varphi & -\sin\varphi \\ \sin\varphi & \cos\varphi \end{pmatrix}.
```

```{admonition} Merke: Multiplizieren heißt Drehen und Strecken
Die Multiplikation mit einer komplexen Zahl $z$ dreht die Gaußsche Zahlenebene um den Winkel $\varphi$ von $z$ und streckt sie um den Betrag $|z|$.
```

## Rückblick auf Determinante und Eigenwerte

Mit dem, was wir in diesem Kapitel über Matrizen gelernt haben, können wir nun auch die Matrix $\mathbf{Z}$ verstehen. Ihre Determinante ist

$$\det\mathbf{Z}=a\cdot a-(-b)\cdot b=a^2+b^2=|z|^2.$$

Das passt zur Abbildung: Das Einheitsquadrat wird auf ein Quadrat mit der Seitenlänge $|z|$ abgebildet, und dessen Flächeninhalt ist $|z|^2$. Die Determinante ist außerdem positiv, denn eine Drehstreckung klappt die Ebene nicht um.

Die Eigenwerte von $\mathbf{Z}$ sind die Lösungen von $\det(\mathbf{Z}-\lambda\,\mathbf{E}_{2})=(a-\lambda)^2+b^2=0$. Für $b\neq 0$ gibt es keine reellen Lösungen, denn eine echte Drehung lässt keine Richtung unverändert. Mit der imaginären Einheit können wir die Gleichung aber lösen: Aus $(a-\lambda)^2=-b^2$ folgt $a-\lambda=\pm b\,\mathrm{i}$ und damit

$$\lambda_{1,2}=a\pm b\,\mathrm{i}.$$

Die Eigenwerte der Matrix $\mathbf{Z}$ sind also die Zahl $z=a+b\,\mathrm{i}$ selbst und ihr Spiegelbild $a-b\,\mathrm{i}$ an der reellen Achse, die *konjugiert komplexe* Zahl $\bar{z}$. Für die Drehmatrix um den Winkel $\varphi$ sind das die Zahlen $\cos\varphi\pm\mathrm{i}\,\sin\varphi$. Das sind die Punkte des Einheitskreises zum Winkel $\varphi$ und $-\varphi$, mit denen wir in Kapitel 2 die Werte von Sinus und Cosinus eingeführt haben.

Damit schließt sich der Kreis. Die imaginäre Einheit ist keine rätselhafte „eingebildete“ Zahl, sondern die Vierteldrehung der Ebene. Komplexe Zahlen sind Drehstreckungen, und ihre Multiplikation ist das Hintereinanderausführen von Drehstreckungen. Genau deshalb eignen sie sich so gut, um alles zu beschreiben, was sich dreht oder schwingt, von der Radiuslinie im Einheitskreis bis zum Wechselstrom.
