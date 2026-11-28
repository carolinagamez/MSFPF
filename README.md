
# Proyecto final — Modelado y control del sistema respiratorio: EPOC por bronquitis crónica

Repositorio académico correspondiente al **proyecto final de la asignatura Modelado de Sistemas Fisiológicos**, del programa de Ingeniería Biomédica del Tecnológico Nacional de México / Instituto Tecnológico de Tijuana.

El proyecto desarrolla una representación eléctrica del **sistema respiratorio**, comparando una condición fisiológica de referencia (**control**) con una condición patológica asociada con la **enfermedad pulmonar obstructiva crónica (EPOC) por bronquitis crónica (caso)**.

Se integran el análisis fisiológico, la formulación matemática, el modelado mediante circuitos eléctricos equivalentes, el análisis de estabilidad, la simulación computacional y el diseño de un controlador PID para evaluar las diferencias dinámicas entre ambas condiciones.

**Docente:** Dr. Paul Antonio Valle Trujillo  
**Correo:** paul.valle@tectijuana.edu.mx  
**Departamento:** Ingeniería Eléctrica y Electrónica  
**Institución:** Tecnológico Nacional de México / Instituto Tecnológico de Tijuana  
**Asignatura:** Modelado de Sistemas Fisiológicos  
**Programa:** Ingeniería Biomédica

### Integrantes
Nicole Arredondo Arévalo · 23212179 · l23212179@tectijuana.edu.mx  
Carolina Gamez Flores · 23212193 · l23212193@tectijuana.edu.mx  
Judith Valeria Soriano Angeles · 23212231 · l23212231@tectijuana.edu.mx


**Repositorio de la asignatura:** https://github.com/DrPaulValle/MSF-IBF1020  
**Sede:** Blvd. Alberto Limón Padilla s/n, Tijuana, C. P. 22454, B. C., México.

---

<a id="contenido"></a>
## Contenido

1. [Resumen](#resumen)
2. [Competencia y objetivos](#objetivos)
3. [Relación con el temario](#temario)
4. [Modelo físico y analogía eléctrica](#analogia)
5. [Formulación matemática](#modelo)
6. [Análisis temporal y de estabilidad](#analisis)
7. [Señales de entrada y condiciones de simulación](#senales)
8. [Implementación en MATLAB, Simulink y Simscape](#matlab)
9. [Control en lazo cerrado y sintonización PID](#pid)
10. [Reproducción en Python](#python)
11. [Controlador analógico y laboratorio](#laboratorio)
12. [Resultados y verificación cruzada](#resultados)
13. [Flujo de trabajo](#flujo)
14. [Actividades del estudiante](#actividades)
15. [Estructura del repositorio](#estructura)
16. [Requisitos](#requisitos)
17. [Reproducibilidad y entregables](#reproducibilidad)
18. [Referencias](#referencias)

---

<a id="resumen"></a>
## Resumen

El proyecto tiene como propósito **modelar, analizar y controlar el comportamiento dinámico del sistema respiratorio**, mediante una analogía eléctrica que representa propiedades fundamentales de la mecánica ventilatoria. Se estudia la respuesta de un individuo sano (**control**) y de un individuo con **EPOC asociada con bronquitis crónica (caso)**, considerando el incremento de la resistencia al flujo aéreo y las modificaciones en la dinámica respiratoria.

El modelo utiliza un circuito eléctrico equivalente formado por una inductancia $L$, dos resistencias $R_1$ y $R_2$, y dos capacitancias $C_1$ y $C_2$. Estos componentes representan, respectivamente, la inertancia respiratoria, la resistencia de las vías aéreas y la distensibilidad de dos compartimentos pulmonares. A partir de las leyes de Kirchhoff se formulan las ecuaciones integro-diferenciales y se obtiene una **función de transferencia de tercer orden** para analizar los polos, la estabilidad y la respuesta temporal del sistema.

La comparación se realiza mediante una entrada de **pulso rectangular**, aplicada entre $t=1\ \mathrm{s}$ y $t=2\ \mathrm{s}$, con amplitud unitaria. Se implementan las funciones de transferencia del control y del caso en MATLAB/Simulink y Python, y se incorpora un **controlador PID con retroalimentación negativa** para modificar la respuesta del sistema alterado.

El trabajo integra el análisis matemático, la construcción de modelos en Simulink y Simscape Electrical, la sintonización del controlador mediante PID Tuner, las simulaciones computacionales y la comparación de los resultados. Asimismo, se documenta el desarrollo mediante una **bitácora de proyecto**, un **ensayo gráfico**, un diagrama fisiológico elaborado en BioRender y las evidencias correspondientes a las implementaciones realizadas.

El modelo constituye una aproximación fenomenológica de la mecánica respiratoria. Los parámetros eléctricos se seleccionan con fines académicos para reproducir diferencias dinámicas entre ambas condiciones y no representan mediciones fisiológicas obtenidas directamente de pacientes.

**Palabras clave:** sistema respiratorio; EPOC; bronquitis crónica; mecánica ventilatoria; circuito RLC; modelado fisiológico; función de transferencia; controlador PID; MATLAB; Simulink; Simscape Electrical; Python; análisis de estabilidad.

[Volver al contenido](#contenido)

---

<a id="objetivos"></a>
## Competencia y objetivos

### Competencia a desarrollar

Modeliza sistemas fisiológicos mediante analogías eléctricas, ecuaciones diferenciales y funciones de transferencia para analizar su comportamiento dinámico y diseñar estrategias de control mediante técnicas de control clásico.

En este proyecto se interpreta la mecánica del sistema respiratorio y las alteraciones asociadas con la EPOC por bronquitis crónica, construyendo un circuito eléctrico equivalente que permite comparar las condiciones control y caso. Se integran el análisis matemático, la simulación computacional, el diseño de un controlador PID y la documentación del proceso de modelado.

### Objetivo general

**Desarrollar y analizar un modelo eléctrico equivalente del sistema respiratorio**, representando las diferencias entre una condición fisiológica normal y una condición asociada con EPOC por bronquitis crónica, mediante funciones de transferencia, simulación computacional y un sistema de control PID que permita modificar la respuesta dinámica del caso.

### Objetivos específicos

- Interpretar la fisiología respiratoria y las alteraciones mecánicas asociadas con la bronquitis crónica obstructiva.
- Establecer la correspondencia entre presión, flujo aéreo, resistencia, distensibilidad e inertancia con variables y componentes eléctricos.
- Construir un circuito equivalente de tercer orden para representar dos compartimentos pulmonares.
- Definir los parámetros del control y del caso, considerando las diferencias en resistencia e inertancia respiratoria.
- Formular las ecuaciones integro-diferenciales del circuito mediante las leyes de Kirchhoff.
- Obtener las funciones de transferencia de ambas condiciones utilizando la transformada de Laplace.
- Calcular los polos, evaluar la estabilidad y determinar el error en estado estacionario.
- Analizar las respuestas ante un pulso rectangular de duración finita.
- Implementar los modelos mediante MATLAB/Simulink y Simscape Electrical.
- Diseñar y sintonizar un controlador PID con retroalimentación negativa.
- Reproducir las simulaciones mediante Python y comparar los resultados computacionales.
- Documentar el desarrollo mediante el análisis matemático, la bitácora, el ensayo gráfico y las evidencias del proyecto.
- Organizar los archivos y resultados en un repositorio de GitHub para facilitar su consulta y reproducibilidad.

[Volver al contenido](#contenido)

---

<a id="temario"></a>
## Relación con el temario

El proyecto integra los conocimientos de modelado matemático y control de sistemas fisiológicos mediante el estudio de la mecánica respiratoria y las alteraciones dinámicas asociadas con la enfermedad pulmonar obstructiva.

| Área temática | Contenidos aplicados |
|---|---|
| Sistemas de control retroalimentados | Lazo abierto, lazo cerrado, seguimiento de referencia y respuesta temporal |
| Modelado matemático de sistemas fisiológicos | Analogías eléctricas, leyes de Kirchhoff, ecuaciones diferenciales y funciones de transferencia |
| Análisis de sistemas dinámicos | Polos, estabilidad, respuesta transitoria y error en estado estacionario |
| Diseño de controladores | Control proporcional, integral y derivativo; sintonización mediante PID Tuner |
| Simulación computacional | MATLAB, Simulink, Simscape Electrical y Python |

El desarrollo relaciona **Fisiología Respiratoria, Ingeniería Eléctrica, Modelado Matemático y Teoría de Control**, permitiendo representar las propiedades mecánicas del sistema respiratorio mediante componentes eléctricos y analizar sus respuestas frente a diferentes condiciones.

[Volver al contenido](#contenido)

---

<a id="analogia"></a>
## Modelo físico y analogía eléctrica

### 1. Descripción del sistema fisiológico

La ventilación pulmonar depende de la interacción entre la presión que impulsa el movimiento del aire, la resistencia de las vías respiratorias, la distensibilidad pulmonar y los efectos inerciales asociados con el desplazamiento del gas.

En condiciones fisiológicas normales, estas propiedades permiten el movimiento del aire hacia los compartimentos pulmonares y su posterior salida. En la **EPOC por bronquitis crónica**, la inflamación de las vías aéreas, la hipersecreción de moco y el estrechamiento bronquial incrementan la resistencia al flujo aéreo y modifican el comportamiento dinámico del sistema.

Para representar estas diferencias se utiliza un modelo eléctrico de parámetros concentrados, compuesto por dos ramas respiratorias equivalentes.

### 2. Correspondencia fisiológica y eléctrica

La analogía establece que la **presión respiratoria equivale al voltaje eléctrico**, mientras que el **flujo volumétrico de aire equivale a la corriente eléctrica**.

| Variable o componente | Representación eléctrica | Interpretación fisiológica |
|---|---|---|
| $V_e(t)$ | Voltaje de entrada | Presión impulsora equivalente aplicada a las vías respiratorias |
| $V_s(t)$ | Voltaje de salida | Presión equivalente en el nodo de bifurcación |
| $i(t)$ | Corriente total | Flujo de aire hacia el sistema |
| $i_1(t)$ | Corriente de la primera rama | Flujo equivalente hacia el compartimento pulmonar 1 |
| $i_2(t)$ | Corriente de la segunda rama | Flujo equivalente hacia el compartimento pulmonar 2 |
| $R_1$ y $R_2$ | Resistencias | Resistencia al flujo aéreo en las dos ramas respiratorias |
| $C_1$ y $C_2$ | Capacitancias | Distensibilidad de los compartimentos pulmonares |
| $L$ | Inductancia | Inertancia del aire y de los elementos respiratorios acelerados |

El circuito considera una fuente $V_e(t)$ conectada en serie con la inductancia $L$. Posteriormente, en el nodo $V_s(t)$, se conectan dos ramas en paralelo: la primera contiene $R_1$ y $C_1$ en serie, mientras que la segunda contiene $R_2$ y $C_2$ en serie.

La presencia de una inductancia y dos capacitancias permite representar un **sistema dinámico de tercer orden**.

### 3. Parámetros del control y del caso

Los parámetros seleccionados para la simulación son:

| Componente | Control | Caso |
|---|---:|---:|
| $L$ | $0.1\ \mathrm{H}$ | $1.5\ \mathrm{H}$ |
| $R_1$ | $1\ \Omega$ | $4\ \Omega$ |
| $R_2$ | $1\ \Omega$ | $4\ \Omega$ |
| $C_1$ | $0.5\ \mathrm{F}$ | $0.5\ \mathrm{F}$ |
| $C_2$ | $0.5\ \mathrm{F}$ | $0.5\ \mathrm{F}$ |

En el caso correspondiente a EPOC por bronquitis crónica, las resistencias $R_1$ y $R_2$ aumentan de $1\ \Omega$ a $4\ \Omega$, representando una mayor oposición al flujo de aire. También se modifica la inductancia $L$, mientras que las capacitancias $C_1$ y $C_2$ permanecen constantes.

Estos cambios permiten reproducir diferencias en la amplitud, la velocidad de respuesta y la recuperación del sistema frente a un estímulo de presión equivalente.

### 4. Representación biológica

Se elaboró un diagrama mediante BioRender que relaciona la anatomía respiratoria, los compartimentos pulmonares y las principales variables del modelo eléctrico.

![Representación fisiológica del sistema respiratorio](BioRender_proyecto.jpeg)

**Figura 1.** Representación del sistema respiratorio y comparación entre bronquio sano (control) y EPOC por bronquitis crónica (caso). Elaboración mediante BioRender.

El diagrama ilustra la correspondencia entre las propiedades respiratorias y los componentes eléctricos. Las condiciones control y caso se implementan mediante dos parametrizaciones del circuito equivalente, no mediante la asignación de una enfermedad diferente a cada rama del mismo circuito.

### 5. Alcance de la analogía

La representación eléctrica permite analizar cualitativamente la influencia de la resistencia y la inertancia sobre el comportamiento dinámico de un sistema respiratorio simplificado.

Sin embargo, el modelo no reproduce toda la complejidad anatómica y fisiológica de la enfermedad, como la limitación espiratoria no lineal, el atrapamiento aéreo, el intercambio gaseoso o la regulación neuromuscular de la respiración.

Los valores de los componentes se consideran parámetros académicos seleccionados para comparar respuestas dinámicas, por lo que no deben interpretarse directamente como magnitudes clínicas medidas en pacientes.

[Volver al contenido](#contenido)

---

<a id="modelo"></a>
## Formulación matemática

### 1. Ecuaciones integro-diferenciales

El circuito eléctrico equivalente del sistema respiratorio está formado por una inductancia $L$ conectada en serie con dos ramas paralelas. Cada rama contiene una resistencia y una capacitancia conectadas en serie.

Aplicando la ley de corrientes de Kirchhoff en el nodo de bifurcación:

```math
i(t)=i_1(t)+i_2(t).
```

Mediante la ley de voltajes de Kirchhoff, la entrada se relaciona con la caída de tensión en la inductancia y el voltaje de salida:

```math
V_e(t)=L\frac{di(t)}{dt}+V_s(t).
```

Para las ramas correspondientes a los compartimentos pulmonares:

```math
V_s(t)=R_1i_1(t)+\frac{1}{C_1}\int_0^t i_1(\tau)\,d\tau.
```

```math
V_s(t)=R_2i_2(t)+\frac{1}{C_2}\int_0^t i_2(\tau)\,d\tau.
```

Estas ecuaciones representan la relación entre el estímulo de presión equivalente, la inertancia respiratoria, las resistencias al flujo aéreo y la distensibilidad de los compartimentos pulmonares.

### 2. Función de transferencia

Aplicando la transformada de Laplace con condiciones iniciales nulas:

```math
V_e(s)=LsI(s)+V_s(s).
```

Las corrientes de las ramas se expresan como:

```math
I_1(s)=\frac{V_s(s)}{R_1+\frac{1}{C_1s}}.
```

```math
I_2(s)=\frac{V_s(s)}{R_2+\frac{1}{C_2s}}.
```

Sustituyendo ambas corrientes en la ecuación de entrada:

```math
V_e(s)=Ls[I_1(s)+I_2(s)]+V_s(s).
```

La expresión resultante es:

```math
V_e(s)=V_s(s)\left[
1+\frac{LC_1s^2}{R_1C_1s+1}
+\frac{LC_2s^2}{R_2C_2s+1}
\right].
```

Agrupando términos y despejando la función de transferencia:

```math
\boxed{
G(s)=\frac{V_s(s)}{V_e(s)}
=
\frac{
R_1R_2C_1C_2s^2+
(R_1C_1+R_2C_2)s+1
}{
LC_1C_2(R_1+R_2)s^3+
[L(C_1+C_2)+R_1R_2C_1C_2]s^2+
(R_1C_1+R_2C_2)s+1
}
}
```

La presencia de la inductancia y las dos capacitancias da lugar a un modelo dinámico de tercer orden.

### 3. Función de transferencia del control

Los parámetros correspondientes al individuo sano son:

- $L=0.1\ \mathrm{H}$
- $R_1=R_2=1\ \Omega$
- $C_1=C_2=0.5\ \mathrm{F}$

Sustituyendo estos valores:

```math
\boxed{
G_{\mathrm{control}}(s)=
\frac{0.25s^2+s+1}
{0.05s^3+0.35s^2+s+1}
}
```

### 4. Función de transferencia del caso

Para representar el comportamiento asociado con EPOC por bronquitis crónica se utilizan:

- $L=1.5\ \mathrm{H}$
- $R_1=R_2=4\ \Omega$
- $C_1=C_2=0.5\ \mathrm{F}$

Sustituyendo los parámetros:

```math
\boxed{
G_{\mathrm{caso}}(s)=
\frac{4s^2+4s+1}
{3s^3+5.5s^2+4s+1}
}
```

Las funciones de transferencia presentan diferentes coeficientes debido al incremento de las resistencias y la inductancia del caso, lo que modifica la dinámica transitoria del sistema.

### 5. Representación mediante ecuaciones de estado

Se seleccionan como variables de estado la corriente de la inductancia y los voltajes de los capacitores:

```math
x_1(t)=i(t),\qquad
x_2(t)=V_{C_1}(t),\qquad
x_3(t)=V_{C_2}(t).
```

El voltaje de salida se obtiene mediante:

```math
V_s(t)=
\frac{x_1(t)+\frac{x_2(t)}{R_1}+\frac{x_3(t)}{R_2}}
{\frac{1}{R_1}+\frac{1}{R_2}}.
```

Las ecuaciones diferenciales de primer orden son:

```math
\boxed{
\frac{dx_1(t)}{dt}
=
\frac{V_e(t)-V_s(t)}{L}
}
```

```math
\boxed{
\frac{dx_2(t)}{dt}
=
\frac{V_s(t)-x_2(t)}{R_1C_1}
}
```

```math
\boxed{
\frac{dx_3(t)}{dt}
=
\frac{V_s(t)-x_3(t)}{R_2C_2}
}
```

Esta representación permite implementar el modelo mediante bloques de integración en Simulink y verificar su equivalencia con las funciones de transferencia y el circuito de Simscape Electrical.

[Volver al contenido](#contenido)

---

<a id="analisis"></a>
## Análisis temporal y de estabilidad

### 1. Error en estado estacionario

Para calcular el error en estado estacionario ante una entrada escalón unitario se utiliza el teorema del valor final:

```math
e_{ss}=\lim_{s\to0}sE(s).
```

Considerando un sistema estable y una entrada escalón unitario:

```math
E(s)=\frac{1-G(s)}{s}.
```

Por lo tanto:

```math
\boxed{
e_{ss}=1-G(0)
}
```

**Condición de referencia (control)**

```math
G_{\mathrm{control}}(0)=
\frac{1}{1}=1.
```

```math
\boxed{
e_{ss,\mathrm{control}}=1-1=0
}
```

**Condición alterada (caso)**

```math
G_{\mathrm{caso}}(0)=
\frac{1}{1}=1.
```

```math
\boxed{
e_{ss,\mathrm{caso}}=1-1=0
}
```

Ambas condiciones presentan una ganancia estática unitaria. Esto significa que, ante una entrada escalón sostenida, las respuestas convergen al mismo valor final, aunque sus comportamientos transitorios son diferentes.

La diferencia estacionaria entre ambas condiciones es:

```math
\boxed{
\Delta V_s(\infty)=1-1=0
}
```

Este resultado corresponde al análisis ante un escalón unitario. En la simulación del proyecto se utiliza un pulso rectangular de duración finita, por lo que la entrada regresa a cero y ambas salidas también tienden a cero después de finalizar el estímulo.

### 2. Cálculo de polos

Los polos se determinan a partir de las raíces del denominador de cada función de transferencia.

**Condición de referencia (control)**

```math
0.05s^3+0.35s^2+s+1=0.
```

Los polos obtenidos son:

```math
\boxed{
\begin{aligned}
\lambda_1&=-2,\\
\lambda_2&=-2.5+j1.9365,\\
\lambda_3&=-2.5-j1.9365.
\end{aligned}
}
```

**Condición alterada (caso)**

```math
3s^3+5.5s^2+4s+1=0.
```

Los polos correspondientes son:

```math
\boxed{
\begin{aligned}
\lambda_1&=-0.5,\\
\lambda_2&=-0.6667+j0.4714,\\
\lambda_3&=-0.6667-j0.4714.
\end{aligned}
}
```

### 3. Interpretación de estabilidad

Los polos del control y del caso presentan parte real negativa. Por lo tanto, ambos sistemas son **asintóticamente estables**.

La presencia de polos complejos conjugados indica que los modelos incluyen modos dinámicos oscilatorios amortiguados.

| Característica | Control | Caso |
|---|---|---|
| Orden del modelo | Tercero | Tercero |
| Polo real | $-2$ | $-0.5$ |
| Polos complejos | $-2.5\pm j1.9365$ | $-0.6667\pm j0.4714$ |
| Ganancia estática | $1$ | $1$ |
| Error estacionario al escalón | $0$ | $0$ |
| Estabilidad | Estable | Estable |

Los polos del caso se encuentran más próximos al eje imaginario que los del control, lo que indica una dinámica más lenta y una recuperación prolongada después del estímulo.

### 4. Análisis de la respuesta temporal

Ante el pulso rectangular, la respuesta del control presenta una evolución rápida, mientras que la condición asociada con EPOC muestra un incremento más gradual y una recuperación más lenta.

Las diferencias se explican por las modificaciones de las resistencias y de la inductancia, que alteran los tiempos característicos y el amortiguamiento del sistema.

El análisis de polos permite anticipar las diferencias observadas en las simulaciones de MATLAB/Simulink y Python.

[Volver al contenido](#contenido)

---

<a id="senales"></a>
## Señales de entrada y condiciones de simulación

### 1. Señal de entrada

Para evaluar las condiciones control y caso se utiliza un **pulso rectangular unitario**, aplicado durante un intervalo de tiempo limitado.

La señal se define mediante:

```math
\boxed{
V_e(t)=u(t-1)-u(t-2)
}
```

Donde $u(t)$ representa la función escalón unitario.

De manera equivalente:

```math
V_e(t)=
\begin{cases}
0, & t<1,\\
1, & 1\leq t<2,\\
0, & t\geq2.
\end{cases}
```

El pulso presenta una amplitud de $1\ \mathrm{V}$ y una duración de $1\ \mathrm{s}$.

Esta señal permite observar tres etapas: la condición inicial sin estímulo, la respuesta durante la aplicación del pulso y la recuperación posterior.

La entrada representa un estímulo de presión equivalente normalizado y no una presión respiratoria clínica expresada directamente en unidades fisiológicas.

### 2. Condiciones de simulación

| Parámetro | MATLAB/Simulink | Python |
|---|---|---|
| Intervalo temporal | $0$ a $10\ \mathrm{s}$ | $0$ a $10\ \mathrm{s}$ |
| Señal de entrada | Pulso rectangular | Pulso rectangular |
| Amplitud | $1\ \mathrm{V}$ | $1\ \mathrm{V}$ |
| Inicio del pulso | $1\ \mathrm{s}$ | $1\ \mathrm{s}$ |
| Final del pulso | $2\ \mathrm{s}$ | $2\ \mathrm{s}$ |
| Solver | `ode15s` | `forced_response` |
| Paso máximo / discretización | $10^{-3}\ \mathrm{s}$ | $10^{-3}\ \mathrm{s}$ |

### 3. Configuración en MATLAB

El modelo se ejecuta mediante el cuaderno computacional utilizando:

```matlab
clc; clear; close all; warning('off','all')
open_system('sistema')

parameters.StopTime = '10';
parameters.Solver = 'ode15s';
parameters.MaxStep = '1e-3';

x = sim('sistema',parameters);
```

### 4. Configuración en Python

El vector de tiempo y la señal rectangular se generan mediante:

```python
x0,t0,tend,dt,w,h = 0,0,10,1E-3,7,3.5

N_muestras = round((tend-t0)/dt)+1
t = np.linspace(t0,tend,N_muestras)

u2 = np.zeros(N_muestras)
u2[round(1/dt):round(2/dt)] = 1

u = u2[:,np.newaxis]
```

### 5. Señales analizadas

La comparación considera cuatro señales principales:

- **$V_e(t)$:** entrada aplicada al sistema.
- **$V_{s,\mathrm{control}}(t)$:** respuesta del individuo sano.
- **$V_{s,\mathrm{caso}}(t)$:** respuesta correspondiente a EPOC por bronquitis crónica.
- **$V_{s,\mathrm{PID}}(t)$:** respuesta del caso con controlador PID.

La representación conjunta de estas señales permite comparar sus amplitudes, tiempos de respuesta, comportamiento transitorio y recuperación posterior al estímulo.

[Volver al contenido](#contenido)

---

<a id="matlab"></a>
## Implementación en MATLAB, Simulink y Simscape

La implementación computacional se desarrolla utilizando tres representaciones complementarias: ecuaciones diferenciales, funciones de transferencia y circuitos eléctricos equivalentes.

| Implementación | Descripción | Propósito |
|---|---|---|
| Ecuaciones diferenciales | Modelo de tercer orden mediante bloques de Simulink | Representar matemáticamente la dinámica respiratoria |
| Funciones de transferencia | Modelos de control y caso | Comparar las respuestas temporales |
| Simscape Electrical | Circuitos RLC equivalentes | Reproducir la analogía eléctrica del sistema |

### 1. Modelo mediante ecuaciones diferenciales

El sistema se representa mediante las relaciones obtenidas a partir de las leyes de Kirchhoff:

```math
V_e(t)=L\frac{di(t)}{dt}+V_s(t).
```

```math
i(t)=i_1(t)+i_2(t).
```

```math
V_s(t)=R_1i_1(t)+\frac{1}{C_1}\int_0^t i_1(\tau)\,d\tau.
```

```math
V_s(t)=R_2i_2(t)+\frac{1}{C_2}\int_0^t i_2(\tau)\,d\tau.
```

Estas ecuaciones permiten construir una representación mediante bloques de integración y operaciones algebraicas para comparar las condiciones control y caso.

### 2. Modelo mediante funciones de transferencia

Las funciones utilizadas son:

**Control:**

```math
G_{\mathrm{control}}(s)=
\frac{0.25s^2+s+1}
{0.05s^3+0.35s^2+s+1}.
```

**Caso:**

```math
G_{\mathrm{caso}}(s)=
\frac{4s^2+4s+1}
{3s^3+5.5s^2+4s+1}.
```

Estas representaciones permiten analizar el comportamiento de ambos sistemas frente al mismo pulso rectangular y verificar las diferencias en sus respuestas transitorias.

### 3. Modelo en Simscape Electrical

En Simscape Electrical se construye un circuito equivalente compuesto por:

- Una fuente de voltaje controlada por $V_e(t)$.
- Una inductancia $L$ conectada en serie con la entrada.
- Una rama formada por $R_1$ y $C_1$ conectados en serie.
- Una segunda rama formada por $R_2$ y $C_2$ conectados en serie.
- Un sensor de voltaje conectado al nodo de salida $V_s(t)$.

Los valores de los componentes se modifican para representar las condiciones control y caso, manteniendo la misma estructura del circuito.

### 4. Ejecución desde MATLAB

El cuaderno computacional permite ejecutar el modelo de Simulink y recuperar las señales obtenidas durante la simulación.

Las variables utilizadas son:

| Variable | Descripción |
|---|---|
| `x.t` | Vector de tiempo |
| `x.Ve` | Señal de entrada |
| `x.Fsx` | Respuesta del control |
| `x.Fsy` | Respuesta del caso |
| `x.PID` | Respuesta del sistema con controlador |

La representación gráfica se realiza mediante:

```matlab
plotsignals(x.t,x.Ve,x.Fsx,x.Fsy,x.PID,'Control y caso');
```

Las señales se exportan en formato PDF vectorial mediante:

```matlab
exportgraphics(gcf,[signal,'_matlab.pdf'],'ContentType','vector')
```

El archivo generado contiene la comparación de las respuestas del control, caso y sistema con PID durante el intervalo de simulación.

### 5. Comparación de las respuestas

La simulación del control presenta una respuesta rápida durante la aplicación del pulso, seguida de un transitorio amortiguado cuando finaliza el estímulo.

En el caso asociado con EPOC por bronquitis crónica, la respuesta es más lenta y presenta una recuperación prolongada, consistente con la ubicación de sus polos en el plano complejo.

La incorporación del controlador PID modifica la respuesta del caso para mejorar el seguimiento de la señal de entrada.

Los resultados obtenidos se reproducen mediante Python, permitiendo realizar una verificación cruzada de las funciones de transferencia, la estabilidad y las respuestas temporales.

[Volver al contenido](#contenido)

---

<a id="pid"></a>
## Control en lazo cerrado y sintonización PID

### 1. Sistema de retroalimentación negativa

Para modificar el comportamiento dinámico del caso asociado con EPOC por bronquitis crónica se implementa un **controlador proporcional-integral-derivativo (PID)** con retroalimentación negativa unitaria.

El controlador recibe la diferencia entre la señal de referencia y la salida del sistema:

```math
e(t)=r(t)-V_{s,\mathrm{PID}}(t).
```

La ley de control PID ideal se expresa mediante:

```math
u_c(t)=K_Pe(t)+K_I\int_0^t e(\tau)\,d\tau+K_D\frac{de(t)}{dt}.
```

En el dominio de Laplace:

```math
K(s)=K_P+\frac{K_I}{s}+K_Ds.
```

Para evitar una amplificación excesiva de las componentes de alta frecuencia, se incorpora un filtro en la acción derivativa:

```math
\boxed{
K(s)=K_P+\frac{K_I}{s}+
\frac{K_DN_fs}{s+N_f}
}
```

La función de transferencia del sistema en lazo cerrado es:

```math
\boxed{
T(s)=\frac{K(s)G_{\mathrm{caso}}(s)}
{1+K(s)G_{\mathrm{caso}}(s)}
}
```

### 2. Sintonización del controlador

La sintonización se realizó mediante la herramienta **PID Tuner de MATLAB/Simulink**, considerando las características dinámicas de la planta correspondiente al caso.

Las ganancias seleccionadas fueron:

| Parámetro | Valor |
|---|---:|
| Ganancia proporcional $K_P$ | 958.373770 |
| Ganancia integral $K_I$ | 226785.159192 |
| Ganancia derivativa $K_D$ | 0.135853 |

En la captura de PID Tuner se registra un coeficiente de filtrado derivativo de aproximadamente $N_f=4885.731$. Para la reproducción numérica en Python se empleó $N_f=50$, con el objetivo de limitar la acción derivativa ante los cambios abruptos del pulso rectangular.

### 3. Función de transferencia del controlador en Python

La configuración utilizada en Python corresponde a:

```math
K(s)=958.373770+
\frac{226785.159192}{s}+
\frac{0.135853(50)s}{s+50}.
```

Agrupando los términos:

```math
\boxed{
K(s)=
\frac{
965.166420s^2+
274703.847692s+
11339257.9596
}{
s^2+50s
}
}
```

La implementación utiliza el modelo del caso:

```math
G_{\mathrm{caso}}(s)=
\frac{4s^2+4s+1}
{3s^3+5.5s^2+4s+1}.
```

El controlador permite modificar la respuesta transitoria del caso y mejorar el seguimiento de la señal de referencia aplicada.

### 4. Evidencia de sintonización

![Sintonización del controlador PID](PID.jpeg)

**Figura 2.** Interfaz PID Tuner de MATLAB/Simulink, mostrando las ganancias del controlador, la respuesta sintonizada, el comportamiento del bloque y los indicadores de desempeño.

En la configuración sintonizada mostrada en la figura se observa un tiempo de subida aproximado de $0.00135\ \mathrm{s}$, un tiempo de establecimiento de $0.0104\ \mathrm{s}$ y un sobreimpulso de $10.2\%$.

Estos indicadores corresponden a la prueba de seguimiento al escalón de PID Tuner. La respuesta al pulso rectangular de la simulación completa se analiza de manera independiente.

[Volver al contenido](#contenido)

---

<a id="python"></a>
## Reproducción en Python

La implementación en Python permite reproducir las funciones de transferencia del sistema respiratorio, analizar su estabilidad y comparar las respuestas del control, caso y sistema con controlador PID.

Se utilizan las bibliotecas **NumPy, Matplotlib, SciPy, Python Control Systems Library y pandas** para el procesamiento numérico y la representación de las señales.

### 1. Definición de los modelos

Las funciones de transferencia se establecen mediante:

```python
numControl = [0.25, 1.0, 1.0]
denControl = [0.05, 0.35, 1.0, 1.0]

sysControl = ctrl.tf(numControl,denControl)

numCaso = [4.0, 4.0, 1.0]
denCaso = [3.0, 5.5, 4.0, 1.0]

sysCaso = ctrl.tf(numCaso,denCaso)
```

Los polos se calculan utilizando `np.roots`, mientras que la ganancia estática se determina mediante `ctrl.dcgain`.

### 2. Implementación del controlador PID

El programa incorpora una función que construye el controlador filtrado y el sistema en lazo cerrado:

```python
def controlador_pid(kP,kI,kD,sys,N_filtro=50.0):

    numPID = [
        kP+kD*N_filtro,
        kI+kP*N_filtro,
        kI*N_filtro
    ]

    denPID = [1.0,N_filtro,0.0]

    PID = ctrl.tf(numPID,denPID)

    sysPID = ctrl.feedback(
        ctrl.series(PID,sys),
        1,
        sign=-1
    )

    return sysPID
```

Los parámetros empleados son:

```python
kP = 958.373770
kI = 226785.159192
kD = 0.135853

casoPID = controlador_pid(
    kP,kI,kD,sysCaso,N_filtro=50.0
)
```

### 3. Simulación de las respuestas

Las respuestas de los sistemas en lazo abierto se obtienen mediante:

```python
def openloop(t,sys,entrada):
    _,PAu = ctrl.forced_response(sys,t,entrada,x0)
    return PAu
```

Para el sistema con controlador se utiliza:

```python
def closedloop(t,sysPID,entrada):
    _,PIDu = ctrl.forced_response(sysPID,t,entrada,x0)
    return PIDu
```

Finalmente:

```python
Fsx = openloop(t,sysControl,u[:,0])
Fsy = openloop(t,sysCaso,u[:,0])
PIDu = closedloop(t,casoPID,u[:,0])
```

Las tres respuestas se obtienen utilizando la misma entrada rectangular, permitiendo comparar su comportamiento dinámico durante el estímulo y la recuperación.

### 4. Representación gráfica

El programa genera una figura con cuatro señales:

| Señal | Variable de Python | Color |
|---|---|---|
| Entrada | `u` | Azul |
| Control | `Fsx` | Rosa |
| Caso | `Fsy` | Verde oscuro |
| Caso con PID | `PIDu` | Verde claro discontinuo |

El intervalo de simulación es de $0$ a $10\ \mathrm{s}$, con una discretización de $10^{-3}\ \mathrm{s}$.

El resultado se exporta mediante:

```python
fg.savefig(
    signals[i]+'_python.pdf',
    bbox_inches='tight'
)
```

**Resultado generado:** `Control y caso_python.pdf`.

La simulación permite verificar la diferencia de respuesta entre el control y el caso, así como el efecto del controlador PID sobre la dinámica transitoria.

[Volver al contenido](#contenido)

---

<a id="laboratorio"></a>
## Controlador analógico y laboratorio

### 1. Representación eléctrica del sistema

La implementación física equivalente se fundamenta en el circuito RLC de tercer orden utilizado durante el modelado del sistema respiratorio.

El circuito está compuesto por una inductancia conectada en serie con la entrada y dos ramas paralelas, cada una formada por una resistencia y una capacitancia en serie.

Los parámetros utilizados se resumen a continuación:

| Componente | Control | Caso |
|---|---:|---:|
| $L$ | $0.1\ \mathrm{H}$ | $1.5\ \mathrm{H}$ |
| $R_1$ | $1\ \Omega$ | $4\ \Omega$ |
| $R_2$ | $1\ \Omega$ | $4\ \Omega$ |
| $C_1$ | $0.5\ \mathrm{F}$ | $0.5\ \mathrm{F}$ |
| $C_2$ | $0.5\ \mathrm{F}$ | $0.5\ \mathrm{F}$ |

Estos valores se utilizan como parámetros académicos para reproducir diferencias dinámicas entre las condiciones control y caso.

### 2. Implementación en Simscape Electrical

Mediante Simscape Electrical se construyó el circuito equivalente utilizando:

- Fuente de voltaje controlada.
- Inductancia $L$.
- Resistencias $R_1$ y $R_2$.
- Capacitancias $C_1$ y $C_2$.
- Sensor de voltaje.
- Referencia eléctrica y bloques de configuración del solver.

La señal de entrada se aplica a la fuente controlada y la salida $V_s(t)$ se obtiene en el nodo de bifurcación previo a las dos ramas.

El circuito permite comparar las respuestas del control y del caso ante el pulso rectangular definido para el proyecto.

### 3. Representación del controlador analógico

El controlador PID puede representarse mediante una combinación de etapas proporcional, integral y derivativa, implementadas conceptualmente mediante amplificadores operacionales y redes resistivo-capacitivas.

La representación ideal está dada por:

```math
K(s)=K_P+\frac{K_I}{s}+K_Ds.
```

Las ganancias utilizadas en el proyecto corresponden a las obtenidas durante la sintonización mediante PID Tuner.

Para una realización analógica deben considerarse el filtrado de la acción derivativa, los valores comerciales de los componentes, las tolerancias eléctricas y las limitaciones de los amplificadores operacionales.

### 4. Verificación del modelo

La comprobación del circuito equivalente se desarrolla mediante la comparación entre las respuestas de Simulink, Simscape Electrical y Python.

Las diferencias entre las condiciones control y caso permiten evaluar el efecto del incremento de resistencia e inertancia sobre el comportamiento del modelo respiratorio.

Esta comparación constituye una verificación computacional del modelo eléctrico. No debe confundirse con una validación clínica de la EPOC ni con mediciones obtenidas directamente de pacientes.

[Volver al contenido](#contenido)

---

<a id="resultados"></a>
## Resultados y verificación cruzada

El proyecto permite comparar las respuestas del sistema respiratorio en condiciones de referencia y de EPOC por bronquitis crónica mediante el análisis matemático y la simulación computacional.

Los resultados se obtuvieron mediante MATLAB/Simulink, Simscape Electrical y Python, utilizando las mismas funciones de transferencia y la entrada rectangular definida para el proyecto.

### 1. Comparación de las respuestas

Para la condición control se utiliza:

```math
G_{\mathrm{control}}(s)=
\frac{0.25s^2+s+1}
{0.05s^3+0.35s^2+s+1}.
```

Para el caso asociado con EPOC:

```math
G_{\mathrm{caso}}(s)=
\frac{4s^2+4s+1}
{3s^3+5.5s^2+4s+1}.
```

La simulación permite identificar diferencias en la amplitud, la velocidad de respuesta y la recuperación posterior al estímulo.

El control presenta una respuesta rápida ante la aplicación del pulso, mientras que el caso desarrolla una respuesta más gradual y mantiene un transitorio prolongado después de finalizar la entrada.

### 2. Resultados del análisis de estabilidad

Los polos obtenidos son:

| Condición | Polos | Estabilidad |
|---|---|---|
| Control | $-2$, $-2.5\pm j1.9365$ | Estable |
| Caso | $-0.5$, $-0.6667\pm j0.4714$ | Estable |

Ambos modelos presentan polos con parte real negativa, por lo que son asintóticamente estables.

La posición de los polos del caso, más próxima al eje imaginario, indica una dinámica más lenta y una recuperación prolongada respecto al control.

### 3. Error en estado estacionario

Las funciones de transferencia presentan ganancia estática unitaria:

```math
G_{\mathrm{control}}(0)=1.
```

```math
G_{\mathrm{caso}}(0)=1.
```

Por lo tanto, ante una entrada escalón unitario:

```math
\boxed{
e_{ss,\mathrm{control}}=
e_{ss,\mathrm{caso}}=0
}
```

Este resultado indica que ambas condiciones convergen al mismo valor final ante un escalón sostenido. Sin embargo, sus respuestas transitorias son diferentes.

En la simulación se utiliza un pulso rectangular que finaliza en $t=2\ \mathrm{s}$; por ello, las respuestas retornan progresivamente al valor basal después del estímulo.

### 4. Comparación con controlador PID

La implementación del PID permite modificar la respuesta dinámica del caso mediante retroalimentación negativa.

En las figuras de MATLAB, la respuesta controlada presenta una evolución más rápida que el caso sin controlador y muestra un sobreimpulso durante el intervalo de aplicación del pulso.

Después de finalizar el estímulo, la respuesta controlada presenta un transitorio amortiguado antes de regresar al valor basal.

La acción del controlador mejora la rapidez de seguimiento de la entrada, aunque no elimina completamente los efectos transitorios asociados con los cambios abruptos del pulso.

### 5. Resultados en MATLAB/Simulink

El cuaderno computacional de MATLAB genera la comparación entre las señales de entrada, control, caso y sistema con controlador PID.

**Archivo de resultados:** [Control y caso_matlab.pdf](Control%20y%20caso_matlab.pdf)

La figura permite observar el comportamiento de las respuestas durante el intervalo de $0$ a $10\ \mathrm{s}$, así como las diferencias entre las condiciones en lazo abierto y la respuesta del sistema controlado.

### 6. Resultados en Python

La implementación en Python reproduce los modelos mediante las mismas funciones de transferencia y ganancias PID.

**Archivo de resultados:** [Control y caso_python.pdf](Control%20y%20caso_python.pdf)

Las señales permiten observar la diferencia entre la respuesta rápida del control, la respuesta más lenta del caso y el comportamiento de la planta con controlador.

### 7. Verificación cruzada

| Característica | MATLAB/Simulink | Python |
|---|---|---|
| Entrada | Pulso rectangular | Pulso rectangular |
| Intervalo de simulación | $0$ a $10\ \mathrm{s}$ | $0$ a $10\ \mathrm{s}$ |
| Control | Respuesta rápida | Respuesta rápida |
| Caso | Respuesta más lenta | Respuesta más lenta |
| Sistema con PID | Seguimiento rápido con sobreimpulso | Seguimiento rápido con sobreimpulso |
| Resultado | Figura PDF vectorial | Figura PDF |

Las simulaciones presentan un comportamiento cualitativamente consistente, aunque la configuración del filtro derivativo debe mantenerse uniforme para realizar una comparación cuantitativa exacta entre ambas implementaciones.

### 8. Discusión de resultados

Los resultados obtenidos muestran que el incremento de las resistencias y de la inductancia modifica la dinámica del modelo respiratorio sin alterar su ganancia estática.

El caso correspondiente a EPOC por bronquitis crónica presenta una respuesta más lenta y una recuperación prolongada, características compatibles cualitativamente con una mayor oposición al flujo aéreo.

La incorporación de un controlador PID permite modificar estas características dinámicas, incrementando la rapidez de respuesta del sistema.

El modelo ofrece una representación académica simplificada de la mecánica respiratoria y permite relacionar conceptos de fisiología, análisis de sistemas dinámicos y teoría de control. No representa un procedimiento terapéutico ni un modelo clínico validado.

[Volver al contenido](#contenido)

---


<a id="flujo"></a>
## Flujo de trabajo

```mermaid
flowchart TD
    A["Seleccion del sistema respiratorio y la EPOC"] --> B["Analisis fisiologico y analogia electrica"]
    B --> C["Circuito RLC de tercer orden"]
    C --> D["Definicion de parametros: control y caso"]
    D --> E["Leyes de Kirchhoff"]
    E --> F["Ecuaciones integro-diferenciales"]
    F --> G["Funciones de transferencia"]
    G --> H["Polos, estabilidad y error estacionario"]
    H --> I["Simulacion en MATLAB y Simulink"]
    I --> J["Circuitos en Simscape Electrical"]
    J --> K["Comparacion de respuestas en lazo abierto"]
    K --> L["Diseno y sintonizacion del controlador PID"]
    L --> M["Simulacion en lazo cerrado"]
    M --> N["Reproduccion en Python"]
    N --> O["Verificacion cruzada de resultados"]
    O --> P["Analisis matematico, bitacora y ensayo grafico"]
    P --> Q["Documentacion del proyecto en GitHub"]
```

El procedimiento integra la interpretación de la mecánica respiratoria, el modelado matemático, la simulación computacional y el diseño de un controlador PID.

La comparación entre las condiciones control y caso permite analizar los efectos del incremento de la resistencia y la inertancia sobre la respuesta del sistema respiratorio. Finalmente, la verificación cruzada permite contrastar las implementaciones de MATLAB/Simulink y Python.

[Volver al contenido](#contenido)

---

<a id="actividades"></a>
## Actividades del estudiante

El proyecto final comprende cuatro etapas principales, desde la selección del sistema fisiológico hasta la documentación de los resultados.

### Etapa 1. Investigación y modelado fisiológico

- [x] Seleccionar el sistema fisiológico y la enfermedad de estudio.
- [x] Investigar el funcionamiento normal del sistema respiratorio.
- [x] Identificar las alteraciones mecánicas asociadas con EPOC por bronquitis crónica.
- [x] Elaborar la analogía entre variables respiratorias y componentes eléctricos.
- [x] Diseñar el circuito eléctrico equivalente de tercer orden.
- [x] Definir los parámetros correspondientes al control y al caso.
- [x] Justificar la selección de un pulso rectangular como señal de entrada.
- [x] Elaborar la representación fisiológica mediante BioRender.

### Etapa 2. Formulación y análisis matemático

- [x] Aplicar las leyes de Kirchhoff al circuito equivalente.
- [x] Formular las ecuaciones integro-diferenciales.
- [x] Obtener la función de transferencia general mediante la transformada de Laplace.
- [x] Calcular las funciones de transferencia del control y del caso.
- [x] Determinar los polos de ambas condiciones.
- [x] Analizar la estabilidad y el comportamiento transitorio.
- [x] Calcular el error en estado estacionario.
- [x] Documentar el procedimiento mediante el análisis matemático.

### Etapa 3. Simulación y diseño del controlador

- [x] Implementar el circuito equivalente mediante Simscape Electrical.
- [x] Construir las funciones de transferencia en Simulink.
- [x] Aplicar el pulso rectangular a las condiciones control y caso.
- [x] Comparar las respuestas en lazo abierto.
- [x] Incorporar un controlador PID con retroalimentación negativa.
- [x] Sintonizar las ganancias mediante PID Tuner.
- [x] Analizar la respuesta del caso con controlador.
- [x] Ejecutar el cuaderno computacional de MATLAB.
- [x] Reproducir las funciones de transferencia y el controlador en Python.
- [x] Generar las figuras y exportarlas en formato PDF.
- [x] Comparar los resultados de ambas plataformas.

### Etapa 4. Integración y documentación

- [x] Elaborar la bitácora del proyecto final.
- [x] Integrar el análisis matemático.
- [x] Elaborar el ensayo gráfico.
- [x] Documentar las ganancias y la sintonización del controlador.
- [x] Incorporar las figuras obtenidas en MATLAB y Python.
- [x] Integrar la representación biológica desarrollada en BioRender.
- [x] Organizar los códigos, modelos y documentos del proyecto.
- [x] Elaborar el README con el procedimiento, resultados y referencias.
- [x] Documentar el trabajo colaborativo de las tres integrantes.

[Volver al contenido](#contenido)

---

<a id="estructura"></a>
## Estructura del repositorio

El repositorio contiene los archivos correspondientes al modelado matemático, la simulación computacional, la sintonización del controlador y la documentación académica del proyecto final.

```text
.
├── README.md                         # Documentacion general del proyecto
├── LICENSE                           # Licencia del repositorio
├── analisismath.pdf                  # Desarrollo matematico del sistema
├── Proyecto 00 Bitacora.pdf          # Bitacora del proyecto final
├── Ensayo grafico.pdf                # Ensayo grafico del proyecto
├── BioRender_proyecto.jpeg           # Representacion fisiologica
├── PID.jpeg                          # Evidencia de sintonizacion PID
├── sistema.slx                       # Modelo de Simulink y Simscape
├── Control y caso_matlab.pdf         # Resultados obtenidos en MATLAB
├── Control y caso_python.pdf         # Resultados obtenidos en Python
├── [Cuaderno de MATLAB]              # Archivo computacional .mlx
├── [Programa de Python]              # Codigo fuente .py
└── [Documentacion complementaria]    # Archivos adicionales del proyecto
```

**Organización:** los documentos permiten consultar el procedimiento de análisis, las funciones de transferencia, las simulaciones y los resultados del controlador.

El análisis matemático contiene la deducción de las ecuaciones del sistema. La bitácora documenta las decisiones y el desarrollo del proyecto, mientras que el ensayo gráfico integra la explicación visual del modelo y sus resultados.

Los archivos de MATLAB y Python permiten reproducir la simulación y verificar la consistencia entre las diferentes implementaciones.

[Volver al contenido](#contenido)

---

<a id="requisitos"></a>
## Requisitos

### Software

- **MATLAB:** análisis numérico, ejecución del cuaderno computacional y generación de resultados.
- **Simulink:** implementación de funciones de transferencia y sistemas de control.
- **Simscape Electrical:** construcción de los circuitos eléctricos equivalentes.
- **PID Tuner:** sintonización de las ganancias proporcional, integral y derivativa.
- **Python:** reproducción y análisis computacional de las funciones de transferencia.
- **NumPy:** operaciones numéricas y cálculo de raíces.
- **Matplotlib:** visualización y exportación de las respuestas.
- **SciPy:** herramientas de análisis y procesamiento numérico.
- **Python Control Systems Library:** funciones de transferencia, simulación de respuestas y retroalimentación.
- **pandas:** biblioteca incluida en el programa.
- **BioRender:** elaboración del diagrama fisiológico.
- **Git y GitHub:** organización, documentación y consulta de los archivos del proyecto.

### Parámetros de simulación

| Parámetro | Configuración |
|---|---|
| Tiempo inicial | $0\ \mathrm{s}$ |
| Tiempo final | $10\ \mathrm{s}$ |
| Entrada | Pulso rectangular unitario |
| Inicio del pulso | $1\ \mathrm{s}$ |
| Final del pulso | $2\ \mathrm{s}$ |
| Amplitud | $1\ \mathrm{V}$ |
| Solver de MATLAB | `ode15s` |
| Paso máximo en MATLAB | $10^{-3}\ \mathrm{s}$ |
| Discretización en Python | $10^{-3}\ \mathrm{s}$ |

### Parámetros eléctricos

| Componente | Control | Caso |
|---|---:|---:|
| $L$ | $0.1\ \mathrm{H}$ | $1.5\ \mathrm{H}$ |
| $R_1$ | $1\ \Omega$ | $4\ \Omega$ |
| $R_2$ | $1\ \Omega$ | $4\ \Omega$ |
| $C_1$ | $0.5\ \mathrm{F}$ | $0.5\ \mathrm{F}$ |
| $C_2$ | $0.5\ \mathrm{F}$ | $0.5\ \mathrm{F}$ |

Los parámetros se seleccionan con fines académicos para representar diferencias dinámicas entre un sistema respiratorio de referencia y un modelo asociado con EPOC por bronquitis crónica.

[Volver al contenido](#contenido)

---

<a id="reproducibilidad"></a>
## Reproducibilidad y entregables

### Secuencia de reproducción

1. Consultar la descripción fisiológica del sistema respiratorio y las alteraciones relacionadas con EPOC por bronquitis crónica.
2. Identificar la relación entre presión, flujo aéreo, resistencia, distensibilidad e inertancia.
3. Construir el circuito eléctrico equivalente con una inductancia y dos ramas resistivo-capacitivas.
4. Definir los parámetros correspondientes al control y al caso.
5. Aplicar las leyes de Kirchhoff y obtener las ecuaciones integro-diferenciales del circuito.
6. Utilizar la transformada de Laplace para obtener la función de transferencia de tercer orden.
7. Sustituir los parámetros y calcular los polos, la estabilidad y el error en estado estacionario.
8. Implementar las funciones de transferencia y circuitos equivalentes en MATLAB/Simulink y Simscape Electrical.
9. Aplicar un pulso rectangular unitario entre $t=1\ \mathrm{s}$ y $t=2\ \mathrm{s}$.
10. Comparar las respuestas del control y del caso en lazo abierto.
11. Incorporar un controlador PID con retroalimentación negativa.
12. Sintonizar las ganancias del controlador mediante PID Tuner.
13. Ejecutar el cuaderno computacional de MATLAB y exportar los resultados.
14. Reproducir los modelos y el controlador PID mediante Python.
15. Comparar las respuestas obtenidas en ambas plataformas, considerando las diferencias de configuración del filtro derivativo.
16. Integrar el análisis matemático, la bitácora y el ensayo gráfico.
17. Incorporar el diagrama BioRender y las evidencias del controlador.
18. Documentar el procedimiento y los resultados mediante el repositorio de GitHub.

### Entregables del proyecto

| Entregable | Evidencia |
|---|---|
| Investigación fisiológica | Descripción del sistema respiratorio y EPOC por bronquitis crónica |
| Analogía eléctrica | Correspondencia entre componentes eléctricos y mecánica respiratoria |
| Circuito equivalente | Modelo RLC de tercer orden |
| Análisis matemático | `analisismath.pdf` |
| Bitácora | `Proyecto 00 Bitacora.pdf` |
| Ensayo gráfico | Documento de integración visual del proyecto |
| Funciones de transferencia | Modelos del control y del caso |
| Análisis de estabilidad | Cálculo e interpretación de polos y error estacionario |
| Simulink y Simscape | Archivo `sistema.slx` |
| Sintonización PID | Imagen `PID.jpeg` y ganancias del controlador |
| MATLAB | Cuaderno computacional y resultados en PDF |
| Python | Código fuente y resultados en PDF |
| BioRender | Imagen `BioRender_proyecto.jpeg` |
| Verificación cruzada | Comparación entre MATLAB/Simulink y Python |
| Documentación | `README.md` y archivos complementarios |

### Criterios de reproducibilidad

Para reproducir los resultados deben conservarse los parámetros eléctricos, las funciones de transferencia, la señal de entrada y las condiciones iniciales utilizadas durante las simulaciones.

Las respuestas obtenidas en MATLAB/Simulink y Python pueden compararse mediante sus amplitudes, tiempos de respuesta, sobreimpulso y recuperación posterior al estímulo.

La comparación cuantitativa del sistema controlado requiere emplear el mismo coeficiente de filtrado derivativo en ambas implementaciones, debido a que este parámetro modifica la respuesta dinámica del PID.

La documentación del proyecto permite identificar las decisiones de modelado, los procedimientos matemáticos y las herramientas utilizadas para desarrollar las simulaciones.

[Volver al contenido](#contenido)

---

<a id="referencias"></a>
## Referencias

[1] Chowdhury, A., & Baumert, M. (2026). Respiratory mechanics: Modelling, measurement and clinical applications—A review. *BioMedical Engineering OnLine, 25*, Article 47. https://doi.org/10.1186/s12938-026-01537-2

[2] Dotan, Y., So, J. Y., & Kim, V. (2019). Chronic bronchitis: Where are we now? *Chronic Obstructive Pulmonary Diseases: Journal of the COPD Foundation, 6*(2), 178–192. https://doi.org/10.15326/jcopdf.6.2.2018.0151

[3] Grimby, G., Takishima, T., Graham, W., Macklem, P., & Mead, J. (1968). Frequency dependence of flow resistance in patients with obstructive lung disease. *The Journal of Clinical Investigation, 47*(6), 1455–1465. https://doi.org/10.1172/JCI105837

[4] Otis, A. B., McKerrow, C. B., Bartlett, R. A., Mead, J., McIlroy, M. B., Selverstone, N. J., & Radford, E. P., Jr. (1956). Mechanical factors in distribution of pulmonary ventilation. *Journal of Applied Physiology, 8*(4), 427–443. https://doi.org/10.1152/jappl.1956.8.4.427

[5] Sharp, J. T., Henry, J. P., Sweany, S. K., Meadows, W. R., & Pietras, R. J. (1964). Total respiratory inertance and its gas and tissue components in normal and obese men. *The Journal of Clinical Investigation, 43*(3), 503–509. https://doi.org/10.1172/JCI104936

[6] Valle Trujillo, P. A. (2026). *Modelado de Sistemas Fisiológicos*. Tecnológico Nacional de México / Instituto Tecnológico de Tijuana. https://github.com/DrPaulValle/MSF-IBF1020

---

## Uso académico

Este repositorio documenta el **proyecto final: Modelado y control del sistema respiratorio — EPOC por bronquitis crónica**, desarrollado para la asignatura Modelado de Sistemas Fisiológicos del programa de Ingeniería Biomédica.

Su finalidad es integrar conocimientos de fisiología respiratoria, circuitos eléctricos, ecuaciones diferenciales, funciones de transferencia, análisis de estabilidad, simulación computacional y diseño de controladores PID.

La comparación entre el control y el caso permite analizar cómo las modificaciones de la resistencia al flujo aéreo y la inertancia respiratoria influyen sobre el comportamiento dinámico del sistema.

Los resultados tienen fines exclusivamente académicos. El circuito constituye una representación fenomenológica simplificada y no debe interpretarse como un modelo clínico validado ni como una estrategia de tratamiento para pacientes con EPOC.
