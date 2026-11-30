# 3.3 Auf der Suche nach der Zahl

Die Verbindung zwischen der Skalarmultiplikation {eq}`chap03sec02_skalarmultiplikation` und der Multiplikation mit einer Matrix {eq}`chap03sec01_matrix_mal_vektor` sehen wir, wenn wir die Skalarmultiplikation als Matrixmultiplikation auffassen:

```{math}
:label: chap03sec03_skalar_als_matrix
s\cdot\vec{x}=\left(s\cdot\mathbf{E}_{2}\right)\cdot\vec{x}.
```

Für $s=-1$ ist die Skalarmultiplikation also die Multiplikation mit der Matrix

```{math}
:label: chap03sec03_minus_eins
(-1)\cdot\mathbf{E}_{2}=(-1)\cdot\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}=\begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}=\mathbf{R}(\pi).
```

Wir wollen als Erstes den Fall anschauen, dass wir um $\tfrac{\pi}{2}$ drehen. Diese Drehung erhalten wir mit der Drehmatrix

```{math}
:label: chap03sec03_r_pi_halbe
\mathbf{R}\!\left(\tfrac{\pi}{2}\right)=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}.
```

Multiplizieren wir $\mathbf{R}\!\left(\tfrac{\pi}{2}\right)$ mit einem Vektor $\vec{v}$, so erhalten wir den um $90^\circ$ gedrehten Vektor $\vec{v}\,'$:

```{math}
:label: chap03sec03_v_strich
\vec{v}\,'=\mathbf{R}\!\left(\tfrac{\pi}{2}\right)\cdot\vec{v}.
```

Wir suchen jetzt eine Zahl, deren Skalarmultiplikation mit einem Vektor einer Drehung um $\tfrac{\pi}{2}$ entspricht. Wir suchen also eine Zahl $s$ mit

```{math}
:label: chap03sec03_s_gesucht
\mathbf{R}\!\left(\tfrac{\pi}{2}\right)\cdot\vec{v}=s\cdot\mathbf{E}_{2}\cdot\vec{v}.
```

Dazu führen wir die Drehung um $\tfrac{\pi}{2}$ auf etwas zurück, das wir schon kennen: Wenn wir den Vektor $\vec{v}\,'$ nochmal um $\tfrac{\pi}{2}$ drehen, erhalten wir insgesamt eine Drehung um $\pi$ und also $-\vec{v}$ ({numref}`Abb. %s <zweimal_viertel>`).

```{figure} pics/zweimal_viertel.svg
---
width: 420px
name: zweimal_viertel
---
Der Vektor $\vec{v}$ aus {numref}`Abb. %s <halbdrehung>` wird zweimal um $\tfrac{\pi}{2}$ gedreht und zeigt danach in die entgegengesetzte Richtung
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Die zweimalige Ausführung der Multiplikation mit $\mathbf{R}\!\left(\tfrac{\pi}{2}\right)$ schreiben wir so:

```{math}
:label: chap03sec03_zweimal
\mathbf{R}\!\left(\tfrac{\pi}{2}\right)\cdot\mathbf{R}\!\left(\tfrac{\pi}{2}\right)\cdot\vec{v}=\mathbf{R}^2\!\left(\tfrac{\pi}{2}\right)\cdot\vec{v}.
```

Die Drehung um $\pi$ können wir statt mit der Drehmatrix $\mathbf{R}(\pi)$ also auch darstellen mit dem Quadrat der Drehmatrix $\mathbf{R}\!\left(\tfrac{\pi}{2}\right)$:

```{math}
:label: chap03sec03_r_pi_quadrat
\mathbf{R}(\pi)\cdot\vec{v}=\mathbf{R}^2\!\left(\tfrac{\pi}{2}\right)\cdot\vec{v}.
```

Die linke Seite dieser Gleichung können wir aber mit {eq}`chap03sec03_minus_eins` ersetzen durch $(-1)\cdot\mathbf{E}_{2}\cdot\vec{v}$. Und die rechte Seite können wir nach {eq}`chap03sec03_s_gesucht` ersetzen durch $s^2\cdot\mathbf{E}_{2}^2\cdot\vec{v}$:

```{math}
:label: chap03sec03_vergleich
(-1)\cdot\mathbf{E}_{2}\cdot\vec{v}=s^2\cdot\mathbf{E}_{2}^2\cdot\vec{v}.
```

Die Zahl, deren Skalarmultiplikation einer Drehung um $\tfrac{\pi}{2}$ in der Ebene entspricht, hat also die Eigenschaft

```{math}
:label: chap03sec03_s_quadrat
s^2=-1.
```

Das Quadrat einer reellen Zahl ist aber nie negativ.

## Die imaginäre Einheit

Keine reelle Zahl hat die Eigenschaft {eq}`chap03sec03_s_quadrat`. Aber *stellen wir uns doch mal eine Zahl vor*, die diese Eigenschaft hat. Wir nennen sie eine **imaginäre Einheit**. Wir kürzen sie daher mit dem Buchstaben $\mathrm{i}$ ab und können also schreiben:

```{math}
:label: chap03sec03_i_quadrat
\mathrm{i}^2=-1.
```

Skalarmultiplikation mit $\mathrm{i}$ bedeutet also nach {eq}`chap03sec03_s_gesucht` eine Drehung um $\tfrac{\pi}{2}$. Drehen wir zum Beispiel den Einheitsvektor in $1$-Richtung, $\vec{e}_1=\begin{pmatrix} 1 \\ 0 \end{pmatrix}$, um $\tfrac{\pi}{2}$:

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

Jeder Vektor der Ebene ist also ein Vielfaches des einen Einheitsvektors $\vec{e}_1$, und der Faktor ist die Zahl $a+b\,\mathrm{i}$. Eine solche Zahl heißt **komplexe Zahl**. Zu jedem Vektor gehört genau eine komplexe Zahl und umgekehrt. Man zeichnet deshalb die komplexe Zahl $a+b\,\mathrm{i}$ einfach als den Punkt $(a|b)$ in die Ebene und nennt die Ebene dann **Gaußsche Zahlenebene** ({numref}`Abb. %s <zahlenebene_einheitskreis>`). Die reellen Zahlen ($b=0$) liegen darin auf der $1$-Achse, der **reellen Achse**. Die Vielfachen $b\,\mathrm{i}$ von $\mathrm{i}$ ($a=0$) liegen auf der $2$-Achse, der **imaginären Achse**.

```{figure} pics/zahlenebene_einheitskreis.svg
---
width: 460px
name: zahlenebene_einheitskreis
---
Der Einheitskreis in der Gaußschen Zahlenebene. Die Multiplikation mit der Zahl $\cos\varphi+\mathrm{i}\,\sin\varphi$ dreht um den Winkel $\varphi$
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

## Drehungen um beliebige Winkel

Nun können wir auch für jeden anderen Drehwinkel $\varphi$ die passende Zahl angeben. Drehen wir $\vec{e}_1$ um $\varphi$, dann zeigt er auf den Punkt $(\cos\varphi\,|\,\sin\varphi)$ des Einheitskreises. Mit {eq}`chap03sec03_komplexe_zahl` ist das

```{math}
:label: chap03sec03_drehzahl
\mathbf{R}(\varphi)\cdot\vec{e}_1=\cos\varphi\cdot\vec{e}_1+\sin\varphi\cdot\vec{e}_2=(\cos\varphi+\mathrm{i}\,\sin\varphi)\cdot\vec{e}_1.
```

Für den zweiten Einheitsvektor $\vec{e}_2=\mathrm{i}\cdot\vec{e}_1$ erhalten wir mit {eq}`chap03sec03_i_quadrat`

$$(\cos\varphi+\mathrm{i}\,\sin\varphi)\cdot\mathrm{i}\cdot\vec{e}_1=(-\sin\varphi+\mathrm{i}\,\cos\varphi)\cdot\vec{e}_1=-\sin\varphi\cdot\vec{e}_1+\cos\varphi\cdot\vec{e}_2.$$

Das ist der Vektor zum Punkt $(-\sin\varphi\,|\,\cos\varphi)$, also genau die zweite Spalte der Drehmatrix {eq}`chap03sec02_drehmatrix`. Die Skalarmultiplikation mit $\cos\varphi+\mathrm{i}\,\sin\varphi$ bildet also beide Einheitsvektoren genauso ab wie die Drehmatrix $\mathbf{R}(\varphi)$. Nach dem Merksatz aus Abschnitt 3.1 ist sie deshalb dieselbe Abbildung.

```{admonition} Merke: Drehen heißt Multiplizieren
Die Skalarmultiplikation mit der Zahl $\cos\varphi+\mathrm{i}\,\sin\varphi$ dreht jeden Vektor der Ebene um den Winkel $\varphi$.
```

Für $\varphi=\pi$ ist das die Zahl $\cos\pi+\mathrm{i}\,\sin\pi=-1$, und für $\varphi=\tfrac{\pi}{2}$ die Zahl $\cos\tfrac{\pi}{2}+\mathrm{i}\,\sin\tfrac{\pi}{2}=\mathrm{i}$. Damit haben wir für jeden Drehwinkel eine Zahl gefunden, deren Skalarmultiplikation die Drehung um diesen Winkel bedeutet.
