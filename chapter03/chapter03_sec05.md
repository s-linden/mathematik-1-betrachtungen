# 3.5 Drehungen um beliebige Winkel

Nun können wir auch für jeden anderen Drehwinkel $\varphi$ die passende Zahl angeben. Drehen wir $\vec{e}_1$ um $\varphi$, dann zeigt er auf den Punkt $(\cos\varphi\,|\,\sin\varphi)$ des Einheitskreises ({numref}`Abb. %s <drehzahl_einheitskreis>`). Denn im rechtwinkligen Dreieck mit der Hypotenuse $1$ ist die Ankathete des Winkels $\varphi$ gleich $\cos\varphi$ und die Gegenkathete gleich $\sin\varphi$. Mit {eq}`chap03sec04_komplexe_zahl` ist das

```{math}
:label: chap03sec05_drehzahl
\mathbf{R}(\varphi)\cdot\vec{e}_1=\cos\varphi\cdot\vec{e}_1+\sin\varphi\cdot\vec{e}_2=(\cos\varphi+\mathrm{i}\,\sin\varphi)\cdot\vec{e}_1.
```

```{figure} pics/drehzahl_einheitskreis.svg
---
width: 460px
name: drehzahl_einheitskreis
---
Der Einheitskreis in der Gaußschen Zahlenebene. Die Multiplikation mit der Zahl $\cos\varphi+\mathrm{i}\,\sin\varphi$ dreht um den Winkel $\varphi$
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Für den zweiten Einheitsvektor $\vec{e}_2=\mathrm{i}\cdot\vec{e}_1$ erhalten wir mit {eq}`chap03sec04_i_quadrat`

$$(\cos\varphi+\mathrm{i}\,\sin\varphi)\cdot\mathrm{i}\cdot\vec{e}_1=(-\sin\varphi+\mathrm{i}\,\cos\varphi)\cdot\vec{e}_1=-\sin\varphi\cdot\vec{e}_1+\cos\varphi\cdot\vec{e}_2.$$

Das ist der Vektor zum Punkt $(-\sin\varphi\,|\,\cos\varphi)$, also genau die zweite Spalte der Drehmatrix {eq}`chap03sec02_drehmatrix`. Die Skalarmultiplikation mit $\cos\varphi+\mathrm{i}\,\sin\varphi$ bildet also beide Einheitsvektoren genauso ab wie die Drehmatrix $\mathbf{R}(\varphi)$. Nach dem Merksatz aus Abschnitt 3.1 ist sie deshalb dieselbe Abbildung.

```{admonition} Merke: Drehen heißt Multiplizieren
Die Skalarmultiplikation mit der Zahl $\cos\varphi+\mathrm{i}\,\sin\varphi$ dreht jeden Vektor der Ebene um den Winkel $\varphi$.
```

Für $\varphi=\pi$ ist das die Zahl $\cos\pi+\mathrm{i}\,\sin\pi=-1$, und für $\varphi=\tfrac{\pi}{2}$ die Zahl $\cos\tfrac{\pi}{2}+\mathrm{i}\,\sin\tfrac{\pi}{2}=\mathrm{i}$. Damit haben wir für jeden Drehwinkel eine Zahl gefunden, deren Skalarmultiplikation die Drehung um diesen Winkel bedeutet.
