
[![Open in MATLAB Online](https://www.mathworks.com/images/responsive/global/open-in-matlab-online.svg)](https://matlab.mathworks.com/open/github/v1?repo=carolinagamez/MSFPF) 

# Proyecto final — Modelado y control del sistema respiratorio: EPOC por bronquitis crónica

Repositorio académico de la asignatura **Modelado de Sistemas Fisiológicos**, correspondiente al programa de **Ingeniería Biomédica** del Tecnológico Nacional de México / Instituto Tecnológico de Tijuana.

El proyecto integra la interpretación fisiológica, el modelado matemático, la construcción de circuitos eléctricos equivalentes, el análisis temporal y de estabilidad, la simulación computacional y el diseño de un controlador PID.

El sistema de estudio corresponde a la **mecánica respiratoria**, representada mediante un modelo eléctrico de tercer orden que permite comparar una condición fisiológica de referencia (**control**) con una condición asociada con **enfermedad pulmonar obstructiva crónica (EPOC) por bronquitis crónica (caso)**.

**Docente:** Dr. Paul Antonio Valle Trujillo  
**Correo:** paul.valle@tectijuana.edu.mx  
**Departamento:** Ingeniería Eléctrica y Electrónica  
**Institución:** Tecnológico Nacional de México / Instituto Tecnológico de Tijuana  
**Asignatura:** Modelado de Sistemas Fisiológicos  
**Programa:** Ingeniería Biomédica  

**Estudiantes:**  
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
11. [Implementación eléctrica y verificación del modelo](#laboratorio)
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

El proyecto tiene como propósito **modelar, analizar y controlar el comportamiento dinámico del sistema respiratorio** mediante una analogía eléctrica de tercer orden. El modelo representa de manera simplificada la resistencia de las vías aéreas, la distensibilidad pulmonar y la inertancia del flujo respiratorio utilizando dos resistencias $R_1$ y $R_2$, dos capacitancias $C_1$ y $C_2$, y una inductancia $L$.

Se comparan dos condiciones: un **individuo de referencia (control)** y un **caso simulado de EPOC por bronquitis crónica**, representado mediante el incremento de las resistencias y de la inductancia del circuito. A partir de las leyes de Kirchhoff se formulan las ecuaciones integro-diferenciales, se obtiene la función de transferencia mediante la transformada de Laplace y se analizan los polos, la estabilidad y el error en estado estacionario de ambas condiciones.

Para evaluar las respuestas se aplica un **pulso rectangular unitario de un segundo de duración**, entre $t=1\ \mathrm{s}$ y $t=2\ \mathrm{s}$. Los modelos se implementan mediante MATLAB/Simulink y Simscape Electrical, mientras que sus funciones de transferencia se reproducen en Python para realizar una verificación computacional cruzada.

Posteriormente, se incorpora un **controlador PID con retroalimentación negativa**, sintonizado mediante PID Tuner de Simulink, con la finalidad de mejorar la rapidez de respuesta del caso. Se comparan las señales de entrada, control, caso y sistema controlado, evaluando las diferencias en amplitud, comportamiento transitorio y recuperación posterior al estímulo.

El proyecto integra el **análisis matemático**, la **bitácora de desarrollo**, el **ensayo gráfico**, el cuaderno computacional de MATLAB, el código de Python, los resultados de simulación y la representación fisiológica elaborada mediante BioRender. Estos elementos documentan el procedimiento de modelado y permiten relacionar las propiedades dinámicas del circuito con una interpretación simplificada de la mecánica respiratoria.

El modelo es de carácter fenomenológico y académico. Sus parámetros eléctricos no representan directamente mediciones obtenidas de pacientes, por lo que los resultados permiten estudiar tendencias dinámicas sin constituir una validación clínica de la enfermedad.

**Palabras clave:** sistema respiratorio; EPOC; bronquitis crónica; mecánica respiratoria; analogía eléctrica; circuito RLC; modelo de tercer orden; controlador PID; MATLAB; Simulink; Simscape Electrical; Python; simulación *in silico*.

[Volver al contenido](#contenido)

---

<a id="objetivos"></a>
## Competencia y objetivos

### Competencia a desarrollar

Modeliza sistemas fisiológicos mediante analogías eléctricas, ecuaciones diferenciales y funciones de transferencia para analizar su comportamiento dinámico y diseña estrategias de control mediante técnicas de control clásico.

En este proyecto se interpreta la mecánica del sistema respiratorio, considerando las alteraciones asociadas con la EPOC por bronquitis crónica, para construir un circuito eléctrico equivalente de tercer orden. Se comparan las condiciones control y caso, se diseña un controlador PID y se contrastan los resultados obtenidos mediante análisis matemático y simulación computacional.

### Objetivo general

**Desarrollar un modelo matemático y eléctrico del sistema respiratorio** que permita analizar las diferencias dinámicas entre una condición fisiológica normal y una condición asociada con EPOC por bronquitis crónica, mediante funciones de transferencia, análisis de estabilidad, simulación computacional y control PID con retroalimentación negativa.

### Objetivos específicos

- Interpretar las propiedades mecánicas del sistema respiratorio y las alteraciones asociadas con la bronquitis crónica obstructiva.
- Establecer una analogía entre presión respiratoria, flujo aéreo, resistencia, distensibilidad e inertancia y sus correspondientes variables eléctricas.
- Construir un circuito eléctrico equivalente de tercer orden con dos compartimentos respiratorios.
- Definir los parámetros del control y del caso para representar diferencias en resistencia e inertancia.
- Formular las ecuaciones integro-diferenciales mediante las leyes de Kirchhoff.
- Obtener la función de transferencia general y particularizarla para ambas condiciones.
- Calcular los polos, analizar la estabilidad y determinar el error en estado estacionario.
- Comparar las respuestas temporales ante una entrada de pulso rectangular.
- Implementar los modelos mediante MATLAB/Simulink y Simscape Electrical.
- Diseñar y sintonizar un controlador PID con retroalimentación negativa.
- Reproducir las funciones de transferencia y las respuestas mediante Python.
- Verificar la consistencia entre los resultados matemáticos y computacionales.
- Elaborar una representación fisiológica del sistema mediante BioRender.
- Documentar el procedimiento mediante el análisis matemático, la bitácora, el ensayo gráfico y el repositorio de GitHub.

[Volver al contenido](#contenido)

---

<a id="temario"></a>
## Relación con el temario

El proyecto integra contenidos de modelado matemático, sistemas dinámicos y control clásico mediante su aplicación a la mecánica respiratoria.

| Área temática | Contenidos aplicados |
|---|---|
| Sistemas de control retroalimentados | Lazo abierto, lazo cerrado, seguimiento de referencia y respuesta temporal |
| Modelado matemático | Analogías eléctricas, leyes de Kirchhoff, ecuaciones diferenciales y funciones de transferencia |
| Análisis de sistemas dinámicos | Polos, estabilidad, ganancia estática y comportamiento transitorio |
| Diseño de controladores | Control proporcional, integral y derivativo; sintonización mediante PID Tuner |
| Simulación computacional | MATLAB, Simulink, Simscape Electrical y Python |

El proyecto relaciona **Fisiología Respiratoria, Ingeniería Eléctrica, Matemáticas Aplicadas y Teoría de Control**, permitiendo estudiar la influencia de las propiedades mecánicas del sistema respiratorio sobre su respuesta dinámica.

[Volver al contenido](#contenido)

---

<a id="analogia"></a>
## Modelo físico y analogía eléctrica

### 1. Descripción fisiológica

La ventilación pulmonar depende de la interacción entre la presión que impulsa el movimiento del aire, la resistencia de las vías respiratorias, la distensibilidad de los pulmones y los efectos inerciales asociados con la aceleración del flujo aéreo.

En condiciones fisiológicas normales, estas propiedades permiten que el sistema responda a los cambios de presión durante la ventilación.

En la **EPOC con fenotipo de bronquitis crónica**, la inflamación persistente, la hipersecreción de moco y el estrechamiento de las vías aéreas aumentan la resistencia al flujo respiratorio. Estas alteraciones pueden producir una distribución desigual de la ventilación y modificar los tiempos de respuesta y recuperación del sistema.

Para representar estas diferencias se utiliza un circuito eléctrico equivalente con dos compartimentos respiratorios.

### 2. Analogía entre el sistema respiratorio y el circuito eléctrico

Se utiliza una analogía presión-voltaje, en la cual la presión respiratoria se representa mediante voltaje eléctrico y el flujo volumétrico de aire mediante corriente.

| Variable o componente | Representación eléctrica | Interpretación fisiológica |
|---|---|---|
| $V_e(t)$ | Voltaje de entrada | Presión impulsora equivalente |
| $V_s(t)$ | Voltaje de salida | Presión equivalente en el nodo de bifurcación |
| $i(t)$ | Corriente total | Flujo de aire hacia el sistema |
| $i_1(t)$ | Corriente de la rama 1 | Flujo equivalente hacia el compartimento pulmonar 1 |
| $i_2(t)$ | Corriente de la rama 2 | Flujo equivalente hacia el compartimento pulmonar 2 |
| $L$ | Inductancia | Inertancia respiratoria |
| $R_1$ y $R_2$ | Resistencias | Oposición al flujo aéreo en las dos ramas |
| $C_1$ y $C_2$ | Capacitancias | Distensibilidad de los compartimentos pulmonares |

El circuito considera una fuente de voltaje $V_e(t)$ conectada en serie con una inductancia $L$. Después de la inductancia se encuentra el nodo de salida $V_s(t)$, del cual parten dos ramas en paralelo:

- **Rama 1:** resistencia $R_1$ y capacitancia $C_1$ conectadas en serie.
- **Rama 2:** resistencia $R_2$ y capacitancia $C_2$ conectadas en serie.

La inductancia y las dos capacitancias constituyen tres elementos independientes de almacenamiento de energía, por lo que el modelo general presenta una dinámica de tercer orden.

### 3. Parámetros eléctricos del control y del caso

Los valores utilizados para representar ambas condiciones son:

| Componente | Control | Caso |
|---|---:|---:|
| $L$ | $0.1\ \mathrm{H}$ | $1.5\ \mathrm{H}$ |
| $R_1$ | $1\ \Omega$ | $4\ \Omega$ |
| $R_2$ | $1\ \Omega$ | $4\ \Omega$ |
| $C_1$ | $0.5\ \mathrm{F}$ | $0.5\ \mathrm{F}$ |
| $C_2$ | $0.5\ \mathrm{F}$ | $0.5\ \mathrm{F}$ |

La condición de referencia presenta resistencias de $1\ \Omega$ y una inductancia de $0.1\ \mathrm{H}$. En el caso asociado con EPOC por bronquitis crónica, ambas resistencias aumentan a $4\ \Omega$ y la inductancia a $1.5\ \mathrm{H}$, mientras que las capacitancias permanecen constantes.

El incremento de las resistencias representa una mayor oposición al flujo aéreo. La modificación de la inductancia incrementa la inertancia equivalente del modelo y contribuye a modificar su respuesta transitoria.

Los parámetros fueron seleccionados con fines de simulación académica y no corresponden a mediciones fisiológicas directas.

### 4. Representación biológica del sistema

Se elaboró un diagrama mediante BioRender para relacionar la anatomía del sistema respiratorio, los compartimentos pulmonares y las variables eléctricas utilizadas en el modelo.

![Representación fisiológica del sistema respiratorio](BioRender_proyecto.jpeg)

**Figura 1.** Representación de la mecánica respiratoria mediante una analogía eléctrica, incluyendo la comparación entre bronquio sano (control) y EPOC por bronquitis crónica (caso). Elaboración mediante BioRender.

El diagrama identifica la presión de entrada, la inertancia respiratoria, la resistencia al flujo y la distensibilidad de los compartimentos pulmonares. Las condiciones control y caso se representan mediante diferentes parámetros del mismo circuito equivalente.

### 5. Alcance del modelo

El circuito permite estudiar cualitativamente el efecto de la resistencia y la inertancia sobre la dinámica respiratoria, incluyendo las diferencias en amplitud, velocidad de respuesta y recuperación posterior al estímulo.

La representación no incorpora todos los mecanismos fisiopatológicos de la EPOC, como la limitación no lineal del flujo espiratorio, el atrapamiento aéreo complejo, el intercambio gaseoso o la regulación neuromuscular de la ventilación.

Por lo tanto, el modelo se utiliza como una herramienta académica para el análisis de sistemas fisiológicos y no como una representación clínica completa de la enfermedad.

[Volver al contenido](#contenido)

---

<a id="modelo"></a>
## Formulación matemática

### 1. Ecuaciones integro-diferenciales

El modelo eléctrico del sistema respiratorio está formado por una inductancia $L$ conectada en serie con dos ramas paralelas, cada una compuesta por una resistencia y una capacitancia.

Aplicando la ley de corrientes de Kirchhoff en el nodo de bifurcación:

```math
i(t)=i_1(t)+i_2(t)
```

Mediante la ley de voltajes de Kirchhoff, la relación entre la entrada y la salida es:

```math
V_e(t)=L\frac{di(t)}{dt}+V_s(t)
```

Para la primera rama:

```math
V_s(t)=R_1i_1(t)+\frac{1}{C_1}\int_0^t i_1(\tau)\,d\tau
```

Para la segunda rama:

```math
V_s(t)=R_2i_2(t)+\frac{1}{C_2}\int_0^t i_2(\tau)\,d\tau
```

Estas ecuaciones describen la interacción entre la presión impulsora equivalente, la inertancia respiratoria y las propiedades resistivas y capacitivas de los compartimentos pulmonares.

### 2. Obtención de la función de transferencia

Aplicando la transformada de Laplace con condiciones iniciales nulas:

```math
V_e(s)=LsI(s)+V_s(s)
```

Las corrientes correspondientes a ambas ramas se expresan mediante:

```math
I_1(s)=\frac{C_1sV_s(s)}{R_1C_1s+1}
```

```math
I_2(s)=\frac{C_2sV_s(s)}{R_2C_2s+1}
```

Sustituyendo las corrientes en la ecuación de entrada:

```math
V_e(s)=V_s(s)\left[1+
\frac{LC_1s^2}{R_1C_1s+1}+
\frac{LC_2s^2}{R_2C_2s+1}\right]
```

Al desarrollar, agrupar los términos y despejar la relación entre la salida y la entrada se obtiene:

```math
\boxed{
G(s)=\frac{V_s(s)}{V_e(s)}
=
\frac{
R_1R_2C_1C_2s^2+(R_1C_1+R_2C_2)s+1
}{
LC_1C_2(R_1+R_2)s^3+
[L(C_1+C_2)+R_1R_2C_1C_2]s^2+
(R_1C_1+R_2C_2)s+1
}
}
```

Esta función de transferencia corresponde a la representación general del circuito RLC desarrollado para el proyecto.

### 3. Funciones de transferencia del control y del caso

**Condición de referencia (control)**

Se utilizan los parámetros:

- $L=0.1\ \mathrm{H}$
- $R_1=R_2=1\ \Omega$
- $C_1=C_2=0.5\ \mathrm{F}$

Al sustituir estos valores:

```math
\boxed{
G_{\mathrm{control}}(s)=
\frac{0.25s^2+s+1}
{0.05s^3+0.35s^2+s+1}
}
```

**Condición alterada (caso)**

Para representar la EPOC por bronquitis crónica se utilizan:

- $L=1.5\ \mathrm{H}$
- $R_1=R_2=4\ \Omega$
- $C_1=C_2=0.5\ \mathrm{F}$

La función resultante es:

```math
\boxed{
G_{\mathrm{caso}}(s)=
\frac{4s^2+4s+1}
{3s^3+5.5s^2+4s+1}
}
```

Las expresiones obtenidas coinciden con los coeficientes utilizados en el programa de Python y permiten comparar las diferencias dinámicas entre ambas condiciones.

### 4. Representación mediante ecuaciones de estado

Se definen las variables de estado:

```math
x_1(t)=i(t),\qquad
x_2(t)=V_{C_1}(t),\qquad
x_3(t)=V_{C_2}(t)
```

La salida del sistema se expresa como:

```math
V_s(t)=
\frac{
x_1(t)+\frac{x_2(t)}{R_1}+\frac{x_3(t)}{R_2}
}{
\frac{1}{R_1}+\frac{1}{R_2}
}
```

Las ecuaciones diferenciales de primer orden son:

```math
\boxed{
\frac{dx_1(t)}{dt}=
\frac{V_e(t)-V_s(t)}{L}
}
```

```math
\boxed{
\frac{dx_2(t)}{dt}=
\frac{V_s(t)-x_2(t)}{R_1C_1}
}
```

```math
\boxed{
\frac{dx_3(t)}{dt}=
\frac{V_s(t)-x_3(t)}{R_2C_2}
}
```

Esta representación permite construir el modelo mediante bloques de integración en Simulink y comparar su comportamiento con las funciones de transferencia y el circuito equivalente de Simscape Electrical.

[Volver al contenido](#contenido)

---

<a id="analisis"></a>
## Análisis temporal y de estabilidad

### 1. Error en estado estacionario

Para analizar el error en estado estacionario ante una entrada escalón unitario se aplica el teorema del valor final:

```math
e_{ss}=\lim_{s\to0}sE(s)
```

Considerando una entrada escalón unitario y definiendo el error como la diferencia entre la entrada y la salida:

```math
E(s)=\frac{1-G(s)}{s}
```

Por lo tanto:

```math
\boxed{
e_{ss}=1-G(0)
}
```

**Condición de referencia (control)**

```math
G_{\mathrm{control}}(0)=\frac{1}{1}=1
```

```math
\boxed{
e_{ss,\mathrm{control}}=0
}
```

**Condición alterada (caso)**

```math
G_{\mathrm{caso}}(0)=\frac{1}{1}=1
```

```math
\boxed{
e_{ss,\mathrm{caso}}=0
}
```

Ambos modelos presentan ganancia estática unitaria y error estacionario nulo ante un escalón unitario sostenido.

Esto significa que las principales diferencias entre el control y el caso se presentan durante la respuesta transitoria y no en su valor final.

### 2. Polos del sistema

Los polos se calculan a partir de las raíces de los denominadores de las funciones de transferencia.

**Condición de referencia (control)**

```math
0.05s^3+0.35s^2+s+1=0
```

Los polos obtenidos son:

```math
\boxed{
\begin{aligned}
\lambda_1&=-2\\
\lambda_2&=-2.5+j1.9365\\
\lambda_3&=-2.5-j1.9365
\end{aligned}
}
```

**Condición alterada (caso)**

```math
3s^3+5.5s^2+4s+1=0
```

Los polos correspondientes son:

```math
\boxed{
\begin{aligned}
\lambda_1&=-0.5\\
\lambda_2&=-0.6667+j0.4714\\
\lambda_3&=-0.6667-j0.4714
\end{aligned}
}
```

### 3. Estabilidad y comportamiento dinámico

Todos los polos presentan parte real negativa, por lo que ambas condiciones son asintóticamente estables.

Las raíces complejas conjugadas indican la presencia de modos oscilatorios amortiguados. Los polos del caso se encuentran más próximos al eje imaginario, lo que corresponde a una respuesta más lenta y una recuperación prolongada.

| Característica | Control | Caso |
|---|---|---|
| Orden del denominador | Tercero | Tercero |
| Polo real | $-2$ | $-0.5$ |
| Polos complejos | $-2.5\pm j1.9365$ | $-0.6667\pm j0.4714$ |
| Ganancia estática | $1$ | $1$ |
| Error estacionario al escalón | $0$ | $0$ |
| Estabilidad | Estable | Estable |

Debido a que las dos ramas del circuito tienen parámetros simétricos en cada condición, existe una cancelación polo-cero en ambas funciones de transferencia.

En el control:

```math
G_{\mathrm{control}}(s)=
\frac{0.5s+1}{0.1s^2+0.5s+1}
```

En el caso:

```math
G_{\mathrm{caso}}(s)=
\frac{2s+1}{1.5s^2+2s+1}
```

Estas expresiones reducidas describen la misma relación entrada-salida bajo condiciones iniciales nulas. Por ello, aunque la representación física utiliza tres elementos de almacenamiento, la dinámica observable entre $V_e(t)$ y $V_s(t)$ puede representarse mediante una función de transferencia mínima de segundo orden.

### 4. Predicción de la respuesta temporal

Ante un pulso rectangular se espera que el control presente una respuesta rápida, con una recuperación relativamente corta después de finalizar el estímulo.

El caso asociado con EPOC por bronquitis crónica presenta una evolución más gradual y una recuperación prolongada debido al incremento de resistencia e inertancia.

Estas diferencias se observan en las simulaciones de MATLAB/Simulink y Python, y constituyen la base para evaluar el efecto del controlador PID.

[Volver al contenido](#contenido)

---

<a id="senales"></a>
## Señales de entrada y condiciones de simulación

### 1. Selección de la señal de entrada

Se utiliza un **pulso rectangular unitario** para representar un estímulo de presión equivalente aplicado durante un intervalo de tiempo limitado.

La señal está definida mediante:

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
0, & t<1\\
1, & 1\leq t<2\\
0, & t\geq2
\end{cases}
```

La señal tiene una amplitud de $1\ \mathrm{V}$ y una duración de $1\ \mathrm{s}$, iniciando en $t=1\ \mathrm{s}$ y finalizando en $t=2\ \mathrm{s}$.

La selección de esta entrada permite analizar tres etapas: condición inicial, respuesta durante el estímulo y recuperación posterior.

### 2. Condiciones de simulación

| Parámetro | MATLAB/Simulink | Python |
|---|---|---|
| Tiempo inicial | $0\ \mathrm{s}$ | $0\ \mathrm{s}$ |
| Tiempo final | $10\ \mathrm{s}$ | $10\ \mathrm{s}$ |
| Entrada | Pulso rectangular | Pulso rectangular |
| Amplitud | $1\ \mathrm{V}$ | $1\ \mathrm{V}$ |
| Duración del pulso | $1\ \mathrm{s}$ | $1\ \mathrm{s}$ |
| Solver / método | `ode15s` | `forced_response` |
| Paso máximo / muestreo | $10^{-3}\ \mathrm{s}$ | $10^{-3}\ \mathrm{s}$ |

### 3. Configuración en MATLAB

El modelo se ejecuta mediante el cuaderno computacional:

```matlab
clc; clear; close all; warning('off','all')
open_system('sistema')

parameters.StopTime = '10';
parameters.Solver = 'ode15s';
parameters.MaxStep = '1e-3';

x = sim('sistema',parameters);
```

### 4. Configuración en Python

La entrada rectangular se genera mediante:

```python
x0,t0,tend,dt,w,h = 0,0,10,1E-3,7,3.5

N_muestras = round((tend-t0)/dt)+1
t = np.linspace(t0,tend,N_muestras)

u2 = np.zeros(N_muestras)
u2[round(1/dt):round(2/dt)] = 1

u = u2[:,np.newaxis]
```

### 5. Señales de análisis

Las respuestas estudiadas son:

- **Entrada:** $V_e(t)$.
- **Control:** $V_{s,\mathrm{control}}(t)$.
- **Caso:** $V_{s,\mathrm{caso}}(t)$.
- **Sistema con controlador:** $V_{s,\mathrm{PID}}(t)$.

Estas señales se representan conjuntamente para comparar sus amplitudes, tiempos de respuesta, comportamiento oscilatorio y recuperación después del estímulo.

[Volver al contenido](#contenido)

---

<a id="matlab"></a>
## Implementación en MATLAB, Simulink y Simscape

El sistema respiratorio se implementa mediante tres representaciones complementarias que permiten verificar las ecuaciones del modelo y reproducir las respuestas correspondientes al control y al caso.

| Implementación | Descripción | Propósito |
|---|---|---|
| Ecuaciones diferenciales | Bloques de integración y operaciones algebraicas | Representar la dinámica del circuito |
| Funciones de transferencia | Modelos del control y del caso | Analizar y comparar las respuestas temporales |
| Simscape Electrical | Circuitos RLC equivalentes | Reproducir la estructura eléctrica del sistema |

### 1. Implementación matemática

La representación mediante ecuaciones diferenciales se construye a partir de las leyes de Kirchhoff y las relaciones constitutivas de los componentes.

Las ecuaciones utilizadas son:

```math
V_e(t)=L\frac{di(t)}{dt}+V_s(t)
```

```math
i(t)=i_1(t)+i_2(t)
```

```math
V_s(t)=R_1i_1(t)+\frac{1}{C_1}\int_0^t i_1(\tau)\,d\tau
```

```math
V_s(t)=R_2i_2(t)+\frac{1}{C_2}\int_0^t i_2(\tau)\,d\tau
```

Estas expresiones permiten representar el comportamiento de ambos compartimentos respiratorios mediante bloques de Simulink.

### 2. Implementación de funciones de transferencia

Las funciones correspondientes a ambas condiciones son:

**Control:**

```math
G_{\mathrm{control}}(s)=
\frac{0.25s^2+s+1}
{0.05s^3+0.35s^2+s+1}
```

**Caso:**

```math
G_{\mathrm{caso}}(s)=
\frac{4s^2+4s+1}
{3s^3+5.5s^2+4s+1}
```

Los modelos se someten a la misma entrada rectangular para comparar sus respuestas dinámicas.

### 3. Implementación en Simscape Electrical

El circuito equivalente se construye utilizando una fuente de voltaje controlada, una inductancia conectada en serie y dos ramas resistivo-capacitivas conectadas en paralelo.

La salida $V_s(t)$ se obtiene mediante un sensor de voltaje conectado al nodo de bifurcación.

Para la condición control se utilizan resistencias de $1\ \Omega$ y una inductancia de $0.1\ \mathrm{H}$. En el caso, las resistencias aumentan a $4\ \Omega$ y la inductancia a $1.5\ \mathrm{H}$.

Las capacitancias permanecen constantes en $0.5\ \mathrm{F}$.

### 4. Ejecución desde el cuaderno computacional

El modelo de Simulink se ejecuta mediante MATLAB y se recuperan las señales registradas durante la simulación.

| Variable | Descripción |
|---|---|
| `x.t` | Vector temporal |
| `x.Ve` | Señal de entrada |
| `x.Fsx` | Respuesta del control |
| `x.Fsy` | Respuesta del caso |
| `x.PID` | Respuesta con controlador PID |

La representación gráfica se genera mediante:

```matlab
plotsignals(x.t,x.Ve,x.Fsx,x.Fsy,x.PID,'Control y caso');
```

Las figuras se exportan en formato PDF vectorial utilizando:

```matlab
exportgraphics(gcf,[signal,'_matlab.pdf'],'ContentType','vector')
```

El archivo `Control y caso_matlab.pdf` contiene las respuestas comparativas durante el intervalo de $0$ a $10\ \mathrm{s}$.

### 5. Verificación de las representaciones

La comparación de los modelos permite comprobar la relación entre las ecuaciones diferenciales, las funciones de transferencia y los circuitos eléctricos equivalentes.

La condición control presenta una respuesta más rápida, mientras que el caso asociado con EPOC presenta una dinámica más lenta y una recuperación prolongada.

Posteriormente, se incorpora un controlador PID para modificar la respuesta del caso y se reproducen las simulaciones mediante Python para verificar la consistencia de los resultados.

[Volver al contenido](#contenido)

---


<a id="pid"></a>
## Control en lazo cerrado y sintonización PID

### 1. Retroalimentación negativa

Para modificar la respuesta dinámica del modelo correspondiente a EPOC por bronquitis crónica se implementa un **controlador proporcional-integral-derivativo (PID)** con retroalimentación negativa unitaria.

El controlador recibe el error entre la señal de referencia y la salida del caso:

```math
e(t)=r(t)-V_{s,\mathrm{PID}}(t)
```

En esta implementación, la respuesta del control se utiliza como señal de referencia:

```math
r(t)=V_{s,\mathrm{control}}(t)
```

La ley de control PID ideal se expresa como:

```math
u_c(t)=K_Pe(t)+K_I\int_0^t e(\tau)\,d\tau+K_D\frac{de(t)}{dt}
```

En el dominio de Laplace:

```math
K(s)=K_P+\frac{K_I}{s}+K_Ds
```

La función de transferencia del sistema con retroalimentación negativa unitaria es:

```math
\boxed{
T(s)=\frac{K(s)G_{\mathrm{caso}}(s)}
{1+K(s)G_{\mathrm{caso}}(s)}
}
```

En esta implementación, el pulso rectangular se aplica a los modelos del control y del caso en lazo abierto. La respuesta obtenida del control se utiliza como referencia para el sistema con PID, permitiendo evaluar las diferencias dinámicas entre ambas condiciones.

### 2. Sintonización del controlador

La sintonización se realizó mediante **PID Tuner de MATLAB/Simulink**, ajustando las ganancias del controlador para modificar la respuesta transitoria del caso.

Los parámetros obtenidos fueron:

| Parámetro | Valor |
|---|---:|
| Ganancia proporcional $K_P$ | 958.373770 |
| Ganancia integral $K_I$ | 226785.159192 |
| Ganancia derivativa $K_D$ | 0.135853 |

La evidencia de sintonización se encuentra documentada en el archivo `PID.jpeg`, que contiene la configuración del controlador y los indicadores de desempeño obtenidos mediante PID Tuner.

Para la reproducción en Python, estas ganancias se utilizan para calcular los valores de los componentes resistivos y capacitivos del controlador.

### 3. Función de transferencia del PID en Python

Para la reproducción computacional se utilizan las relaciones entre las ganancias del controlador y sus componentes eléctricos:

```math
K_P=\frac{R_r}{R_e},\qquad
K_I=\frac{1}{R_eC_r},\qquad
K_D=R_rC_e
```

Considerando una capacitancia de referencia:

```math
C_r=1\times10^{-6}\ \mathrm{F}
```

Los demás componentes se calculan mediante:

```math
R_e=\frac{1}{C_rK_I},\qquad
R_r=K_PR_e,\qquad
C_e=\frac{K_D}{R_r}
```

Los valores calculados son:

| Componente | Valor |
|---|---:|
| $C_r$ | $1\ \mu\mathrm{F}$ |
| $R_e$ | $4.4095\ \Omega$ |
| $R_r$ | $4225.9104\ \Omega$ |
| $C_e$ | $32.1476\ \mu\mathrm{F}$ |

La función de transferencia utilizada en Python se expresa como:

```math
\boxed{
K(s)=
\frac{
R_eR_rC_eC_rs^2+(R_eC_e+R_rC_r)s+1
}{
R_eC_rs
}
}
```

Al desarrollar y agrupar términos:

```math
K(s)=R_rC_es+
\left(\frac{C_e}{C_r}+\frac{R_r}{R_e}\right)+
\frac{1}{R_eC_rs}
```

Sustituyendo los componentes calculados:

```math
\boxed{
K(s)=0.135853s+990.521399+
\frac{226785.159192}{s}
}
```

La ganancia proporcional efectiva de esta representación es $990.521399$, debido a la contribución adicional del término $C_e/C_r$ en la función de transferencia implementada.

La planta correspondiente al caso está representada por:

```math
G_{\mathrm{caso}}(s)=
\frac{4s^2+4s+1}
{3s^3+5.5s^2+4s+1}
```

El controlador permite aumentar la rapidez de seguimiento de la respuesta de referencia, modificando la dinámica del modelo alterado mediante retroalimentación negativa.

### 4. Interpretación del control

La acción proporcional responde al error instantáneo, la integral acumula el error para mejorar el seguimiento sostenido y la derivativa actúa sobre las variaciones rápidas de la señal.

El diseño permite comparar el comportamiento del caso sin controlador y con controlador, identificando los cambios en el tiempo de respuesta, el sobreimpulso y la recuperación posterior al estímulo.

[Volver al contenido](#contenido)

---

<a id="python"></a>
## Reproducción en Python

La implementación en Python permite reproducir las funciones de transferencia del sistema respiratorio y analizar las respuestas de las condiciones control, caso y caso con controlador PID.

Se utilizan **NumPy, Matplotlib y Python Control Systems Library**, además de las bibliotecas importadas en el programa original.

### 1. Definición de las funciones de transferencia

Los modelos se construyen utilizando los coeficientes obtenidos mediante el análisis matemático:

```python
# Condición control
numControl = [0.25, 1.0, 1.0]
denControl = [0.05, 0.35, 1.0, 1.0]

sysControl = ctrl.tf(numControl, denControl)

# Condición caso
numCaso = [4.0, 4.0, 1.0]
denCaso = [3.0, 5.5, 4.0, 1.0]

sysCaso = ctrl.tf(numCaso, denCaso)
```

Los polos se calculan mediante `np.roots`, mientras que la ganancia estática se obtiene mediante `ctrl.dcgain`.

### 2. Implementación del controlador

El programa calcula los componentes del controlador PID a partir de las ganancias obtenidas durante la sintonización:

```python
# Componentes del Controlador PID
kP,kI,kD = 958.373770,226785.159192,0.135853

Cr = 1E-6
Re = 1/(Cr*kI)
Rr = kP*Re
Ce = kD/Rr
```

Posteriormente, se construye la función de transferencia del controlador a partir de las resistencias y capacitancias calculadas:

```python
numPID = [Re*Rr*Ce*Cr, Re*Ce+Rr*Cr, 1]
denPID = [Re*Cr, 0]

PID = ctrl.tf(numPID,denPID)
```

El sistema en lazo cerrado se obtiene conectando el controlador en serie con la planta del caso y aplicando retroalimentación negativa:

```python
casoPID = ctrl.feedback(
    ctrl.series(PID,sysCaso),
    1,
    sign=-1
)
```

Esta implementación permite representar el controlador mediante sus componentes eléctricos y analizar la respuesta del caso con retroalimentación.

### 3. Simulación de las respuestas

El programa utiliza `forced_response` para obtener las respuestas ante el pulso rectangular.

```python
def openloop(t,sys,entrada):
    _,PAu = ctrl.forced_response(sys,t,entrada,x0)
    return PAu

def closedloop(t,sysPID,entrada):
    _,PIDu = ctrl.forced_response(sysPID,t,entrada,x0)
    return PIDu
```

Las señales se calculan mediante:

```python
Fsx = openloop(t,sysControl,u)
Fsy = openloop(t,sysCaso,u)
PIDu = closedloop(t,casoPID,Fsx)
```

La respuesta del control (`Fsx`) se utiliza como referencia del sistema con PID, mientras que el control y el caso en lazo abierto reciben directamente la entrada rectangular.

La simulación utiliza un intervalo de $0$ a $10\ \mathrm{s}$ y una discretización de $10^{-3}\ \mathrm{s}$.

### 4. Generación de resultados

El programa representa cuatro señales:

| Señal | Variable | Color |
|---|---|---|
| Entrada | `u` | Azul |
| Control | `Fsx` | Rosa |
| Caso | `Fsy` | Verde oscuro |
| Caso con PID | `PIDu` | Verde claro discontinuo |

La figura se exporta mediante:

```python
fg.savefig(
    'Control y caso_python.pdf',
    bbox_inches='tight'
)
```

El archivo generado es `Control y caso_python.pdf`, que permite comparar las respuestas temporales del sistema y verificar los resultados obtenidos mediante MATLAB/Simulink.

[Volver al contenido](#contenido)

---

<a id="laboratorio"></a>
## Implementación eléctrica y verificación del modelo

### 1. Circuito eléctrico equivalente

La implementación del sistema respiratorio se desarrolla mediante un circuito RLC formado por una inductancia en serie con dos ramas resistivo-capacitivas conectadas en paralelo.

Los parámetros empleados para ambas condiciones son:

| Componente | Control | Caso |
|---|---:|---:|
| $L$ | $0.1\ \mathrm{H}$ | $1.5\ \mathrm{H}$ |
| $R_1$ | $1\ \Omega$ | $4\ \Omega$ |
| $R_2$ | $1\ \Omega$ | $4\ \Omega$ |
| $C_1$ | $0.5\ \mathrm{F}$ | $0.5\ \mathrm{F}$ |
| $C_2$ | $0.5\ \mathrm{F}$ | $0.5\ \mathrm{F}$ |

La estructura permite representar dos compartimentos respiratorios y estudiar el efecto de las modificaciones de resistencia e inertancia sobre la dinámica del sistema.

### 2. Implementación en Simscape Electrical

El circuito se construyó mediante los componentes y bloques de Simscape Electrical:

- Fuente de voltaje controlada por $V_e(t)$.
- Inductancia $L$ conectada en serie.
- Resistencia $R_1$ y capacitancia $C_1$ en la primera rama.
- Resistencia $R_2$ y capacitancia $C_2$ en la segunda rama.
- Sensor de voltaje para medir $V_s(t)$.
- Referencia eléctrica y configuración del solver.

La señal de entrada se aplica a ambos modelos, utilizando sus respectivos parámetros para obtener las respuestas correspondientes al control y al caso.

### 3. Integración del controlador

El sistema con controlador PID se implementa mediante un bloque de control conectado a la planta del caso en retroalimentación negativa.

Su funcionamiento se expresa mediante:

```math
e(t)=V_{s,\mathrm{control}}(t)-V_{s,\mathrm{PID}}(t)
```

```math
u_c(t)=K_Pe(t)+K_I\int_0^t e(\tau)\,d\tau+K_D\frac{de(t)}{dt}
```

Para la reproducción en Python, la función de transferencia del controlador se construye mediante los componentes $R_e$, $R_r$, $C_e$ y $C_r$, calculados a partir de las ganancias obtenidas durante la sintonización.

La representación utilizada es:

```math
K(s)=
\frac{
R_eR_rC_eC_rs^2+(R_eC_e+R_rC_r)s+1
}{
R_eC_rs
}
```

La respuesta del control constituye la referencia del sistema en lazo cerrado, permitiendo evaluar el comportamiento de la condición alterada respecto al individuo sano.

La evidencia de los parámetros seleccionados durante la sintonización se conserva en `PID.jpeg`.

### 4. Verificación del comportamiento

La verificación del modelo se realiza mediante la comparación de las respuestas obtenidas a partir de:

- Ecuaciones diferenciales y funciones de transferencia.
- Circuitos equivalentes en Simscape Electrical.
- Simulación en MATLAB/Simulink.
- Reproducción numérica en Python.

La comparación permite analizar las diferencias en amplitud, tiempo de respuesta, amortiguamiento y recuperación posterior al estímulo.

Los resultados constituyen una verificación computacional de la analogía eléctrica. Debido al carácter fenomenológico del modelo, no representan una validación experimental o clínica de la EPOC.

[Volver al contenido](#contenido)

---

<a id="resultados"></a>
## Resultados y verificación cruzada

Las simulaciones permiten comparar las respuestas dinámicas del control y del caso asociado con EPOC por bronquitis crónica, así como evaluar el efecto del controlador PID sobre la planta alterada.

Los resultados se obtienen mediante MATLAB/Simulink y Python utilizando las funciones de transferencia desarrolladas en el análisis matemático.

### 1. Respuestas en lazo abierto

Las funciones de transferencia utilizadas son:

**Control:**

```math
G_{\mathrm{control}}(s)=
\frac{0.25s^2+s+1}
{0.05s^3+0.35s^2+s+1}
```

**Caso:**

```math
G_{\mathrm{caso}}(s)=
\frac{4s^2+4s+1}
{3s^3+5.5s^2+4s+1}
```

Ante el pulso rectangular, el control presenta una respuesta rápida, mientras que el caso muestra una evolución más lenta y una recuperación prolongada.

Estas diferencias se relacionan con el incremento de las resistencias y de la inductancia del modelo alterado.

### 2. Resultados del análisis de estabilidad

Los polos calculados para ambas condiciones son:

| Condición | Polos del denominador | Estabilidad |
|---|---|---|
| Control | $-2$ y $-2.5\pm j1.9365$ | Estable |
| Caso | $-0.5$ y $-0.6667\pm j0.4714$ | Estable |

Todos los polos presentan parte real negativa, por lo que ambos modelos son asintóticamente estables.

Debido a la simetría de las ramas, existe una cancelación polo-cero. En consecuencia, la dinámica observable entrada-salida puede representarse mediante funciones de transferencia mínimas de segundo orden.

Los polos restantes del caso se encuentran más próximos al eje imaginario, indicando una respuesta más lenta que la del control.

### 3. Error en estado estacionario

Las dos condiciones presentan ganancia estática unitaria:

```math
G_{\mathrm{control}}(0)=G_{\mathrm{caso}}(0)=1
```

Por lo tanto, ante una entrada escalón unitario:

```math
\boxed{
e_{ss,\mathrm{control}}=
e_{ss,\mathrm{caso}}=0
}
```

Este resultado corresponde a una entrada escalón sostenida. Para el pulso rectangular utilizado en las simulaciones, ambas respuestas regresan progresivamente al valor basal una vez finalizado el estímulo.

### 4. Respuesta del sistema con PID

La incorporación del controlador PID modifica la dinámica del caso y permite seguir la respuesta del control como señal de referencia.

El error de seguimiento se define mediante:

```math
e(t)=V_{s,\mathrm{control}}(t)-V_{s,\mathrm{PID}}(t)
```

El controlador se obtiene a partir de las ganancias sintonizadas y de los componentes resistivos y capacitivos calculados en Python.

En la simulación de MATLAB se observa una respuesta controlada más rápida que la del caso en lazo abierto, acompañada de un sobreimpulso durante el inicio del estímulo.

Después de finalizar el pulso, la respuesta del sistema controlado presenta un transitorio amortiguado antes de regresar al nivel basal.

El controlador modifica el tiempo de respuesta y permite comparar la señal tratada con la respuesta del individuo sano, aunque pueden presentarse diferencias transitorias durante los cambios abruptos del estímulo.

### 5. Resultados de MATLAB y Python

Los resultados del proyecto se documentan mediante los archivos:

| Plataforma | Archivo | Contenido |
|---|---|---|
| MATLAB/Simulink | `Control y caso_matlab.pdf` | Entrada, control, caso y sistema con PID |
| Python | `Control y caso_python.pdf` | Reproducción de las respuestas mediante funciones de transferencia y PID calculado con componentes eléctricos |

Ambas implementaciones permiten observar las diferencias entre las condiciones y evaluar la influencia del controlador sobre el comportamiento transitorio.

### 6. Verificación cruzada

| Característica | MATLAB/Simulink | Python |
|---|---|---|
| Entrada | Pulso rectangular | Pulso rectangular |
| Intervalo | $0$ a $10\ \mathrm{s}$ | $0$ a $10\ \mathrm{s}$ |
| Modelo de control | Misma función de transferencia | Misma función de transferencia |
| Modelo del caso | Misma función de transferencia | Misma función de transferencia |
| Controlador | PID sintonizado en Simulink | PID calculado mediante componentes eléctricos |
| Referencia de seguimiento | Respuesta del control | Respuesta del control |
| Resultado | Figura PDF vectorial | Figura PDF |

Las respuestas en lazo abierto se fundamentan en los mismos modelos matemáticos. Para obtener una comparación cuantitativa exacta de las respuestas en lazo cerrado es necesario considerar las ganancias efectivas y la estructura del controlador utilizada en cada plataforma.

### 7. Discusión de resultados

Los resultados muestran que el incremento de la resistencia y la inertancia modifica la dinámica del modelo respiratorio sin alterar su ganancia estática.

La condición asociada con EPOC presenta una respuesta más lenta y una recuperación prolongada, mientras que el controlador PID permite aumentar la rapidez de seguimiento respecto a la respuesta de referencia del individuo sano.

La implementación del controlador mediante componentes resistivos y capacitivos permite relacionar las ganancias obtenidas durante la sintonización con una función de transferencia utilizada en la simulación numérica.

La comparación entre las funciones de transferencia, las simulaciones de MATLAB y la reproducción en Python permite verificar la consistencia general del modelo y analizar sus características dinámicas.

El proyecto constituye una representación académica simplificada de la mecánica respiratoria y no debe interpretarse como un modelo clínico validado ni como una intervención terapéutica para pacientes con EPOC.

[Volver al contenido](#contenido)

---


<a id="flujo"></a>
## Flujo de trabajo

El proyecto se desarrolló mediante cinco etapas que integran la interpretación fisiológica, el modelado matemático, la simulación computacional, el diseño del controlador y la documentación de resultados.

```mermaid
flowchart TD
    A["Sistema respiratorio y EPOC por bronquitis crónica"]
    B["Analogía eléctrica RLC"]
    C["Parámetros del control y del caso"]
    D["Leyes de Kirchhoff"]
    E["Ecuaciones integro-diferenciales"]
    F["Funciones de transferencia"]
    G["Polos, estabilidad y error estacionario"]
    H["Simulación en MATLAB y Simulink"]
    I["Circuito en Simscape Electrical"]
    J["Reproducción en Python"]
    K["Comparación de respuestas"]
    L["Diseño y sintonización PID"]
    M["Simulación en lazo cerrado"]
    N["Verificación cruzada"]
    O["Análisis matemático, bitácora y ensayo gráfico"]
    P["Documentación final en GitHub"]

    A --> B --> C --> D --> E --> F --> G
    G --> H
    G --> I
    G --> J
    H --> K
    I --> K
    J --> K
    K --> L --> M --> N --> O --> P
```

El flujo de trabajo representa la secuencia de modelado y análisis del sistema respiratorio, desde la interpretación fisiológica hasta la verificación de los resultados y la documentación del proyecto.

[Volver al contenido](#contenido)

---


<a id="actividades"></a>
## Actividades del estudiante

El desarrollo del proyecto final comprende cuatro etapas principales, desde la investigación fisiológica hasta la integración de las evidencias y la documentación académica.

### Etapa 1. Investigación y modelado fisiológico

- [x] Seleccionar el sistema respiratorio y la EPOC por bronquitis crónica como caso de estudio.
- [x] Investigar las propiedades mecánicas de la ventilación pulmonar.
- [x] Identificar las alteraciones respiratorias asociadas con la bronquitis crónica obstructiva.
- [x] Establecer la analogía entre presión, flujo aéreo, resistencia, distensibilidad e inertancia.
- [x] Diseñar el circuito eléctrico equivalente de tercer orden.
- [x] Definir los parámetros correspondientes al control y al caso.
- [x] Justificar la selección del pulso rectangular como señal de entrada.
- [x] Elaborar la representación fisiológica mediante BioRender.

### Etapa 2. Formulación y análisis matemático

- [x] Aplicar las leyes de Kirchhoff al circuito equivalente.
- [x] Formular las ecuaciones integro-diferenciales.
- [x] Obtener la función de transferencia general mediante la transformada de Laplace.
- [x] Determinar las funciones de transferencia del control y del caso.
- [x] Calcular los polos y analizar la estabilidad de los sistemas.
- [x] Determinar el error en estado estacionario ante una entrada escalón unitario.
- [x] Analizar las diferencias de respuesta transitoria entre ambas condiciones.
- [x] Integrar el desarrollo de las ecuaciones y cálculos en el documento de análisis matemático.

### Etapa 3. Simulación y diseño del controlador

- [x] Implementar las funciones de transferencia mediante Simulink.
- [x] Construir el circuito equivalente mediante Simscape Electrical.
- [x] Aplicar una entrada rectangular unitaria.
- [x] Comparar las respuestas del control y del caso en lazo abierto.
- [x] Implementar el controlador PID con retroalimentación negativa.
- [x] Sintonizar las ganancias mediante PID Tuner.
- [x] Analizar el comportamiento de la planta en lazo cerrado.
- [x] Ejecutar el cuaderno computacional de MATLAB.
- [x] Reproducir las simulaciones mediante Python.
- [x] Exportar los resultados gráficos en formato PDF.
- [x] Comparar las respuestas obtenidas en ambas plataformas.

### Etapa 4. Integración y documentación

- [x] Elaborar la bitácora del proyecto.
- [x] Incorporar el análisis matemático.
- [x] Elaborar el ensayo gráfico.
- [x] Documentar los resultados de MATLAB/Simulink y Python.
- [x] Conservar la evidencia de sintonización del controlador en `PID.jpeg`.
- [x] Integrar la representación fisiológica de BioRender.
- [x] Organizar los archivos computacionales y documentos del proyecto.
- [x] Elaborar el README con el procedimiento, las ecuaciones y los resultados.
- [x] Documentar el trabajo colaborativo de las tres integrantes.

[Volver al contenido](#contenido)

---

<a id="estructura"></a>
## Estructura del repositorio

El repositorio contiene los archivos correspondientes al modelado matemático, la simulación computacional, la sintonización del controlador y la documentación académica del proyecto final.

```text
.
├── README.md
├── LICENSE
├── sistema.slx
├── Arredondo23212179_Gamez23212193_Soriano23212231.py
├── Arrendondo23212179_Gamez23212193_Soriano23212231.mlx
├── Arrendondo23212179_Gamez23212193_Soriano23212231.pdf
├── Control y caso_matlab.pdf
├── Control y caso_python.pdf
├── BioRender_proyecto.jpeg
├── PID.jpeg
├── Análisis.pdf
├── Proyecto 00 Bitacora.pdf
└── Ensayo grafico.pdf
```

### Descripción de los archivos

| Archivo | Contenido |
|---|---|
| `README.md` | Documentación general del proyecto |
| `LICENSE` | Licencia del repositorio |
| `sistema.slx` | Modelo desarrollado en Simulink y Simscape Electrical |
| `Arredondo23212179_Gamez23212193_Soriano23212231.py` | Código de simulación y control en Python |
| `Arrendondo23212179_Gamez23212193_Soriano23212231.mlx` | Cuaderno computacional de MATLAB |
| `Arrendondo23212179_Gamez23212193_Soriano23212231.pdf` | Exportación del cuaderno de MATLAB |
| `Control y caso_matlab.pdf` | Respuestas obtenidas mediante MATLAB |
| `Control y caso_python.pdf` | Respuestas obtenidas mediante Python |
| `BioRender_proyecto.jpeg` | Representación fisiológica del sistema respiratorio |
| `PID.jpeg` | Evidencia de sintonización del controlador |
| `Análisis.pdf` | Desarrollo y análisis matemático |
| `Proyecto 00 Bitacora.pdf` | Registro del desarrollo del proyecto |
| `Ensayo grafico.pdf` | Ensayo gráfico del proyecto final |

Los archivos computacionales permiten reproducir las funciones de transferencia y las simulaciones desarrolladas. Los documentos complementarios integran el procedimiento matemático, las decisiones de modelado y la interpretación de los resultados.

La representación fisiológica se muestra directamente en la sección 4 del README, mientras que la evidencia de sintonización del PID se conserva como archivo independiente.

[Volver al contenido](#contenido)

---

<a id="requisitos"></a>
## Requisitos

### Software

- **MATLAB:** ejecución del cuaderno computacional y análisis numérico.
- **Simulink:** implementación de funciones de transferencia y control retroalimentado.
- **Simscape Electrical:** construcción del circuito eléctrico equivalente.
- **PID Tuner:** sintonización de las ganancias del controlador.
- **Python:** reproducción numérica de las simulaciones.
- **NumPy:** operaciones matemáticas y cálculo de raíces.
- **Matplotlib:** visualización y exportación de figuras.
- **Python Control Systems Library:** funciones de transferencia, simulaciones y retroalimentación.
- **SciPy y pandas:** bibliotecas importadas en el programa.
- **BioRender:** elaboración de la representación fisiológica.
- **Git y GitHub:** organización y documentación del proyecto.

### Configuración de la simulación

| Parámetro | Valor |
|---|---|
| Intervalo de simulación | $0$ a $10\ \mathrm{s}$ |
| Entrada | Pulso rectangular unitario |
| Inicio del pulso | $1\ \mathrm{s}$ |
| Final del pulso | $2\ \mathrm{s}$ |
| Amplitud | $1\ \mathrm{V}$ |
| Solver de MATLAB | `ode15s` |
| Paso máximo de MATLAB | $10^{-3}\ \mathrm{s}$ |
| Discretización de Python | $10^{-3}\ \mathrm{s}$ |

Los parámetros eléctricos y las funciones de transferencia de ambas condiciones se especifican en las secciones 4 y 5. Para reproducir los resultados deben conservarse las condiciones iniciales, los valores de los componentes y la señal de entrada utilizada.

[Volver al contenido](#contenido)

---

<a id="reproducibilidad"></a>
## Reproducibilidad y entregables

### Secuencia de reproducción

1. Consultar la descripción fisiológica del sistema respiratorio y las alteraciones relacionadas con EPOC por bronquitis crónica.
2. Identificar la correspondencia entre las variables respiratorias y los componentes eléctricos.
3. Construir el circuito equivalente con una inductancia y dos ramas resistivo-capacitivas.
4. Definir los parámetros del control y del caso.
5. Aplicar las leyes de Kirchhoff para obtener las ecuaciones integro-diferenciales.
6. Utilizar la transformada de Laplace para obtener la función de transferencia.
7. Calcular los polos, la estabilidad y el error en estado estacionario.
8. Implementar los modelos mediante MATLAB/Simulink y Simscape Electrical.
9. Aplicar el pulso rectangular unitario y comparar las respuestas en lazo abierto.
10. Incorporar el controlador PID y sintonizar sus ganancias mediante PID Tuner.
11. Ejecutar el cuaderno de MATLAB y exportar las figuras.
12. Reproducir las simulaciones y el controlador en Python.
13. Comparar las respuestas computacionales y analizar las diferencias.
14. Integrar el desarrollo matemático y la bitácora del proyecto.
15. Elaborar el ensayo gráfico y organizar las evidencias.
16. Documentar el procedimiento y los resultados en el repositorio de GitHub.

### Entregables del proyecto

| Entregable | Evidencia |
|---|---|
| Investigación fisiológica | Descripción del sistema respiratorio y EPOC por bronquitis crónica |
| Analogía eléctrica | Correspondencia entre las variables fisiológicas y los componentes del circuito |
| Circuito equivalente | Modelo RLC de tercer orden |
| Análisis matemático | `Análisis.pdf` |
| Bitácora | `Proyecto 00 Bitacora.pdf` |
| Ensayo gráfico | `Ensayo grafico.pdf` |
| Funciones de transferencia | Modelos del control y del caso |
| Análisis de estabilidad | Polos, estabilidad y error estacionario |
| Simulink y Simscape | `sistema.slx` |
| Sintonización PID | Ganancias del controlador y evidencia `PID.jpeg` |
| MATLAB | Cuaderno `.mlx`, exportación `.pdf` y figura comparativa |
| Python | Código `.py` y figura comparativa en PDF |
| BioRender | `BioRender_proyecto.jpeg` |
| Verificación cruzada | Comparación de los resultados de MATLAB y Python |
| Documentación | `README.md` y licencia del repositorio |

### Criterios de reproducibilidad

La reproducción del proyecto requiere conservar las funciones de transferencia, los parámetros eléctricos, las condiciones iniciales y las características del pulso rectangular utilizado.

Los resultados de MATLAB/Simulink y Python se comparan mediante las amplitudes, tiempos de respuesta, comportamiento transitorio y recuperación posterior al estímulo.

Para comparar cuantitativamente los sistemas con controlador es necesario considerar la diferencia entre el coeficiente de filtrado derivativo utilizado en Python y el mostrado por PID Tuner.

El análisis matemático, la bitácora y el ensayo gráfico complementan la documentación del proyecto y permiten consultar los fundamentos, el desarrollo y la interpretación de los resultados.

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

[Volver al contenido](#contenido)

---

## Uso académico

Este repositorio documenta el **proyecto final de Modelado y Control del Sistema Respiratorio: EPOC por Bronquitis Crónica**, desarrollado para la asignatura Modelado de Sistemas Fisiológicos del programa de Ingeniería Biomédica.

Su finalidad es integrar los conocimientos de fisiología respiratoria, circuitos eléctricos, ecuaciones diferenciales, funciones de transferencia, análisis de estabilidad, simulación computacional y diseño de controladores clásicos.

La comparación entre las condiciones control y caso permite analizar cómo las modificaciones en la resistencia al flujo aéreo y la inertancia respiratoria influyen sobre la respuesta dinámica del sistema. La incorporación del controlador PID permite estudiar el efecto de la retroalimentación negativa sobre la respuesta del modelo alterado.

Los resultados tienen propósitos exclusivamente académicos. La representación eléctrica constituye una aproximación fenomenológica simplificada y no debe interpretarse como un modelo clínico validado ni como una estrategia terapéutica para pacientes con EPOC.
