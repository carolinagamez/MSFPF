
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

**Nicole Arredondo Arévalo**  
Número de control: 23212179  
Correo institucional: l23212179@tectijuana.edu.mx

**Carolina Gamez Flores**  
Número de control: 23212193  
Correo institucional: l23212193@tectijuana.edu.mx

**Judith Valeria Soriano Angeles**  
Número de control: 23212231  
Correo institucional: l23212231@tectijuana.edu.mx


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
