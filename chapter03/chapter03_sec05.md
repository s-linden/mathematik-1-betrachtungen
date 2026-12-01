# 3.5 Die Darstellung komplexer Zahlen in Exponentialform

Sei $z_1$ eine komplexe Zahl mit Betrag $1$ und Argument $\varphi$:

```{math}
:label: chap03sec05_z1
z_1=\cos\varphi+\mathrm{i}\cdot\sin\varphi.
```

Wenn wir sie um $\psi$ drehen wollen, müssen wir sie nach {eq}`chap03sec04_drehung_v` mit $\cos\psi+\mathrm{i}\cdot\sin\psi$ multiplizieren:

```{math}
:label: chap03sec05_z1_gedreht_produkt
\begin{aligned}
z_{1,\mathrm{gedreht}}&=(\cos\psi+\mathrm{i}\cdot\sin\psi)\cdot z_1\\
&=(\cos\psi+\mathrm{i}\cdot\sin\psi)\cdot(\cos\varphi+\mathrm{i}\cdot\sin\varphi).
\end{aligned}
```

```{figure} pics/z1_gedreht.svg
---
width: 460px
name: z1_gedreht
---
Die Zahl $z_1$ auf dem Einheitskreis mit dem Argument $\varphi$ und die um den Winkel $\psi$ weitergedrehte Zahl $z_{1,\mathrm{gedreht}}$
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Aus {numref}`Abb. %s <z1_gedreht>` ist klar, dass $z_{1,\mathrm{gedreht}}$ das Argument $\varphi+\psi$ hat:

```{math}
:label: chap03sec05_z1_gedreht_winkel
z_{1,\mathrm{gedreht}}=\cos(\varphi+\psi)+\mathrm{i}\cdot\sin(\varphi+\psi).
```

Gleichsetzen von {eq}`chap03sec05_z1_gedreht_produkt` und {eq}`chap03sec05_z1_gedreht_winkel` ergibt:

```{math}
:label: chap03sec05_winkel_addieren
(\cos\psi+\mathrm{i}\cdot\sin\psi)\cdot(\cos\varphi+\mathrm{i}\cdot\sin\varphi)=\cos(\varphi+\psi)+\mathrm{i}\cdot\sin(\varphi+\psi).
```

Diese Formel zeigt eine interessante Eigenschaft. Wir sehen sie klarer, wenn wir eine Funktion

$$d(x):=\cos(x)+\mathrm{i}\cdot\sin(x)$$

einführen. Gleichung {eq}`chap03sec05_winkel_addieren` lautet dann:

```{math}
:label: chap03sec05_d_eigenschaft
d(\varphi)\cdot d(\psi)=d(\varphi+\psi).
```

Wir kennen aber bereits Funktionen mit dieser Eigenschaft {eq}`chap03sec05_d_eigenschaft`, nämlich Exponentialfunktionen:

```{math}
:label: chap03sec05_potenzgesetz
b^{\varphi}\cdot b^{\psi}=b^{\varphi+\psi}.
```

Es liegt also nahe, $d(\varphi)=\cos\varphi+\mathrm{i}\cdot\sin\varphi$ als eine Potenz mit dem Exponenten $\varphi$ zu schreiben:

```{math}
:label: chap03sec05_ansatz
\cos\varphi+\mathrm{i}\cdot\sin\varphi=b^{k\cdot\varphi},
```

wo wir im Exponenten noch einen Faktor $k$ erlauben müssen, denn {eq}`chap03sec05_potenzgesetz` gilt noch allgemeiner:

```{math}
:label: chap03sec05_potenzgesetz_k
b^{k\varphi}\cdot b^{k\psi}=b^{k(\varphi+\psi)}.
```

Aber was müssen wir als Basis $b$ wählen?

## Die Basis finden

Dazu leiten wir beide Seiten von {eq}`chap03sec05_ansatz` nach $\varphi$ ab. Für die linke Seite erhalten wir mit {eq}`chap03sec03_i_quadrat`

```{math}
:label: chap03sec05_ableitung_d
d'(\varphi)=-\sin\varphi+\mathrm{i}\cdot\cos\varphi=\mathrm{i}\cdot(\cos\varphi+\mathrm{i}\cdot\sin\varphi)=\mathrm{i}\cdot d(\varphi),
```

und für die rechte Seite mit der Kettenregel

```{math}
:label: chap03sec05_ableitung_potenz
\left(b^{k\varphi}\right)'=k\cdot\ln b\cdot b^{k\varphi}.
```

Beide Funktionen haben an der Stelle $\varphi=0$ den Wert $1$, denn $d(0)=\cos 0+\mathrm{i}\cdot\sin 0=1$ und $b^{0}=1$. Wenn sie sich außerdem nach derselben Regel ändern, sind sie gleich. Das ist nach {eq}`chap03sec05_ableitung_d` und {eq}`chap03sec05_ableitung_potenz` der Fall, wenn

$$k\cdot\ln b=\mathrm{i}.$$

Am einfachsten erreichen wir das mit der Eulerschen Zahl $b=e$, denn $\ln e=1$, und mit $k=\mathrm{i}$. Damit erhalten wir die **Eulersche Formel**

```{math}
:label: chap03sec05_euler
e^{\mathrm{i}\varphi}=\cos\varphi+\mathrm{i}\cdot\sin\varphi.
```

Gleichung {eq}`chap03sec05_winkel_addieren` ist nichts anderes als das Potenzgesetz $e^{\mathrm{i}\varphi}\cdot e^{\mathrm{i}\psi}=e^{\mathrm{i}(\varphi+\psi)}$. Mit der Polardarstellung {eq}`chap03sec04_polardarstellung` können wir jede komplexe Zahl schreiben als

```{math}
:label: chap03sec05_euler_darstellung
z=r\cdot e^{\mathrm{i}\varphi}.
```

Diese Darstellung heißt *Exponentialform* (oder *Eulersche Darstellung*) der komplexen Zahl $z$.

```{admonition} Merke: Drehen heißt Multiplizieren mit $e^{\mathrm{i}\varphi}$
Die Skalarmultiplikation mit der Zahl $e^{\mathrm{i}\varphi}$ dreht jeden Vektor der Ebene um den Winkel $\varphi$.
```

`````{admonition} Für Neugierige: Drehen in vielen kleinen Schritten
:class: dropdown, ohne-formelnummern
Wir drehen nicht auf einmal um $\varphi$, sondern in $n$ kleinen Schritten um je $\tfrac{\varphi}{n}$. Für einen kleinen Winkel ist der Bogen am Einheitskreis fast eine gerade Strecke, die senkrecht auf dem Pfeil steht. Im Bogenmaß hat sie die Länge $\tfrac{\varphi}{n}$. Ein kleiner Drehschritt bedeutet also ungefähr: Wir gehen von der Spitze des Pfeils ein Stück der Länge $\tfrac{\varphi}{n}$ senkrecht zum Pfeil weiter. Senkrecht zum Pfeil heißt um $\tfrac{\pi}{2}$ gedreht, also mit $\mathrm{i}$ multipliziert. Ein kleiner Drehschritt ist damit ungefähr die Multiplikation mit

$$1+\mathrm{i}\,\frac{\varphi}{n}.$$

Nach $n$ solchen Schritten erhalten wir $\left(1+\mathrm{i}\,\tfrac{\varphi}{n}\right)^n$ ({numref}`Abb. %s <euler_schritte>`). Je mehr und je kleinere Schritte wir machen, desto genauer treffen wir den Punkt $\cos\varphi+\mathrm{i}\,\sin\varphi$:

$$\cos\varphi+\mathrm{i}\,\sin\varphi=\lim_{n\to\infty}\left(1+\mathrm{i}\,\frac{\varphi}{n}\right)^n.$$

```{figure} pics/euler_schritte.svg
---
width: 460px
name: euler_schritte
---
Drehung um $\varphi$ in $3$ Schritten (rot) und in $8$ Schritten (blau). Je mehr Schritte, desto näher kommen wir an den Punkt $\cos\varphi+\mathrm{i}\,\sin\varphi$
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Einen solchen Grenzwert kennen wir aber für reelle Zahlen $x$:

````{admonition} Der Grenzwert $\left(1+\frac{x}{n}\right)^n$
Für jede reelle Zahl $x$ gilt

$$\lim_{n\to\infty}\left(1+\frac{x}{n}\right)^n=e^x.$$

**Begründung:** Für $x=0$ stehen auf beiden Seiten Einsen. Für $x\neq 0$ logarithmieren wir und setzen $h=\tfrac{x}{n}$:

$$\ln\left(1+\frac{x}{n}\right)^n=n\cdot\ln\left(1+\frac{x}{n}\right)=x\cdot\frac{\ln(1+h)-\ln 1}{h}.$$

Für $n\to\infty$ geht $h\to 0$. Der Bruch ist dann der Differenzenquotient des natürlichen Logarithmus an der Stelle $1$ und geht gegen die Ableitung $\ln'(1)=\tfrac{1}{1}=1$. Der Logarithmus von $\left(1+\tfrac{x}{n}\right)^n$ geht also gegen $x$, und damit geht $\left(1+\tfrac{x}{n}\right)^n$ selbst gegen $e^x$.
````

Setzen wir hier für $x$ die Zahl $\mathrm{i}\,\varphi$ ein, so erhalten wir wieder die Eulersche Formel.
`````
