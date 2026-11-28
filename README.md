[![Open in MATLAB Online](https://www.mathworks.com/images/responsive/global/open-in-matlab-online.svg)](https://matlab.mathworks.com/open/github/v1?repo=Marcosnrj/MSF-Proyecto-final)

# Proyecto final — Modelado y control del sistema nervioso y sensorial aplicado al sistema auditivo

Repositorio académico del proyecto final de la asignatura **Modelado de Sistemas Fisiológicos**, del programa de **Ingeniería Biomédica** del Tecnológico Nacional de México, Instituto Tecnológico de Tijuana. El proyecto desarrolla un modelo electroacústico simplificado del oído externo y medio para comparar la transmisión hacia la entrada coclear en dos escenarios: un oído sano (**control**) y un escenario de **otitis media crónica (caso)**. A partir de un circuito RLC de tercer orden se obtiene la función de transferencia, se analiza su estabilidad y se evalúa un controlador PID que busca que la salida del caso siga la respuesta del control.

**Docente:** Dr. Paul Antonio Valle Trujillo  
**Correo:** paul.valle@tectijuana.edu.mx  
**Departamento:** Ingeniería Eléctrica y Electrónica  
**Institución:** Tecnológico Nacional de México / Instituto Tecnológico de Tijuana  
**Programa:** Ingeniería Biomédica  
**Asignatura:** Modelado de Sistemas Fisiológicos  
**Sede:** Blvd. Alberto Limón Padilla s/n, C. P. 22454, Tijuana, Baja California, México.

### Integrantes

| Nombre | Número de control | Correo institucional |
|---|---:|---|
| Bautista Paz Jesus Geovanny | 23212181 | 23212181@tectijuana.edu.mx |
| Gonzalez Holguin Martin Alonso | 23212198 | 23212198@tectijuana.edu.mx |
| Naranjo Rivera Marcos Ancelmo | 23212218 | 23212218@tectijuana.edu.mx |

**Repositorio de la asignatura:** [Modelado de Sistemas Fisiológicos — Ingeniería Biomédica](https://github.com/DrPaulValle/MSF-IBF1020).

---

<a id="contenido"></a>
## Contenido

1. [Resumen](#resumen)
2. [Competencia y objetivos](#objetivos)
3. [Sistema fisiológico y alteración estudiada](#sistema)
4. [Diagrama fisiológico](#diagrama)
5. [Circuito eléctrico y analogía electroacústica](#analogia)
6. [Parámetros de control y caso](#parametros)
7. [Señal de entrada y condiciones de simulación](#entrada)
8. [Modelo de ecuaciones integro-diferenciales](#ecuaciones)
9. [Función de transferencia](#transferencia)
10. [Estabilidad y error en estado estacionario](#estabilidad)
11. [Implementación en MATLAB y Simulink](#simulink)
12. [Resultados en lazo abierto](#lazo-abierto)
13. [Diseño y sintonización del controlador PID](#pid)
14. [Resultados en lazo cerrado](#lazo-cerrado)
15. [Reproducción en Python](#python)
16. [Comparación y discusión de resultados](#discusion)
17. [Limitaciones del modelo](#limitaciones)
18. [Flujo de trabajo](#flujo)
19. [Estructura del repositorio](#estructura)
20. [Reproducibilidad](#reproducibilidad)
21. [Declaración de uso de LLM](#llm)
22. [Conclusiones](#conclusiones)
23. [Referencias](#referencias)

---

<a id="resumen"></a>
## 1. Resumen

El proyecto representa de manera concentrada la transmisión acústica a través del conducto auditivo externo y del oído medio hasta una salida asociada con la interfaz de entrada coclear. Para ello se propuso una red eléctrica pasiva de tercer orden formada por tres capacitores, dos resistencias y un inductor. La analogía electroacústica utiliza voltaje para representar presión acústica y corriente para representar flujo volumétrico.

Se compararon dos conjuntos de parámetros, manteniendo la misma topología: el control, asociado con un oído sano, y el caso, asociado con otitis media crónica. En la implementación final se modificó únicamente la capacitancia de entrada `Cd`: 342 nF para el control y 85.5 nF para el caso. Se aplicó un escalón unitario de 1 V para estudiar la respuesta transitoria y el valor final de ambas condiciones.

El circuito se formuló mediante ecuaciones integro-diferenciales y transformada de Laplace. La función de transferencia resultante es de tercer orden. Sus polos son reales y negativos para ambos escenarios, por lo que los dos modelos en lazo abierto son estables. La respuesta del control alcanza aproximadamente 0.5 V, mientras que la del caso alcanza 0.2 V. Posteriormente se sintonizó un controlador PID en MATLAB/Simulink para utilizar la salida del control como referencia y reducir la diferencia entre la salida del caso y la respuesta sana.

**Palabras clave:** sistema auditivo; oído medio; otitis media crónica; analogía electroacústica; circuito RLC; función de transferencia; estabilidad; controlador PID; MATLAB; Simulink; Python.

[Volver al contenido](#contenido)

---

<a id="objetivos"></a>
## 2. Competencia y objetivos

### Competencia a desarrollar

Modelar un proceso fisiológico mediante una analogía eléctrica, formular su representación matemática, analizar su comportamiento dinámico y aplicar herramientas de control clásico para comparar un escenario de referencia con otro que representa una alteración fisiológica.

### Objetivo general

Desarrollar y simular un modelo electroacústico de tercer orden del sistema auditivo para comparar la respuesta de un oído sano con la de un escenario de otitis media crónica y evaluar un controlador PID que reduzca la diferencia entre ambas salidas.

### Objetivos específicos

- Describir el funcionamiento del oído externo, medio e interno y delimitar la región representada por el circuito.
- Relacionar resistencias, capacitancias e inductancias con propiedades acústicas y biomecánicas del sistema auditivo.
- Definir los parámetros correspondientes a los escenarios de control y caso.
- Formular las ecuaciones integro-diferenciales y obtener la función de transferencia de tercer orden.
- Calcular los polos, comprobar la estabilidad y determinar el error en estado estacionario ante un escalón unitario.
- Implementar el modelo mediante ecuaciones integro-diferenciales, función de transferencia y circuito eléctrico en Simulink.
- Sintonizar un controlador PID y evaluar el seguimiento de la salida del control por parte del caso.
- Comparar las respuestas obtenidas en MATLAB/Simulink y Python, y discutir el significado y las limitaciones fisiológicas del modelo.

[Volver al contenido](#contenido)

---

<a id="sistema"></a>
## 3. Sistema fisiológico y alteración estudiada

### 3.1 Funcionamiento del sistema auditivo

El sistema auditivo periférico transforma las variaciones de presión sonora del entorno en señales que finalmente son codificadas por el sistema nervioso. El sonido es captado por el pabellón auricular y se desplaza por el conducto auditivo externo (CAE), haciendo vibrar la membrana timpánica (MT). En el oído medio, el martillo, el yunque y el estribo transmiten el movimiento hacia la ventana oval y la cóclea. La vibración de las estructuras cocleares permite activar las células ciliadas y desencadenar la señalización neural a través del nervio vestibulococlear.

El modelo de este proyecto se concentra en el acoplamiento mecánico-acústico del conducto auditivo externo, la membrana timpánica, la cadena osicular y la interfaz de entrada coclear. No modela de forma directa la transducción de las células ciliadas ni el procesamiento neural posterior.

### 3.2 Otitis media crónica

La otitis media crónica es una alteración inflamatoria persistente del oído medio que puede asociarse con derrame, cambios en la membrana timpánica y alteraciones de la cadena osicular. Estas condiciones modifican la impedancia acústica y pueden disminuir la eficiencia de transmisión del sonido, produciendo pérdida auditiva de tipo conductivo [2, 3].

En el esquema fisiológico del proyecto se representan, de forma conceptual, una mayor resistencia acústica en el conducto auditivo externo, una mayor inertancia asociada con rigidez o fijación osicular y una menor compliancia timpánica. Sin embargo, en el conjunto numérico final se varía únicamente `Cd`; `Re`, `Ra`, `La`, `Ct` y `Cm` se mantienen iguales en ambos escenarios. Esta simplificación se conserva para que la comparación corresponda con los modelos implementados.

[Volver al contenido](#contenido)

---

<a id="diagrama"></a>
## 4. Diagrama fisiológico

El diagrama compara el oído sano con el escenario de otitis media crónica e identifica las estructuras asociadas con los elementos del circuito. La entrada `Ve(t)` representa la excitación acústica y `Vs(t)` la respuesta equivalente medida en la salida del modelo.

![Diagrama fisiológico del oído sano y del caso de otitis media crónica](ProyectoFinal_diagramafisiologico.jpeg)

La ilustración permite asociar el conducto auditivo externo con la resistencia acústica, la membrana timpánica y la cavidad timpánica con compliancias, y la cadena osicular con la inertancia del modelo. Las correspondencias son aproximaciones didácticas y no una representación anatómica completa.

[Volver al contenido](#contenido)

---

<a id="analogia"></a>
## 5. Circuito eléctrico y analogía electroacústica

Se utiliza una analogía de impedancia electroacústica:

| Variable acústica | Variable eléctrica equivalente |
|---|---|
| Presión acústica `P` | Voltaje `V` |
| Flujo volumétrico `U` | Corriente `I` |
| Resistencia acústica | Resistencia `R` |
| Compliancia acústica | Capacitancia `C` |
| Inertancia acústica | Inductancia `L` |

La red está formada por una rama de entrada con `Cd` y `Re` en serie. En el nodo intermedio, `Ct` se conecta a referencia. Después se conectan en serie `Ra` y `La`, y en el nodo de salida `Cm` se conecta a referencia. La fuente aplica `Ve(t)` y la salida se mide como `Vs(t)`.

[Consultar el circuito eléctrico equivalente en la bitácora del proyecto (página 1)](<Proyecto 00 Bitacora.pdf>).

### Correspondencia de los componentes

| Componente | Función eléctrica | Interpretación fisiológica propuesta |
|---|---|---|
| `Cd` | Capacitor en serie en la rama de entrada | Compliancia efectiva de la membrana timpánica; en esta topología funciona como elemento de acoplamiento capacitivo. |
| `Re` | Resistencia serie inicial | Pérdidas viscosas del aire en el conducto auditivo externo y disipación viscoelástica inicial de la membrana timpánica. |
| `Ct` | Capacitor en derivación en el nodo intermedio | Compliancia asociada con la compresibilidad del volumen de aire de la caja timpánica. |
| `Ra` | Resistencia serie intermedia | Amortiguamiento viscoso relacionado con ligamentos, articulaciones osiculares y tejidos blandos del oído medio. |
| `La` | Inductor serie | Inertancia o masa efectiva de la cadena osicular (martillo, yunque y estribo). |
| `Cm` | Capacitor en derivación en el nodo de salida | Compliancia equivalente asociada con la interfaz de las ventanas cocleares y el ligamento anular del estribo. Es una simplificación de la carga coclear. |

Las unidades de los componentes son unidades eléctricas equivalentes. No deben interpretarse directamente como mediciones fisiológicas de resistencia acústica, compliancia o masa anatómica. La analogía se utiliza para reproducir cualitativamente relaciones dinámicas entre entrada y salida [1, 5].

[Volver al contenido](#contenido)

---

<a id="parametros"></a>
## 6. Parámetros de control y caso

La topología se mantiene constante y la diferencia numérica entre escenarios se establece mediante `Cd`. Los valores finales utilizados en la primera tabla corregida de la bitácora y en los programas computacionales son:

| Componente | Control (oído sano) | Caso (otitis media crónica) |
|---|---:|---:|
| `Cd` | 342 nF | 85.5 nF |
| `Ct` | 52 nF | 52 nF |
| `Cm` | 290 nF | 290 nF |
| `La` | 127.6 mH | 127.6 mH |
| `Ra` | 60 kΩ | 60 kΩ |
| `Re` | 60 kΩ | 60 kΩ |

El caso utiliza una capacitancia `Cd` cuatro veces menor que el control. Dentro de la interpretación adoptada, esto representa una disminución de la compliancia efectiva asociada con la membrana timpánica. Los demás parámetros se conservan para aislar el efecto de esta variación sobre la respuesta del circuito.

Los valores fueron seleccionados de forma heurística para generar escenarios comparables en la simulación. No representan mediciones clínicas individuales ni parámetros universales de un oído sano o con otitis media crónica.

[Volver al contenido](#contenido)

---

<a id="entrada"></a>
## 7. Señal de entrada y condiciones de simulación

Se seleccionó un **escalón unitario** porque permite observar de manera directa el transitorio, el valor final y la diferencia entre las respuestas de control y caso. Fisiológicamente se interpreta como un cambio súbito e idealizado de la presión acústica incidente sobre la membrana timpánica. La amplitud de 1 V es una escala normalizada del circuito y no una presión sonora expresada en pascales.

La señal utilizada es:

$$
V_e(t)=u(t)=\begin{cases}
0\ \mathrm{V}, & t<0,\\
1\ \mathrm{V}, & t\geq 0.
\end{cases}
$$

### Condiciones de simulación

| Configuración | Valor |
|---|---|
| Entrada | Escalón unitario de 0 a 1 V |
| Tiempo inicial | 0 s |
| Tiempo final | 0.15 s |
| Condiciones iniciales | Cero en capacitores e inductor |
| Solver de MATLAB/Simulink | `ode15s` |
| Paso máximo configurado en el Live Script | `1e-3` s |
| Paso temporal en Python | `1e-3` s |
| Número de muestras en Python | 151 |

La comparación entre escenarios se realiza con la misma entrada, intervalo temporal y parámetros de simulación para mantener las condiciones equivalentes.

[Volver al contenido](#contenido)

---

<a id="ecuaciones"></a>
## 8. Modelo de ecuaciones integro-diferenciales

Se definen `i1(t)` e `i2(t)` como las corrientes de malla de la primera y segunda sección del circuito, respectivamente. La corriente que atraviesa el capacitor `Ct` corresponde a la diferencia `i1(t) - i2(t)`. Con condiciones iniciales nulas, las relaciones de voltaje de las mallas y del capacitor de salida son:

$$
V_e(t)=\frac{1}{C_d}\int_0^t i_1(\tau)\,d\tau +R_e i_1(t)
+\frac{1}{C_t}\int_0^t[i_1(\tau)-i_2(\tau)]\,d\tau.
$$

$$
\frac{1}{C_t}\int_0^t[i_1(\tau)-i_2(\tau)]\,d\tau
=R_a i_2(t)+L_a\frac{di_2(t)}{dt}
+\frac{1}{C_m}\int_0^t i_2(\tau)\,d\tau.
$$

$$
V_s(t)=\frac{1}{C_m}\int_0^t i_2(\tau)\,d\tau.
$$

### Transformada de Laplace

Aplicando la transformada de Laplace con condiciones iniciales nulas:

$$
V_e(s)=\frac{I_1(s)}{C_ds}+R_eI_1(s)
+\frac{I_1(s)-I_2(s)}{C_ts},
$$

$$
\frac{I_1(s)-I_2(s)}{C_ts}
=\left(R_a+L_as+\frac{1}{C_ms}\right)I_2(s),
$$

$$
V_s(s)=\frac{I_2(s)}{C_ms}.
$$

Estas expresiones constituyen la base para despejar la relación entrada-salida. El procedimiento algebraico completo se conserva en el archivo [análisis matemático](ProyectoFinal_analisismatematico.pdf).

[Volver al contenido](#contenido)

---

<a id="transferencia"></a>
## 9. Función de transferencia

La relación entre la salida y la entrada se define como:

$$
G(s)=\frac{V_s(s)}{V_e(s)}.
$$

Al combinar las ecuaciones de malla y agrupar términos, se obtiene una función de transferencia de tercer orden:

$$
\boxed{G(s)=\frac{C_d}{b_3s^3+b_2s^2+b_1s+b_0}}
$$

con:

$$
b_3=R_eL_aC_dC_tC_m,
$$

$$
b_2=L_aC_m(C_d+C_t)+R_eR_aC_dC_tC_m,
$$

$$
b_1=R_eC_d(C_t+C_m)+R_aC_m(C_d+C_t),
$$

$$
b_0=C_d+C_t+C_m.
$$

### Funciones de transferencia de los escenarios

Para el control (`Cd = 342 nF`):

$$
G_{control}(s)=
\frac{3.42\times10^{-7}}
{3.948474816\times10^{-17}s^3
+1.8581075576\times10^{-11}s^2
+1.387344\times10^{-8}s
+6.84\times10^{-7}}.
$$

Para el caso (`Cd = 85.5 nF`):

$$
G_{caso}(s)=
\frac{8.55\times10^{-8}}
{9.87118704\times10^{-18}s^3
+4.64671205\times10^{-12}s^2
+4.14696\times10^{-9}s
+4.275\times10^{-7}}.
$$

Ambas funciones conservan la misma estructura de tercer orden. La diferencia entre sus coeficientes se debe al cambio de `Cd`.

[Volver al contenido](#contenido)

---

<a id="estabilidad"></a>
## 10. Estabilidad y error en estado estacionario

### 10.1 Ganancia estática y error ante escalón unitario

Para un escalón unitario, la ganancia estática determina el valor final de la salida:

$$
G(0)=\lim_{s\to0}G(s)=\frac{C_d}{C_d+C_t+C_m}.
$$

El error respecto a la entrada de 1 V es:

$$
e_{ss}=1-G(0).
$$

| Escenario | `G(0)` | Salida final `Vs(∞)` | Error estacionario ante 1 V |
|---|---:|---:|---:|
| Control | 0.50 | 0.50 V | 0.50 V |
| Caso | 0.20 | 0.20 V | 0.80 V |

El resultado indica que, bajo los parámetros establecidos, el circuito del control transfiere una fracción mayor de la entrada a la salida que el circuito del caso.

### 10.2 Polos y estabilidad

Los polos obtenidos a partir de las funciones de transferencia son:

| Escenario | Polo 1 (s⁻¹) | Polo 2 (s⁻¹) | Polo 3 (s⁻¹) | Evaluación |
|---|---:|---:|---:|---|
| Control | −53.0753 | −694.6781 | −469840.9281 | Estable |
| Caso | −118.9333 | −775.0189 | −469840.9281 | Estable |

Los seis polos son reales y negativos. Por lo tanto, las respuestas en lazo abierto son asintóticamente estables y no presentan oscilaciones sostenidas. Las diferencias en la ubicación de los polos modifican la velocidad de evolución de las respuestas.

[Volver al contenido](#contenido)

---

<a id="simulink"></a>
## 11. Implementación en MATLAB y Simulink

El modelo `SistemaProyectoFinal.slx` contiene subsistemas separados para **Control** y **Caso**. En cada escenario se incorporan tres representaciones del sistema:

| Representación | Identificación en el modelo | Función |
|---|---|---|
| Circuito eléctrico | `CE` | Representación de la red de componentes en Simscape Electrical. |
| Ecuaciones integro-diferenciales | `EID` | Implementación mediante integradores, derivadores, ganancias y sumadores. |
| Función de transferencia | `FT` | Implementación de la relación entrada-salida de tercer orden. |

El modelo también incorpora el controlador PID en la rama del caso para cerrar el lazo usando la salida del control como referencia. Las señales principales enviadas al espacio de trabajo son `Ve`, `Vsx`, `Vsy` y `VsPID`.

### Ejecución desde MATLAB

El Live Script abre el modelo, configura el tiempo de simulación y ejecuta el modelo:

```matlab
clc; clear; close all; warning('off','all')
open_system('SistemaProyectoFinal')

parameters.StopTime = '0.15';
parameters.Solver = 'ode15s';
parameters.MaxStep = '1e-3';
x = sim('SistemaProyectoFinal',parameters);

plotsignals(x.t,x.Ve,x.Vsx,x.Vsy,x.VsPID)
```

La función `plotsignals` presenta en una misma figura la entrada, la respuesta del control, la respuesta del caso y la salida del caso con PID. El archivo `ProyectoFinal_matlab.pdf` contiene la figura exportada.

[Volver al contenido](#contenido)

---

<a id="lazo-abierto"></a>
## 12. Resultados en lazo abierto

La comparación del circuito eléctrico muestra una salida final aproximada de 0.5 V para el control y 0.2 V para el caso, ante la misma entrada de 1 V.

[Consultar la gráfica de respuesta del circuito eléctrico en la bitácora del proyecto (página 2)](<Proyecto 00 Bitacora.pdf>).

La diferencia de amplitud concuerda con las ganancias estáticas calculadas: 0.50 para el control y 0.20 para el caso. La representación del caso presenta una salida de menor amplitud. La gráfica corresponde a la respuesta del circuito eléctrico equivalente (CE) incluida en la bitácora.

[Volver al contenido](#contenido)

---

<a id="pid"></a>
## 13. Diseño y sintonización del controlador PID

El controlador se diseña para que la salida del caso siga la respuesta del individuo sano. La referencia y el error de seguimiento se definen como:

$$
r(t)=V_{s,control}(t),
$$

$$
e(t)=r(t)-y(t)=V_{s,control}(t)-V_{s,PID}(t).
$$

La forma ideal del controlador PID es:

$$
C(s)=K_p+\frac{K_i}{s}+K_ds.
$$

Las ganancias se sintonizaron mediante la herramienta **Tune** del bloque PID Controller de MATLAB/Simulink. Los valores reportados en la columna *Tuned* de la captura son:

| Parámetro | Valor sintonizado |
|---|---:|
| `Kp` | 178.521 |
| `Ki` | 36363.0597 |
| `Kd` | 0.21781 |
| `N` (filtro derivativo) | 455803.8464 |

![Parámetros y métricas del PID Tuner](Parametroscontrolador.png)

### Indicadores de desempeño del PID Tuner

| Indicador | Resultado sintonizado |
|---|---:|
| Tiempo de subida | 0.000555 s |
| Tiempo de establecimiento | 0.001 s |
| Sobreimpulso | 1.75 % |
| Valor pico | 1.02 |

Estos indicadores corresponden a la respuesta de referencia mostrada por PID Tuner durante la sintonización. Se distinguen de la duración total de 0.15 s utilizada en la simulación del sistema auditivo.

[Volver al contenido](#contenido)

---

<a id="lazo-cerrado"></a>
## 14. Resultados en lazo cerrado

Con realimentación negativa y un controlador PID `C(s)`, la función de transferencia desde la referencia hasta la salida controlada se expresa como:

$$
T(s)=\frac{C(s)G_{caso}(s)}{1+C(s)G_{caso}(s)}.
$$

La salida controlada se obtiene usando la respuesta del individuo sano como referencia:

$$
V_{s,PID}(s)=T(s)V_{s,control}(s).
$$

Las gráficas muestran que la respuesta del caso con PID se aproxima a la respuesta del control y prácticamente se superpone con ella en la escala representada. El controlador reduce la diferencia observada entre la salida en lazo abierto del caso y la referencia del oído sano.

### Resultado obtenido en MATLAB

[Abrir la gráfica comparativa de MATLAB](ProyectoFinal_matlab.pdf).

### Resultado obtenido en Python

[Abrir la gráfica comparativa de Python](ProyectoFinal_python.pdf).

En ambas figuras se observa la entrada de 1 V, la salida del control cercana a 0.5 V, la salida del caso cercana a 0.2 V y la respuesta del caso con PID siguiendo la curva de control. La superposición visual representa un seguimiento cercano dentro del intervalo simulado; no implica que el error sea exactamente cero en cada instante.

[Volver al contenido](#contenido)

---

<a id="python"></a>
## 15. Reproducción en Python

El archivo `ProyectoFinal.py` reproduce las funciones de transferencia y la respuesta del sistema con las bibliotecas **NumPy**, **python-control** y **Matplotlib**. La función `sis(Cd, nombre)` construye la función de transferencia a partir de los componentes del circuito. Se utilizan `Cd = 342e-9` para el control y `Cd = 85.5e-9` para el caso.

El programa establece un intervalo de 0 a 0.15 s con un paso de 0.001 s, genera un vector de entrada unitario, calcula las respuestas en lazo abierto y obtiene la respuesta del caso en lazo cerrado con `ctrl.feedback` y realimentación negativa. Finalmente, representa las cuatro señales y exporta `ProyectoFinal_python.pdf`.

### Instalación de dependencias

```bash
python -m pip install numpy control matplotlib
```

### Ejecución

```bash
python ProyectoFinal.py
```

Al ejecutarlo, se abre la ventana de la gráfica. Después de cerrar la ventana, el programa continúa y guarda el PDF de resultados en el directorio de trabajo.

[Volver al contenido](#contenido)

---

<a id="discusion"></a>
## 16. Comparación y discusión de resultados

### 16.1 Comparación de control y caso

La salida estacionaria del control es mayor que la del caso porque la capacitancia `Cd` seleccionada para el control es mayor. El valor final calculado mediante `G(0)` coincide con la tendencia representada en las gráficas: 0.5 V para el control y 0.2 V para el caso.

### 16.2 Efecto del controlador

El PID utiliza la salida sana como referencia y actúa sobre el modelo correspondiente al caso. La respuesta controlada se aproxima a la referencia, reduciendo el error de seguimiento. En el modelo ideal, la acción integral contribuye a eliminar el error estacionario de seguimiento cuando el lazo cerrado es estable.

### 16.3 Comparación de herramientas

MATLAB/Simulink permite implementar las representaciones del circuito, las ecuaciones integro-diferenciales, la función de transferencia y el lazo de control. Python reproduce las funciones de transferencia y la comparación de respuestas mediante `python-control`. Las figuras exportadas presentan la misma tendencia general: salida mayor del control, salida menor del caso y seguimiento cercano después de incorporar el PID.

El modelo Simulink contiene las ramas CE, EID y FT para los dos escenarios. Las figuras incluidas en este README muestran la comparación del circuito eléctrico y las curvas principales de control, caso y PID. Para documentar completamente la verificación cruzada de las seis respuestas (tres representaciones para cada escenario), también pueden agregarse las capturas o exportaciones individuales de las salidas CE, EID y FT si se generaron durante la simulación.

### 16.4 Interpretación fisiológica del control

La variable que se busca modificar es la salida equivalente `Vs(t)`, interpretada como una variable asociada con la presión acústica transmitida hacia la interfaz de entrada coclear. De manera conceptual, la acción del controlador puede compararse con una intervención que busca recuperar la eficiencia de transmisión del oído medio.

Esta comparación es únicamente una analogía académica: el PID no representa un medicamento, una dosis ni un procedimiento clínico específico. La acción matemática del controlador corrige el error entre dos señales simuladas, mientras que una intervención real depende de la causa de la otitis, del estado de la membrana timpánica y de la cadena osicular, y de la valoración médica.

[Volver al contenido](#contenido)

---

<a id="limitaciones"></a>
## 17. Limitaciones del modelo

1. **Modelo concentrado:** las estructuras anatómicas se representan mediante elementos eléctricos ideales y no se modelan sus distribuciones espaciales.
2. **Parámetros heurísticos:** los valores RLC se seleccionaron para la simulación y no representan mediciones clínicas directas.
3. **Variación de un solo parámetro:** el conjunto final modifica `Cd`, mientras que la otitis media crónica puede afectar simultáneamente la compliancia, la resistencia acústica y la inertancia osicular.
4. **Carga coclear simplificada:** `Cm` representa una compliancia equivalente y no incorpora una carga resistiva coclear completa.
5. **Fenómenos omitidos:** no se incluyen la hidrodinámica coclear detallada, la transducción neural, el reflejo acústico del músculo estapedio ni los mecanismos activos del oído.
6. **Entrada idealizada:** el escalón unitario permite analizar el transitorio, pero no representa una onda sonora periódica ni el contenido frecuencial real de una señal auditiva.
7. **Control ideal:** el PID se evalúa mediante simulación y no incorpora todas las restricciones fisiológicas de una intervención real.

Por estas razones, el modelo permite estudiar relaciones dinámicas y comparar escenarios simulados, pero no constituye una representación clínica completa, una herramienta diagnóstica ni un método para recomendar tratamientos.

[Volver al contenido](#contenido)

---

<a id="flujo"></a>
## 18. Flujo de trabajo

```mermaid
flowchart TD
    A[Seleccionar sistema auditivo y otitis media crónica] --> B[Definir analogía electroacústica]
    B --> C[Construir circuito RLC de tercer orden]
    C --> D[Asignar parámetros de control y caso]
    D --> E[Derivar ecuaciones y función de transferencia]
    E --> F[Analizar polos y error estacionario]
    F --> G[Implementar CE, EID y FT en Simulink]
    G --> H[Comparar respuestas en lazo abierto]
    H --> I[Sintonizar PID]
    I --> J[Simular lazo cerrado]
    J --> K[Reproducir resultados en Python]
    K --> L[Comparar, discutir y documentar]
```

| Etapa | Actividad |
|---|---|
| 1. Selección fisiológica | Definir el sistema auditivo y la otitis media crónica como escenario de comparación. |
| 2. Analogía | Asociar presión, flujo, resistencia, compliancia e inertancia con variables eléctricas. |
| 3. Modelo | Construir el circuito RLC y asignar los parámetros del control y caso. |
| 4. Análisis matemático | Formular las ecuaciones integro-diferenciales, obtener la función de transferencia y analizar estabilidad y error. |
| 5. Simulación en lazo abierto | Implementar las representaciones CE, EID y FT para ambos escenarios. |
| 6. Control | Sintonizar el PID y utilizar la salida del control como referencia. |
| 7. Verificación | Comparar las respuestas de MATLAB/Simulink y Python. |
| 8. Documentación | Integrar las figuras, los resultados, la discusión, las referencias y los archivos fuente. |

[Volver al contenido](#contenido)

---

<a id="estructura"></a>
## 19. Estructura del repositorio

La siguiente estructura muestra exclusivamente los archivos que se proporcionaron para el repositorio. Todos los enlaces y las imágenes de este documento apuntan a esos nombres exactos:

```text
ProyectoFinal-Auditivo/
│
├── README.md
├── Proyecto 00 Bitacora.pdf
├── ProyectoFinal.mlx
├── ProyectoFinal.pdf
├── ProyectoFinal.py
├── ProyectoFinal_analisismatematico.pdf
├── ProyectoFinal_diagramafisiologico.jpeg
├── ProyectoFinal_matlab.pdf
├── ProyectoFinal_python.pdf
├── Parametroscontrolador.png
└── SistemaProyectoFinal.slx
```

| Archivo | Contenido |
|---|---|
| [`Proyecto 00 Bitacora.pdf`](<Proyecto 00 Bitacora.pdf>) | Bitácora del proyecto; incluye la selección del sistema, el circuito equivalente, los parámetros, la señal de entrada y evidencias iniciales de simulación. |
| [`ProyectoFinal.mlx`](ProyectoFinal.mlx) | Live Script utilizado para ejecutar el modelo y generar resultados en MATLAB. |
| [`ProyectoFinal.pdf`](ProyectoFinal.pdf) | Documento PDF exportado del proyecto en MATLAB. |
| [`ProyectoFinal.py`](ProyectoFinal.py) | Código para construir las funciones de transferencia y reproducir las respuestas en Python. |
| [`ProyectoFinal_analisismatematico.pdf`](ProyectoFinal_analisismatematico.pdf) | Circuito, ecuaciones integro-diferenciales, desarrollo algebraico, función de transferencia, polos y error estacionario. |
| [`ProyectoFinal_diagramafisiologico.jpeg`](ProyectoFinal_diagramafisiologico.jpeg) | Diagrama fisiológico del oído sano y del caso con otitis media crónica. |
| [`ProyectoFinal_matlab.pdf`](ProyectoFinal_matlab.pdf) | Gráfica comparativa exportada desde MATLAB. |
| [`ProyectoFinal_python.pdf`](ProyectoFinal_python.pdf) | Gráfica comparativa exportada desde Python. |
| [`Parametroscontrolador.png`](Parametroscontrolador.png) | Captura de los parámetros y métricas de sintonización del controlador PID. |
| [`SistemaProyectoFinal.slx`](SistemaProyectoFinal.slx) | Modelo Simulink con las representaciones CE, EID y FT para control y caso, además del controlador PID. |

Las imágenes insertadas en este README utilizan directamente `ProyectoFinal_diagramafisiologico.jpeg` y `Parametroscontrolador.png`. El circuito y las gráficas que se entregaron en formato PDF se consultan mediante los enlaces a sus documentos originales.

[Volver al contenido](#contenido)

---

<a id="reproducibilidad"></a>
## 20. Reproducibilidad

### MATLAB y Simulink

1. Descargar el repositorio completo y mantener los archivos en la misma carpeta.
2. Abrir MATLAB y establecer la carpeta del proyecto como directorio de trabajo.
3. Abrir `ProyectoFinal.mlx` y comprobar que `SistemaProyectoFinal.slx` se encuentre en la misma carpeta.
4. Ejecutar las secciones del Live Script. El modelo se abre y se simula durante 0.15 s con el solver `ode15s` y paso máximo de `1e-3` s.
5. Revisar las señales de entrada, control, caso y salida PID, así como el archivo `ProyectoFinal_matlab.pdf`.

### Python

1. Instalar Python y las bibliotecas requeridas:

   ```bash
   python -m pip install numpy control matplotlib
   ```

2. Abrir una terminal en la carpeta del proyecto.
3. Ejecutar el archivo:

   ```bash
   python ProyectoFinal.py
   ```

4. Revisar la gráfica y cerrar su ventana para que el programa guarde `ProyectoFinal_python.pdf`.

Las pequeñas diferencias numéricas entre implementaciones pueden depender del solver, el tamaño de paso, la discretización temporal y la forma de construir el controlador. Para una comparación válida deben conservarse la misma entrada, los mismos parámetros y el mismo intervalo de simulación.

[Volver al contenido](#contenido)

---

<a id="llm"></a>
## 21. Declaración de uso de modelos de lenguaje de gran escala

Durante la etapa inicial del proyecto se utilizó **Google Gemini** como apoyo para organizar una descripción preliminar del sistema auditivo, orientar la identificación de la otitis media crónica, explorar la analogía inicial entre el circuito eléctrico y las propiedades fisiológicas, justificar la señal de entrada y localizar posibles fuentes bibliográficas.

Las referencias incorporadas en el proyecto se revisaron antes de utilizarlas, comprobando sus datos bibliográficos y su relación con el tema. Entre las fuentes consultadas se encuentran los trabajos de Goode y colaboradores, Morris, Rosowski y colaboradores, y Zwislocki, además del texto de fisiología de Guyton y Hall.

El desarrollo matemático del circuito, la formulación de las ecuaciones integro-diferenciales, la obtención de las funciones de transferencia, los cálculos de polos y error estacionario, la programación en MATLAB y Python, la construcción del modelo Simulink, la sintonización del PID, el análisis de resultados y las conclusiones fueron realizados por los integrantes del equipo.

[Volver al contenido](#contenido)

---

<a id="conclusiones"></a>
## 22. Conclusiones

El circuito RLC de tercer orden permitió representar de forma simplificada la transmisión acústica a través de estructuras del oído externo y medio. La analogía electroacústica relacionó la presión con el voltaje, el flujo volumétrico con la corriente, las pérdidas viscosas con resistencias, la compliancia con capacitancias y la inertancia de la cadena osicular con una inductancia.

Con los parámetros finales utilizados, el control (`Cd = 342 nF`) presentó una ganancia estática de 0.50 y una salida final de 0.50 V ante el escalón unitario. El caso (`Cd = 85.5 nF`) presentó una ganancia estática de 0.20 y una salida final de 0.20 V. Los polos reales y negativos confirmaron que ambos modelos en lazo abierto son estables. Los resultados de las simulaciones en MATLAB y Python conservaron esta diferencia entre los escenarios.

La incorporación del controlador PID permitió que la salida del caso se aproximara a la respuesta del control, reduciendo la diferencia entre ambas señales. El proyecto integró la formulación matemática, las implementaciones mediante CE, EID y FT, la simulación computacional y el análisis de control. Sin embargo, los parámetros heurísticos y las simplificaciones fisiológicas impiden interpretar las salidas como mediciones clínicas o como una descripción completa de la otitis media crónica.

[Volver al contenido](#contenido)

---

<a id="referencias"></a>
## 23. Referencias

[1] Goode, R. L., Killion, M., Nakamura, K., & Nishihara, S. (1994). New knowledge about the function of the human middle ear: Development of an improved analog model. *The American Journal of Otology, 15*(2), 145–154. [PubMed](https://pubmed.ncbi.nlm.nih.gov/8172293/).

[2] Hall, J. E., & Hall, M. E. (2021). *Guyton y Hall. Tratado de fisiología médica* (14.ª ed.). Elsevier.

[3] Morris, P. (2012). Chronic suppurative otitis media. *BMJ Clinical Evidence, 2012*, 0507. [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC3412293/).

[4] Rosowski, J. J., Mehta, R. P., & Merchant, S. N. (2003). Diagnostic utility of laser-Doppler vibrometry in conductive hearing loss with normal tympanic membrane. *Otology & Neurotology, 24*(2), 165–175. [https://doi.org/10.1097/00129492-200303000-00008](https://doi.org/10.1097/00129492-200303000-00008).

[5] Zwislocki, J. (1962). Analysis of the middle-ear function. Part I: Input impedance. *The Journal of the Acoustical Society of America, 34*, 1514–1523. [Artículo en PDF](https://www.yorku.ca/cberge/1410W2013/lnotes/Zwislocki1962.pdf).

[6] Valle Trujillo, P. A. *Proyecto final: Modelado y control de un sistema fisiológico mediante analogía eléctrica*. Material de la asignatura Modelado de Sistemas Fisiológicos, Tecnológico Nacional de México / Instituto Tecnológico de Tijuana.

[Volver al contenido](#contenido)

---

## Uso académico

Este repositorio documenta un proyecto académico de modelado y control del sistema auditivo. Los parámetros y las salidas corresponden a un modelo matemático simplificado desarrollado para la asignatura. Los resultados no constituyen una evaluación clínica, un diagnóstico ni una recomendación terapéutica.
