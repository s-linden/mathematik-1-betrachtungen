# 3.3 Auf der Suche nach der Zahl

Die Verbindung zwischen der Skalarmultiplikation {eq}`chap03sec02_skalarmultiplikation` und der Multiplikation mit einer Matrix {eq}`chap03sec01_matrix_mal_vektor` sehen wir, wenn wir die Skalarmultiplikation als Matrixmultiplikation auffassen:

```{math}
:label: chap03sec03_skalar_als_matrix
s\cdot\vec{x}=s\cdot\mathbf{E}_{2}\,\vec{x}.
```

Für $s=-1$ ist die Skalarmultiplikation also die Multiplikation mit der Matrix

```{math}
:label: chap03sec03_minus_eins
(-1)\cdot\mathbf{E}_{2}=(-1)\cdot\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}=\begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}=\mathbf{R}(\pi).
```

## Zwei Vierteldrehungen

Die Drehung um $180^\circ$ können wir in zwei Drehungen um $90^\circ$ zerlegen. Für $\varphi=\tfrac{\pi}{2}$ erhalten wir aus der Drehmatrix {eq}`chap03sec02_drehmatrix` die Vierteldrehung

$$\mathbf{R}\!\left(\tfrac{\pi}{2}\right)=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}.$$

Wir wenden sie immer wieder auf den Punkt $(1|0)$ des Einheitskreises an:

$$\mathbf{R}\!\left(\tfrac{\pi}{2}\right)\begin{pmatrix} 1 \\ 0 \end{pmatrix}=\begin{pmatrix} 0 \\ 1 \end{pmatrix},\qquad\mathbf{R}\!\left(\tfrac{\pi}{2}\right)\begin{pmatrix} 0 \\ 1 \end{pmatrix}=\begin{pmatrix} -1 \\ 0 \end{pmatrix},$$

$$\mathbf{R}\!\left(\tfrac{\pi}{2}\right)\begin{pmatrix} -1 \\ 0 \end{pmatrix}=\begin{pmatrix} 0 \\ -1 \end{pmatrix},\qquad\mathbf{R}\!\left(\tfrac{\pi}{2}\right)\begin{pmatrix} 0 \\ -1 \end{pmatrix}=\begin{pmatrix} 1 \\ 0 \end{pmatrix}.$$

Mit jeder Vierteldrehung wandert der Punkt einen Viertelkreis weiter ({numref}`Abb. %s <vierteldrehung>`). Nach zwei Vierteldrehungen ist er bei $(-1|0)$, nach vier Vierteldrehungen wieder am Ausgangspunkt.

```{figure} pics/vierteldrehung.svg
---
width: 420px
name: vierteldrehung
---
Die Vierteldrehung $\mathbf{R}\!\left(\tfrac{\pi}{2}\right)$ am Einheitskreis: Zweimal angewendet, zeigt der Einheitsvektor $\vec{e}_1$ in die entgegengesetzte Richtung
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Das gilt für jeden Vektor, denn

```{math}
:label: chap03sec03_r_quadrat
\mathbf{R}\!\left(\tfrac{\pi}{2}\right)^2=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}=\begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}=\mathbf{R}(\pi)=(-1)\cdot\mathbf{E}_{2}.
```

## Eine Zahl für die Vierteldrehung

Nun suchen wir eine Zahl $q$, deren Skalarmultiplikation einen Vektor um $90^\circ$ dreht. Es müsste also $q\cdot\mathbf{E}_{2}=\mathbf{R}\!\left(\tfrac{\pi}{2}\right)$ gelten. Zwei Hinweise zeigen uns, dass $q$ keine reelle Zahl sein kann.

Erstens: Die Matrix $q\cdot\mathbf{E}_{2}=\begin{pmatrix} q & 0 \\ 0 & q \end{pmatrix}$ bildet den Punkt $(1|0)$ auf den Punkt $(q|0)$ ab, und der liegt auf der $1$-Achse. Reelle Zahlen strecken, stauchen oder spiegeln einen Vektor, aber sie drehen ihn nicht aus seiner Geraden durch den Ursprung heraus.

Zweitens: Zwei Vierteldrehungen ergeben nach Gleichung {eq}`chap03sec03_r_quadrat` die Skalarmultiplikation mit $-1$. Wegen $(q\cdot\mathbf{E}_{2})\,(q\cdot\mathbf{E}_{2})=(q\cdot q)\cdot\mathbf{E}_{2}$ müsste für die gesuchte Zahl also

$$q\cdot q=-1$$

gelten. Das Quadrat einer reellen Zahl ist aber nie negativ.

## Die imaginäre Einheit

Wir brauchen also eine neue Zahl. Wir nennen sie $\mathrm{i}$, die **imaginäre Einheit**, und verlangen

```{math}
:label: chap03sec03_i_quadrat
\mathrm{i}^2=-1.
```

Wo liegt diese Zahl? Die reellen Zahlen liegen auf der $1$-Achse, die Zahl $1$ ist der Punkt $(1|0)$. Die Multiplikation mit $\mathrm{i}$ soll diesen Punkt um einen Viertelkreis drehen. Die Zahl $\mathrm{i}=\mathrm{i}\cdot 1$ ist also der Punkt $(0|1)$ des Einheitskreises. Multiplizieren wir weiter mit $\mathrm{i}$, dann erhalten wir der Reihe nach

$$\mathrm{i}\cdot\mathrm{i}=-1,\qquad\mathrm{i}\cdot(-1)=-\mathrm{i},\qquad\mathrm{i}\cdot(-\mathrm{i})=-\mathrm{i}^2=1.$$

Das sind genau die vier Punkte aus {numref}`Abb. %s <vierteldrehung>`. Die $1$-Achse heißt nun **reelle Achse**, die $2$-Achse **imaginäre Achse**, und die Ebene heißt **Gaußsche Zahlenebene**. Jeder Punkt $(a|b)$ ist darin die **komplexe Zahl** $a+b\,\mathrm{i}$.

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
