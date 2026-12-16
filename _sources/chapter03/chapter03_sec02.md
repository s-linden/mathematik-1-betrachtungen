# 3.2 Drehung um $\pi/2$ als Skalarmultiplikation

Die Verbindung zwischen der Skalarmultiplikation {eq}`chap03sec01_skalarmultiplikation` und der Multiplikation mit einer Matrix sehen wir, wenn wir die Skalarmultiplikation als Matrixmultiplikation auffassen:

```{math}
:label: chap03sec02_skalar_als_matrix
s\cdot\vec{x}=\left(s\cdot\mathbf{E}_{2}\right)\cdot\vec{x}.
```

Für $s=-1$ ist die Skalarmultiplikation also die Multiplikation mit der Matrix

```{math}
:label: chap03sec02_minus_eins
(-1)\cdot\mathbf{E}_{2}=(-1)\cdot\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}=\begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}=\mathbf{R}_{\pi}.
```

Wir wollen als Erstes den Fall anschauen, dass wir um $\tfrac{\pi}{2}$ drehen. Diese Drehung erhalten wir mit der Drehmatrix

```{math}
:label: chap03sec02_r_pi_halbe
\mathbf{R}_{\pi/2}=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}.
```

Multiplizieren wir $\mathbf{R}_{\pi/2}$ mit einem Vektor $\vec{v}$, so erhalten wir den um $90^\circ$ gedrehten Vektor $\vec{v}\,'$:

```{math}
:label: chap03sec02_v_strich
\vec{v}\,'=\mathbf{R}_{\pi/2}\cdot\vec{v}.
```

Wir suchen jetzt eine Zahl, deren Skalarmultiplikation mit einem Vektor einer Drehung um $\tfrac{\pi}{2}$ entspricht. Wir suchen also eine Zahl $s$ mit

```{math}
:label: chap03sec02_s_gesucht
\mathbf{R}_{\pi/2}\cdot\vec{v}=s\cdot\mathbf{E}_{2}\cdot\vec{v}.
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

Die zweimalige Ausführung der Multiplikation mit $\mathbf{R}_{\pi/2}$ schreiben wir so:

```{math}
:label: chap03sec02_zweimal
\mathbf{R}_{\pi/2}\cdot\mathbf{R}_{\pi/2}\cdot\vec{v}=\mathbf{R}_{\pi/2}^2\cdot\vec{v}.
```

Die Drehung um $\pi$ können wir statt mit der Drehmatrix $\mathbf{R}_{\pi}$ also auch darstellen mit dem Quadrat der Drehmatrix $\mathbf{R}_{\pi/2}$:

```{math}
:label: chap03sec02_r_pi_quadrat
\mathbf{R}_{\pi}\cdot\vec{v}=\mathbf{R}_{\pi/2}^2\cdot\vec{v}.
```

Die linke Seite dieser Gleichung können wir aber mit {eq}`chap03sec02_minus_eins` ersetzen durch $(-1)\cdot\mathbf{E}_{2}\cdot\vec{v}$. Und die rechte Seite können wir nach {eq}`chap03sec02_s_gesucht` ersetzen durch $s^2\cdot\mathbf{E}_{2}^2\cdot\vec{v}$:

```{math}
:label: chap03sec02_vergleich
(-1)\cdot\mathbf{E}_{2}\cdot\vec{v}=s^2\cdot\mathbf{E}_{2}^2\cdot\vec{v}.
```

Die Zahl, deren Skalarmultiplikation einer Drehung um $\tfrac{\pi}{2}$ in der Ebene entspricht, hat also die Eigenschaft

```{math}
:label: chap03sec02_s_quadrat
s^2=-1.
```

Das Quadrat einer reellen Zahl ist aber nie negativ.

Keine reelle Zahl $s$ hat also die Eigenschaft $s^2=-1$. Aber *stellen wir uns doch mal eine Zahl vor*, die diese Eigenschaft hat. Wir nennen sie eine **imaginäre Einheit**. Wir kürzen sie daher mit dem Buchstaben $\mathrm{i}$ ab und können also schreiben:

```{math}
:label: chap03sec02_i_quadrat
\mathrm{i}^2=-1.
```

```{admonition} Merke: Drehen um $\tfrac{\pi}{2}$ heißt Multiplizieren mit $\mathrm{i}$
Die Skalarmultiplikation mit der imaginären Einheit $\mathrm{i}$ dreht jeden Vektor der Ebene um den Winkel $\tfrac{\pi}{2}$.
```
