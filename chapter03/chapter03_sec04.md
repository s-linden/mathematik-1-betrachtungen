# 3.4 Die Vierteldrehung

Wir schauen uns nun eine besondere Drehung genauer an, nämlich die Drehung um einen Viertelkreis, also um den Winkel $\varphi=\tfrac{\pi}{2}$. Wegen $\cos\tfrac{\pi}{2}=0$ und $\sin\tfrac{\pi}{2}=1$ lautet ihre Drehmatrix

```{math}
:label: chap03sec04_vierteldrehung
\mathbf{R}=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}.
```

Wir können sie auch direkt mit dem Merksatz aus Abschnitt 3.1 ablesen. Der Einheitsvektor $\vec{e}_1$ zeigt nach rechts. Nach einer Vierteldrehung zeigt er nach oben, also auf $(0|1)$. Das ist die erste Spalte. Der Einheitsvektor $\vec{e}_2$ zeigt nach oben. Nach einer Vierteldrehung zeigt er nach links, also auf $(-1|0)$. Das ist die zweite Spalte.

## Keine Richtung bleibt erhalten

Die Vierteldrehung dreht jeden Vektor um einen rechten Winkel. Kein Vektor behält seine Richtung, und kein Vektor zeigt danach in die entgegengesetzte Richtung. Die Matrix $\mathbf{R}$ hat also keinen Eigenvektor. Das zeigt auch die Rechnung. Gleichung {eq}`chap03sec03_charakteristische_gleichung` lautet für $\mathbf{R}$

```{math}
:label: chap03sec04_charakteristische_gleichung
\det\begin{pmatrix} -\lambda & -1 \\ 1 & -\lambda \end{pmatrix}=\lambda^2+1=0.
```

Diese Gleichung hat keine reelle Lösung, denn $\lambda^2$ ist für jede reelle Zahl $\lambda$ größer oder gleich null, und $\lambda^2+1$ ist deshalb mindestens $1$. Rechnung und Anschauung passen zusammen.

Die Vierteldrehung ist dabei kein Sonderfall. *Keine* Drehung der Ebene hat einen Eigenvektor, außer den beiden Drehungen, die eigentlich gar nicht drehen: Die Drehung um $\varphi=0$ lässt alles, wie es ist, und die Drehung um $\varphi=\pi$ dreht jeden Vektor in die entgegengesetzte Richtung. Für jeden anderen Winkel $\varphi$ wird jeder Vektor aus seiner Geraden durch den Ursprung herausgedreht. Auch das zeigt die Rechnung. Für die Drehmatrix um den Winkel $\varphi$ lautet die charakteristische Gleichung

```{math}
:label: chap03sec04_drehung_allgemein
\det\begin{pmatrix} \cos\varphi-\lambda & -\sin\varphi \\ \sin\varphi & \cos\varphi-\lambda \end{pmatrix}=\lambda^2-2\cos\varphi\cdot\lambda+1=0.
```

Mit der $p$-$q$-Formel erhalten wir $\lambda_{1,2}=\cos\varphi\pm\sqrt{\cos^2\varphi-1}=\cos\varphi\pm\sqrt{-\sin^2\varphi}$. Unter der Wurzel steht eine negative Zahl, sobald $\sin\varphi\neq 0$ ist, also für jeden Winkel außer $0$ und $\pi$ (bis auf Vielfache von $2\pi$). Dann gibt es keine reellen Eigenwerte und damit auch keine Eigenvektoren.

````{admonition} Zusatz: Und die Drehachse?
:class: dropdown, ohne-formelnummern
Aus der Mechanik kennen wir Drehungen als Drehungen um eine *Achse*. Die Drehachse ändert sich bei der Drehung nicht, sie müsste also eine Eigenrichtung sein. Das stimmt auch, aber nur im Raum. Eine Drehung der Ebene hat keine Drehachse in der Ebene, sondern nur einen Drehpunkt, den Ursprung $\mathcal{O}$. Die Drehachse steht senkrecht auf der Ebene und liegt deshalb nicht in ihr. Kein Vektor der Ebene liegt auf der Drehachse, und deshalb hat die Drehung in der Ebene keinen Eigenvektor.

Nehmen wir den Raum mit der $3$-Achse dazu, dann wird die Vierteldrehung um die $3$-Achse durch die $(3\times 3)$-Matrix

$$\begin{pmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}$$

beschrieben. Sie lässt den Einheitsvektor $\vec{e}_3$ in Richtung der Drehachse unverändert. Er ist also ein Eigenvektor zum Eigenwert $1$. Die charakteristische Gleichung lautet jetzt $(\lambda^2+1)(1-\lambda)=0$. Der Faktor $\lambda^2+1$ der ebenen Vierteldrehung ist geblieben, und dazu kommt die reelle Lösung $\lambda=1$ für die Drehachse.

Das gilt für jede Drehung im Raum, um welchen Winkel auch immer: Die Drehachse ist ein Eigenvektor zum Eigenwert $1$. (Die charakteristische Gleichung einer $(3\times 3)$-Matrix ist eine Gleichung dritten Grades, und eine solche Gleichung hat immer mindestens eine reelle Lösung.)
````

## Zweimal drehen

Was passiert, wenn wir die Vierteldrehung zweimal hintereinander ausführen? Zwei Vierteldrehungen ergeben eine halbe Drehung. Jeder Vektor zeigt danach genau in die entgegengesetzte Richtung ({numref}`Abb. %s <vierteldrehung>`). Rechnen wir nach:

```{math}
:label: chap03sec04_r_quadrat
\mathbf{R}^2=\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}=\begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}=(-1)\cdot\mathbf{E}_{2}.
```

```{figure} pics/vierteldrehung.svg
---
width: 420px
name: vierteldrehung
---
Die Vierteldrehung $\mathbf{R}$ dreht jeden Vektor um einen rechten Winkel. Zweimal angewendet, zeigt der Vektor in die entgegengesetzte Richtung: $\mathbf{R}^2\vec{v}=-\vec{v}$. Nach vier Vierteldrehungen ist er wieder am Ausgangspunkt
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Die Matrix $(-1)\cdot\mathbf{E}_{2}$ macht aus jedem Vektor $\vec{v}$ den Vektor $-\vec{v}$. Sie spiegelt die Ebene am Ursprung $\mathcal{O}$.

## Skalarmultiplikationen als Abbildungen

Wir haben in diesem Kapitel gesehen, dass sich Streckungen, Scherungen, Spiegelungen und Drehungen alle als Multiplikation mit einer Matrix schreiben lassen. Wir wollen nun konsequent sein und *alle* Transformationen von Vektoren als Matrixmultiplikationen auffassen, auch die Skalarmultiplikation, also die Multiplikation eines Vektors mit einer Zahl. Multiplizieren wir einen Vektor mit einer reellen Zahl $r$, dann strecken wir ihn um den Faktor $r$, in alle Richtungen gleich. Dieselbe Abbildung beschreibt die Matrix $r\cdot\mathbf{E}_{2}$, denn es ist $(r\cdot\mathbf{E}_{2})\,\vec{x}=r\cdot\vec{x}$ für jeden Vektor $\vec{x}$. Die Spiegelung am Ursprung fassen wir also nicht mehr als Multiplikation mit $-1$ auf, sondern als Abbildung $(-1)\cdot\mathbf{E}_{2}$. Und zwei Zahlen nacheinander zu multiplizieren heißt, die zugehörigen Abbildungen hintereinander auszuführen: $(r\cdot\mathbf{E}_{2})(s\cdot\mathbf{E}_{2})=(r\cdot s)\cdot\mathbf{E}_{2}$.

So gesehen beschreibt jede reelle Zahl $r$ eine Abbildung, nämlich $r\cdot\mathbf{E}_{2}$. Gelingt uns auf diese Weise auch die Vierteldrehung? Mit welcher Zahl $r$ ist $r\cdot\mathbf{E}_{2}=\mathbf{R}$? Mit keiner reellen Zahl. Die Matrix $r\cdot\mathbf{E}_{2}$ streckt alle Vektoren gleich und lässt deshalb jede Richtung unverändert, während die Vierteldrehung keine einzige Richtung festhält.

Wir wissen aber, was eine solche Zahl können müsste. Zweimal hintereinander ausgeführt ergibt die Vierteldrehung nach Gleichung {eq}`chap03sec04_r_quadrat` die Abbildung $(-1)\cdot\mathbf{E}_{2}$, und die gehört zur Zahl $-1$. Die gesuchte Zahl müsste also mit sich selbst multipliziert $-1$ ergeben. Eine reelle Zahl mit dieser Eigenschaft gibt es nicht, denn das Quadrat einer reellen Zahl ist nie negativ. Die Abbildung, die eine solche Zahl beschreiben würde, gibt es aber sehr wohl: die Vierteldrehung.

```{admonition} Merke: Die Vierteldrehung verlangt eine „Wurzel aus −1“
Jede reelle Zahl $r$ beschreibt eine Streckung $r\cdot\mathbf{E}_{2}$. Die Vierteldrehung $\mathbf{R}$ ist keine Streckung, aber zweimal angewendet ergibt sie $(-1)\cdot\mathbf{E}_{2}$. Eine Zahl, die die Vierteldrehung beschreibt, müsste deshalb mit sich selbst multipliziert $-1$ ergeben.
```

(Auch die Vierteldrehung in die andere Richtung, also im Uhrzeigersinn, ergibt zweimal angewendet $(-1)\cdot\mathbf{E}_{2}$. Ihre Matrix ist $-\mathbf{R}$, und auch für sie gilt $(-\mathbf{R})^2=(-1)\cdot\mathbf{E}_{2}$. Es gibt also zwei solche „Wurzeln“, so wie $2$ und $-2$ beide Wurzeln aus $4$ sind.)
