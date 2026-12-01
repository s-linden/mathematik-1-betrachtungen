# 3.5 Die Eulersche Darstellung

Drehen wir einen Vektor erst um den Winkel $\varphi$ und dann um den Winkel $\psi$, so haben wir ihn insgesamt um $\varphi+\psi$ gedreht. Für die Zahlen, deren Skalarmultiplikation diese Drehungen bedeutet, heißt das:

```{math}
:label: chap03sec05_winkel_addieren
(\cos\varphi+\mathrm{i}\,\sin\varphi)\cdot(\cos\psi+\mathrm{i}\,\sin\psi)=\cos(\varphi+\psi)+\mathrm{i}\,\sin(\varphi+\psi).
```

Wenn wir die Zahlen multiplizieren, addieren sich also die Winkel. Diese Eigenschaft kennen wir von den Potenzen:

```{math}
:label: chap03sec05_potenzgesetz
x^{\varphi}\cdot x^{\psi}=x^{\varphi+\psi}.
```

Es liegt also nahe, $\cos\varphi+\mathrm{i}\,\sin\varphi$ als eine Potenz mit dem Exponenten $\varphi$ zu schreiben. Aber mit welcher Basis?

## Drehen in vielen kleinen Schritten

Um das herauszufinden, drehen wir nicht auf einmal um $\varphi$, sondern in $n$ kleinen Schritten um je $\tfrac{\varphi}{n}$. Für einen kleinen Winkel ist der Bogen am Einheitskreis fast eine gerade Strecke, die senkrecht auf dem Pfeil steht. Im Bogenmaß hat sie die Länge $\tfrac{\varphi}{n}$. Ein kleiner Drehschritt bedeutet also ungefähr: Wir gehen von der Spitze des Pfeils ein Stück der Länge $\tfrac{\varphi}{n}$ senkrecht zum Pfeil weiter. Senkrecht zum Pfeil heißt um $\tfrac{\pi}{2}$ gedreht, also mit $\mathrm{i}$ multipliziert. Ein kleiner Drehschritt ist damit ungefähr die Multiplikation mit

```{math}
:label: chap03sec05_kleiner_schritt
1+\mathrm{i}\,\frac{\varphi}{n}.
```

Nach $n$ solchen Schritten erhalten wir $\left(1+\mathrm{i}\,\tfrac{\varphi}{n}\right)^n$ ({numref}`Abb. %s <euler_schritte>`). Je mehr und je kleinere Schritte wir machen, desto genauer treffen wir den Punkt $\cos\varphi+\mathrm{i}\,\sin\varphi$:

```{math}
:label: chap03sec05_grenzwert_drehung
\cos\varphi+\mathrm{i}\,\sin\varphi=\lim_{n\to\infty}\left(1+\mathrm{i}\,\frac{\varphi}{n}\right)^n.
```

```{figure} pics/euler_schritte.svg
---
width: 460px
name: euler_schritte
---
Drehung um $\varphi$ in $3$ Schritten (rot) und in $8$ Schritten (blau). Je mehr Schritte, desto näher kommen wir an den Punkt $\cos\varphi+\mathrm{i}\,\sin\varphi$
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Einen solchen Grenzwert kennen wir aber für reelle Zahlen $x$:

```{admonition} Der Grenzwert $\left(1+\frac{x}{n}\right)^n$
:class: ohne-formelnummern
Für jede reelle Zahl $x$ gilt

$$\lim_{n\to\infty}\left(1+\frac{x}{n}\right)^n=e^x.$$

**Begründung:** Für $x=0$ stehen auf beiden Seiten Einsen. Für $x\neq 0$ logarithmieren wir und setzen $h=\tfrac{x}{n}$:

$$\ln\left(1+\frac{x}{n}\right)^n=n\cdot\ln\left(1+\frac{x}{n}\right)=x\cdot\frac{\ln(1+h)-\ln 1}{h}.$$

Für $n\to\infty$ geht $h\to 0$. Der Bruch ist dann der Differenzenquotient des natürlichen Logarithmus an der Stelle $1$ und geht gegen die Ableitung $\ln'(1)=\tfrac{1}{1}=1$. Der Logarithmus von $\left(1+\tfrac{x}{n}\right)^n$ geht also gegen $x$, und damit geht $\left(1+\tfrac{x}{n}\right)^n$ selbst gegen $e^x$.
```

Setzen wir hier für $x$ die Zahl $\mathrm{i}\,\varphi$ ein, so erhalten wir aus {eq}`chap03sec05_grenzwert_drehung` die **Eulersche Formel**

```{math}
:label: chap03sec05_euler
e^{\mathrm{i}\varphi}=\cos\varphi+\mathrm{i}\,\sin\varphi.
```

Die gesuchte Basis ist also die Eulersche Zahl $e$, und {eq}`chap03sec05_winkel_addieren` ist nichts anderes als das Potenzgesetz $e^{\mathrm{i}\varphi}\cdot e^{\mathrm{i}\psi}=e^{\mathrm{i}(\varphi+\psi)}$. Mit der Polardarstellung {eq}`chap03sec04_polardarstellung` können wir jede komplexe Zahl schreiben als

```{math}
:label: chap03sec05_euler_darstellung
z=r\cdot e^{\mathrm{i}\varphi}.
```

Diese Darstellung heißt *Eulersche Darstellung* der komplexen Zahl $z$.

```{admonition} Merke: Drehen heißt Multiplizieren mit $e^{\mathrm{i}\varphi}$
Die Skalarmultiplikation mit der Zahl $e^{\mathrm{i}\varphi}$ dreht jeden Vektor der Ebene um den Winkel $\varphi$.
```
