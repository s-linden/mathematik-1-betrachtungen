# 3.4 Die Polardarstellung komplexer Zahlen und Drehungen um beliebige Winkel

Eine komplexe Zahl $z$ können wir statt mit $a$ und $b$ auch anders beschreiben, nämlich durch den Abstand $r$ des Punktes $(a|b)$ vom Ursprung und durch den Winkel $\varphi$ zwischen der $1$-Achse und der Verbindungsstrecke vom Ursprung zum Punkt ({numref}`Abb. %s <zahlenebene_polar>`). Nach dem Satz des Pythagoras ist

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
Die komplexe Zahl $z$ mit dem Betrag $r$ und dem Argument $\varphi$ und ihre Drehung um den Winkel $\psi$ (grün)
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Nun drehen wir den Punkt $z=a+b\,\mathrm{i}$ um einen beliebigen Winkel $\psi$ um den Ursprung ({numref}`Abb. %s <zahlenebene_polar>`). Für $\psi=\pi$ haben wir in Abschnitt 3.1 die Zahl $-1=\cos\pi+\mathrm{i}\,\sin\pi$ gefunden, für $\psi=\tfrac{\pi}{2}$ in Abschnitt 3.3 die Zahl $\mathrm{i}=\cos\tfrac{\pi}{2}+\mathrm{i}\,\sin\tfrac{\pi}{2}$. Wir vermuten deshalb, dass die Drehung um $\psi$ die Multiplikation mit $\cos\psi+\mathrm{i}\,\sin\psi$ ist. Multiplizieren wir $z$ damit, erhalten wir mit {eq}`chap03sec03_i_quadrat`:

```{math}
:label: chap03sec04_drehung_v
(\cos\psi+\mathrm{i}\,\sin\psi)\cdot(a+b\,\mathrm{i})=(a\cos\psi-b\sin\psi)+\mathrm{i}\,(a\sin\psi+b\cos\psi).
```

Das ist der Punkt $(a\cos\psi-b\sin\psi\,|\,a\sin\psi+b\cos\psi)$. Genau diese Koordinaten liefert auch die Drehmatrix {eq}`chap03sec01_drehmatrix`, angewendet auf den Ortsvektor des Punktes $(a|b)$:

$$\mathbf{R}_{\psi}\cdot\begin{pmatrix} a \\ b \end{pmatrix}=\begin{pmatrix} a\cos\psi-b\sin\psi \\ a\sin\psi+b\cos\psi \end{pmatrix}.$$

Die Vermutung stimmt also.

```{admonition} Merke: Drehen heißt Multiplizieren
Die Multiplikation mit der Zahl $\cos\psi+\mathrm{i}\,\sin\psi$ dreht jeden Punkt der Gaußschen Zahlenebene um den Winkel $\psi$ um den Ursprung.
```

Damit haben wir für jeden Drehwinkel eine Zahl gefunden, mit der die Drehung um diesen Winkel eine einfache Multiplikation ist.
