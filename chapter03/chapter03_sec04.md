# 3.4 Drehungen um beliebige Winkel

Eine komplexe Zahl $z$ können wir statt mit $a$ und $b$ auch anders beschreiben, nämlich durch den Abstand $r$ des Punktes $(a|b)$ vom Ursprung und durch den Winkel $\varphi$ zwischen der $1$-Achse und dem Pfeil vom Ursprung zum Punkt ({numref}`Abb. %s <zahlenebene_polar>`). Nach dem Satz des Pythagoras ist

```{math}
:label: chap03sec04_betrag
r=\sqrt{a^2+b^2}.
```

Im rechtwinkligen Dreieck mit der Hypotenuse $r$ ist die Ankathete des Winkels $\varphi$ gleich $a=r\cdot\cos\varphi$ und die Gegenkathete gleich $b=r\cdot\sin\varphi$. Setzen wir das in {eq}`chap03sec03_normaldarstellung` ein, erhalten wir

```{math}
:label: chap03sec04_polardarstellung
z=r\cdot\cos\varphi+r\cdot\sin\varphi\cdot\mathrm{i}=r\cdot(\cos\varphi+\mathrm{i}\,\sin\varphi).
```

Diese Darstellung heißt *Polardarstellung*. Statt mit $a$ und $b$ können wir eine komplexe Zahl also auch mit $r$ und $\varphi$ charakterisieren. Man nennt $r$ den *Betrag* und $\varphi$ das *Argument* von $z$.

```{figure} pics/zahlenebene_polar.svg
---
width: 460px
name: zahlenebene_polar
---
Die komplexe Zahl $z$ mit dem Abstand $r$ vom Ursprung und dem Winkel $\varphi$
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Nun können wir auch für jeden anderen Drehwinkel $\varphi$ die passende Zahl angeben. Drehen wir $\vec{e}_1$ um $\varphi$, dann zeigt er auf den Punkt $(\cos\varphi\,|\,\sin\varphi)$ des Einheitskreises ({numref}`Abb. %s <drehzahl_einheitskreis>`). Denn im rechtwinkligen Dreieck mit der Hypotenuse $1$ ist die Ankathete des Winkels $\varphi$ gleich $\cos\varphi$ und die Gegenkathete gleich $\sin\varphi$. Mit {eq}`chap03sec03_komplexe_zahl` ist das

```{math}
:label: chap03sec04_drehzahl
\mathbf{R}_{\varphi}\cdot\vec{e}_1=\cos\varphi\cdot\vec{e}_1+\sin\varphi\cdot\vec{e}_2=(\cos\varphi+\mathrm{i}\,\sin\varphi)\cdot\vec{e}_1.
```

```{figure} pics/drehzahl_einheitskreis.svg
---
width: 460px
name: drehzahl_einheitskreis
---
Der Einheitskreis in der Gaußschen Zahlenebene. Die Multiplikation mit der Zahl $\cos\varphi+\mathrm{i}\,\sin\varphi$ dreht um den Winkel $\varphi$
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Gilt das für jeden Vektor? Ein beliebiger Vektor ist nach {eq}`chap03sec03_komplexe_zahl` $\vec{v}=(a+b\,\mathrm{i})\cdot\vec{e}_1$. Multiplizieren wir ihn mit $\cos\varphi+\mathrm{i}\,\sin\varphi$, erhalten wir mit {eq}`chap03sec03_i_quadrat`:

$$(\cos\varphi+\mathrm{i}\,\sin\varphi)\cdot(a+b\,\mathrm{i})\cdot\vec{e}_1=\big((a\cos\varphi-b\sin\varphi)+\mathrm{i}\,(a\sin\varphi+b\cos\varphi)\big)\cdot\vec{e}_1.$$

Die Drehmatrix {eq}`chap03sec01_drehmatrix` liefert denselben Vektor:

$$\mathbf{R}_{\varphi}\cdot\begin{pmatrix} a \\ b \end{pmatrix}=\begin{pmatrix} a\cos\varphi-b\sin\varphi \\ a\sin\varphi+b\cos\varphi \end{pmatrix}.$$

```{admonition} Merke: Drehen heißt Multiplizieren
Die Skalarmultiplikation mit der Zahl $\cos\varphi+\mathrm{i}\,\sin\varphi$ dreht jeden Vektor der Ebene um den Winkel $\varphi$.
```

Für $\varphi=\pi$ ist das die Zahl $\cos\pi+\mathrm{i}\,\sin\pi=-1$, und für $\varphi=\tfrac{\pi}{2}$ die Zahl $\cos\tfrac{\pi}{2}+\mathrm{i}\,\sin\tfrac{\pi}{2}=\mathrm{i}$. Damit haben wir für jeden Drehwinkel eine Zahl gefunden, deren Skalarmultiplikation die Drehung um diesen Winkel bedeutet.
