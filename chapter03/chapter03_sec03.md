# 3.3 Die imaginäre Einheit und die Normaldarstellung komplexer Zahlen

Keine reelle Zahl $s$ hat die Eigenschaft $s^2=-1$. Aber *stellen wir uns doch mal eine Zahl vor*, die diese Eigenschaft hat. Wir nennen sie eine **imaginäre Einheit**. Wir kürzen sie daher mit dem Buchstaben $\mathrm{i}$ ab und können also schreiben:

```{math}
:label: chap03sec03_i_quadrat
\mathrm{i}^2=-1.
```

Skalarmultiplikation mit $\mathrm{i}$ bedeutet also nach {eq}`chap03sec02_s_gesucht` eine Drehung um $\tfrac{\pi}{2}$. Drehen wir zum Beispiel den Einheitsvektor in $1$-Richtung, $\vec{e}_1=\begin{pmatrix} 1 \\ 0 \end{pmatrix}$, um $\tfrac{\pi}{2}$:

$$\mathrm{i}\cdot\vec{e}_1.$$

Das Ergebnis muss in Richtung von $\vec{e}_2$ zeigen, denn wir haben ja um $\tfrac{\pi}{2}$ gedreht. Da Drehungen die Länge von Vektoren nicht verändern, muss das Ergebnis sogar gleich $\vec{e}_2$ sein:

```{math}
:label: chap03sec03_i_mal_e1
\vec{e}_2=\mathrm{i}\cdot\vec{e}_1.
```

Gleichung {eq}`chap03sec03_i_mal_e1` hat eine überraschende Folge. Denn erinnern wir uns, dass jeder Vektor in der Ebene aus den beiden Einheitsvektoren zusammengesetzt werden kann ([Mathematik 1, Abschnitt 4.1](https://s-linden.github.io/mathematik-1-grundlagen/chapter04/chapter04_sec01.html)):

```{math}
:label: chap03sec03_zerlegung
\vec{v}=\begin{pmatrix} a \\ b \end{pmatrix}=a\cdot\vec{e}_1+b\cdot\vec{e}_2.
```

Setzen wir hierin {eq}`chap03sec03_i_mal_e1` ein, so können wir also jeden Vektor $\vec{v}$ der Ebene schreiben als:

```{math}
:label: chap03sec03_komplexe_zahl
\vec{v}=a\cdot\vec{e}_1+b\cdot\mathrm{i}\cdot\vec{e}_1=(a+b\,\mathrm{i})\cdot\vec{e}_1.
```

Jeder Vektor der Ebene ist also ein Vielfaches des einen Einheitsvektors $\vec{e}_1$, und der Faktor ist die Zahl $a+b\,\mathrm{i}$. Eine solche Zahl heißt **komplexe Zahl**. Die Zahl $a$ nennen wir ihren *Realteil*, die Zahl $b$ ihren *Imaginärteil*. Komplexe Zahlen werden oft mit einem kleinen $z$ bezeichnet:

```{math}
:label: chap03sec03_normaldarstellung
\require{mathtools}
\underset{\substack{\big\uparrow\\[2pt] \mathclap{\text{komplexe Zahl}}}}{z}
\qquad=\qquad
\underset{\substack{\color{#C62828}\big\uparrow\\[2pt] \mathclap{\color{#C62828}\text{Realteil}}}}{\color{#C62828}a}
\qquad+\qquad
\underset{\substack{\color{#1565C0}\big\uparrow\\[2pt] \mathclap{\color{#1565C0}\text{Imaginärteil}}}}{\color{#1565C0}b}\cdot\mathrm{i}.
```

Diese Darstellung einer komplexen Zahl heißt *Normaldarstellung*. Für den Realteil und den Imaginärteil einer solchen komplexen Zahl {eq}`chap03sec03_normaldarstellung` schreibt man auch:

```{math}
:label: chap03sec03_re_im
\mathrm{Re}(z)=a,\qquad \mathrm{Im}(z)=b.
```

Eine solche komplexe Zahl $z$ können wir dann als Punkt mit den Koordinaten $(a|b)$ in die Ebene eintragen ({numref}`Abb. %s <zahlenebene_einheitskreis>`), in der wir in $1$-Richtung den Realteil auftragen und in $2$-Richtung den Imaginärteil.

```{figure} pics/zahlenebene_einheitskreis.svg
---
width: 460px
name: zahlenebene_einheitskreis
---
Die komplexe Zahl $a+b\,\mathrm{i}$ als Punkt $(a|b)$ in der Gaußschen Zahlenebene
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Diese Ebene wird die *Gaußsche Zahlenebene* genannt.

Der Vektor $\vec{v}$, sein Endpunkt $(a|b)$ und die komplexe Zahl $z=a+b\,\mathrm{i}$ beschreiben also dasselbe. Ab jetzt sprechen wir deshalb nicht mehr von Vektoren, sondern von Punkten in der Gaußschen Zahlenebene. Das ist für den Moment praktischer für uns.
