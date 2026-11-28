# 📐 Modelo Matemático y Fundamentos Teóricos

[← Volver al README](../README.md)

Este documento detalla las ecuaciones implementadas en el motor de física (`graphics/Entity.py` y `controls/Manual.py`) y las referencias teóricas utilizadas en el generador de circuitos (`graphics/MapGenerator.py` y `graphics/Wall.py`).

---

## 1. Motor de Física 2D

### 1.1 Fuerza Progresiva (`Manual.handle_input`)

Mientras una tecla de movimiento permanece presionada durante $\Delta t_{\text{hold}}$ segundos, la magnitud de la fuerza crece linealmente hasta un tope $F_{\max}$:

$$
F(\Delta t_{\text{hold}}) = \min\Big(F_{\text{base}} + r_F \cdot \Delta t_{\text{hold}},\; F_{\max}\Big)
$$

- $F_{\text{base}}$: fuerza inicial (`BASE_FORCE`).
- $r_F$: incremento de fuerza por segundo (`FORCE_INCREASE_PER_SEC`).
- $F_{\max}$: fuerza máxima permitida (`MAX_FORCE`).

---

### 1.2 Acumulación de Aceleración (`Entity.apply_force`)

Por la Segunda Ley de Newton ($\vec{F} = m\vec{a}$), para entidades dinámicas con $m > 0$:

$$
a_x \leftarrow a_x + \frac{F_x}{m}, \qquad a_y \leftarrow a_y + \frac{F_y}{m}
$$

---

### 1.3 Integración por Euler Semi-Implícito (`Entity.update`)

En cada paso temporal $\Delta t$ (`dt`), se actualiza primero la velocidad con el factor de fricción $\gamma \in (0, 1]$ (`drag`) y luego la posición con esa velocidad nueva:

$$
\vec{v}_{t+\Delta t} = \gamma \, \big(\vec{v}_t + \vec{a}_t \, \Delta t\big)
$$

$$
\vec{p}_{t+\Delta t} = \vec{p}_t + \vec{v}_{t+\Delta t} \, \Delta t
$$

Si existe movimiento ($\vec{v} \neq \vec{0}$), el ángulo de orientación $\theta$ se alinea con la velocidad:

$$
\theta = \text{atan2}(v_y, v_x)
$$

Al finalizar el frame se reinicia la aceleración ($\vec{a} \leftarrow \vec{0}$).

---

### 1.4 Transformación Homogénea 2D (`Entity.get_transformed_vertices`)

Los vértices locales de un rectángulo $w \times h$ en coordenadas homogéneas son:

$$
\mathbf{v}_{\text{local}} = \begin{bmatrix} \pm \frac{w}{2} \\ \pm \frac{h}{2} \\ 1 \end{bmatrix}
$$

La transformación al espacio del mundo (rotación $\theta$ y traslación a $(x, y)$) se realiza con la matriz $T \in \mathbb{R}^{3 \times 3}$:

$$
T = \begin{bmatrix}
\cos\theta & -\sin\theta & x \\
\sin\theta & \cos\theta & y \\
0 & 0 & 1
\end{bmatrix}, \qquad
\mathbf{v}_{\text{world}} = T \cdot \mathbf{v}_{\text{local}}
$$

---

### 1.5 Detección de Colisiones Circulares (`Entity.get_radius`, `is_colliding_with_other_entity`)

Cada entidad se aproxima por un círculo inscrito de radio $r$:

$$
r = \frac{\min(w, h)}{2}
$$

Existe colisión entre dos entidades $A$ y $B$ cuando la distancia euclidiana $d$ entre sus centros cumple:

$$
d = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2} \le r_A + r_B
$$

---

### 1.6 Resolución de Colisión por Impulso (`Entity.resolve_collision_with_other_entity`)

Si $0 < d < r_A + r_B$, se define el vector unitario normal $\hat{n}$ de $A$ hacia $B$:

$$
\hat{n} = \frac{\vec{p}_B - \vec{p}_A}{d} = \left(\frac{x_B - x_A}{d},\; \frac{y_B - y_A}{d}\right)
$$

Las masas inversas $w_A, w_B$ modelan objetos estáticos ($m = \infty \Rightarrow w = 0$) sin divisiones por cero:

$$
w_i = \begin{cases}
0 & \text{si la entidad } i \text{ es estática} \\
\dfrac{1}{m_i} & \text{si la entidad } i \text{ es dinámica}
\end{cases}
$$

Velocidad relativa proyectada sobre la normal $\hat{n}$:

$$
v_n = (\vec{v}_B - \vec{v}_A) \cdot \hat{n}
$$

Si $v_n > 0$, las entidades ya se están separando y no se aplica impulso. Si $v_n \le 0$, se calcula el impulso escalar $j$ con coeficiente de restitución $e \in [0, 1]$ (`coef_impact`) y el impulso vectorial $\vec{J}$:

$$
j = \frac{-(1 + e)\, v_n}{w_A + w_B}, \qquad \vec{J} = j \, \hat{n}
$$

Actualización de velocidades por conservación de momento lineal:

$$
\vec{v}'_A = \vec{v}_A - w_A \vec{J}, \qquad \vec{v}'_B = \vec{v}_B + w_B \vec{J}
$$

> **Nota:** Esta implementación resuelve únicamente velocidades por transferencia de impulso y omite intencionalmente la corrección posicional de traslape (_overlap_).

---

### 1.7 Rebote en Bordes de Ventana (`Entity.check_collider_window`)

Al alcanzar los límites $[0, W] \times [0, H]$, se sujeta la posición al margen interior $r$ y se invierte la componente perpendicular con $e = 1.0$:

$$
v'_x = -e \cdot v_x \quad (\text{bordes verticales}), \qquad v'_y = -e \cdot v_y \quad (\text{bordes horizontales})
$$

---

## 2. Fundamentos y Referencias del Mapa de Bits

La lógica de `MapGenerator.py` y `Wall.py` combina tres conceptos estándar de estructuras de datos y generación procedural:

1. **Vecindades en cuadrículas 2D (_Von Neumann_ y _Moore_):**
   - **Von Neumann (4 vecinos en cruz):** usada en `MapGenerator.DIRECTIONS` para definir la continuidad del camino.
   - **Moore (8 vecinos, incluyendo diagonales):** usada en `Wall._touches_road` para cerrar también las esquinas diagonales con muros.
   - **Referencia:** Amit Patel, _Red Blob Games — Grids and Graphs_ (`redblobgames.com/grids/parts/`).

2. **Validación de lazo como grafo ciclo ($C_n$):**
   - `is_valid_loop()` trata cada celda `"1"` como un vértice y valida que el mapa sea un grafo conexo **2-regular** (cada celda tiene exactamente 2 vecinos ortogonales y un único recorrido sin retroceso visita todas las celdas `"1"`).
   - **Referencias:** Douglas B. West, _Introduction to Graph Theory_; Cormen et al., _Introduction to Algorithms_ (sección de grafos y recorridos).

3. **Deformación de polígonos autoevitantes (_Self-Avoiding Polygons_ / _Edge Extrusion_):**
   - `generate_random_bitmap()` parte de un rectángulo cerrado válido y desplaza tramos rectos aleatorios comprobando que las celdas nuevas no toquen otras ramas del circuito, manteniendo un lazo simple sin autointersecciones.
   - **Referencia:** Noor Shaker, Julian Togelius y Mark J. Nelson, _Procedural Content Generation in Games_ (`pcgbook.com`).
