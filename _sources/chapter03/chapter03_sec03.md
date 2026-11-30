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

Wir brauchen also eine neue Zahl. Wir nennen sie $\mathrm{i}$, die **imaginäre Einheit**, und verlangen

```{math}
:label: chap03sec03_i_quadrat
\mathrm{i}^2=-1.
```

Wo liegt diese Zahl? Die reellen Zahlen liegen auf der $1$-Achse, die Zahl $1$ ist der Punkt $(1|0)$. Die Multiplikation mit $\mathrm{i}$ soll diesen Punkt um einen Viertelkreis drehen. Die Zahl $\mathrm{i}=\mathrm{i}\cdot 1$ ist also der Punkt $(0|1)$ des Einheitskreises. Multiplizieren wir weiter mit $\mathrm{i}$, dann erhalten wir der Reihe nach

$$\mathrm{i}\cdot\mathrm{i}=-1,\qquad\mathrm{i}\cdot(-1)=-\mathrm{i},\qquad\mathrm{i}\cdot(-\mathrm{i})=-\mathrm{i}^2=1.$$

Mit jeder Multiplikation mit $\mathrm{i}$ wandert der Punkt einen Viertelkreis weiter, über $\mathrm{i}$, $-1$ und $-\mathrm{i}$ zurück zu $1$ ({numref}`Abb. %s <zahlenebene_einheitskreis>`). Die $1$-Achse heißt nun **reelle Achse**, die $2$-Achse **imaginäre Achse**, und die Ebene heißt **Gaußsche Zahlenebene**. Jeder Punkt $(a|b)$ ist darin die **komplexe Zahl** $a+b\,\mathrm{i}$.

## Drehungen um beliebige Winkel

Welche Zahl dreht um einen beliebigen Winkel $\varphi$? Sie muss die Zahl $1$ auf den Punkt $(\cos\varphi\,|\,\sin\varphi)$ des Einheitskreises drehen. Die gesuchte Zahl ist also dieser Punkt selbst:

```{math}
:label: chap03sec03_drehzahl
\cos\varphi+\mathrm{i}\,\sin\varphi.
```

```{figure} pics/zahlenebene_einheitskreis.svg
---
width: 460px
name: zahlenebene_einheitskreis
---
Der Einheitskreis in der Gaußschen Zahlenebene. Die Multiplikation mit der Zahl $\cos\varphi+\mathrm{i}\,\sin\varphi$ dreht um den Winkel $\varphi$
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Wir prüfen das an der Zahl $\mathrm{i}$, also am Punkt $(0|1)$. Mit Gleichung {eq}`chap03sec03_i_quadrat` erhalten wir

$$(\cos\varphi+\mathrm{i}\,\sin\varphi)\cdot\mathrm{i}=\cos\varphi\cdot\mathrm{i}+\sin\varphi\cdot\mathrm{i}^2=-\sin\varphi+\mathrm{i}\,\cos\varphi.$$

Das ist der Punkt $(-\sin\varphi\,|\,\cos\varphi)$, also genau die zweite Spalte der Drehmatrix {eq}`chap03sec02_drehmatrix`. Die Zahl $1$ landet auf der ersten Spalte, die Zahl $\mathrm{i}$ auf der zweiten. Nach dem Merksatz aus Abschnitt 3.1 ist die Multiplikation mit $\cos\varphi+\mathrm{i}\,\sin\varphi$ deshalb dieselbe Abbildung wie die Drehmatrix $\mathbf{R}(\varphi)$.

```{admonition} Merke: Drehen heißt Multiplizieren
Die Multiplikation mit der Zahl $\cos\varphi+\mathrm{i}\,\sin\varphi$ auf dem Einheitskreis dreht die Gaußsche Zahlenebene um den Winkel $\varphi$.
```

Für $\varphi=\pi$ ist das die Zahl $\cos\pi+\mathrm{i}\,\sin\pi=-1$, und für $\varphi=\tfrac{\pi}{2}$ die Zahl $\cos\tfrac{\pi}{2}+\mathrm{i}\,\sin\tfrac{\pi}{2}=\mathrm{i}$. Damit haben wir für jeden Drehwinkel eine Zahl gefunden, deren Multiplikation die Drehung um diesen Winkel bedeutet.
