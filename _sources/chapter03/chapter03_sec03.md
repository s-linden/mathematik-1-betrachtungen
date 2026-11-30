# 3.3 Drehung um $\pi/2$ als Skalarmultiplikation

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
