# 🚗 Simulador de Conducción con Física 2D e Inteligencia Artificial

Simulador 2D en Python con motor de física propio (**Pygame** + **NumPy**) y generación procedural de circuitos cerrados, preparado para entrenar vehículos autónomos con **PyTorch (CUDA)**.

> 📐 **Documentación técnica:** Consulta las ecuaciones del motor físico y las referencias del generador de circuitos en [`docs/MATH.md`](docs/MATH.md).

---

## ✨ Características

- **Física 2D desde cero (`Entity`):** Euler semi-implícito, matrices homogéneas 3×3 y colisiones por impulso.
- **Circuitos procedurales (`MapGenerator` + `Wall`):** Mapas de bits aleatorios validados como lazo cerrado y muros generados automáticamente alrededor del camino.
- **Escala dinámica:** La complejidad de la pista y el tamaño de los vehículos se ajustan desde `Config.py`.
- **Gestión de enemigos (`EnemiesAI`):** Creación y eliminación en vivo de vehículos enemigos con punto de entrada `update(dt)` listo para conectar ML.
- **Interfaz lateral (`ButtonPanel`):** Pausa, reinicio de circuito y control de enemigos (`+` / `-`) sin afectar muros ni al jugador.

---

## 🛠️ Requisitos

- **Python:** `3.10.11`
- **Simulación actual:** `pygame`, `numpy`
- **Módulo IA / ML _(próximamente)_:** `torch` (CUDA), `pandas`, `matplotlib`

---

## 📁 Estructura del Proyecto

```text
NeuralNetworkLearnToDrive/
│
├── app.py                      # Punto de entrada principal
├── Config.py                   # Constantes globales (resolución, complejidad y física)
├── README.md                   # Guía rápida del proyecto
│
├── docs/
│   └── MATH.md                 # Modelo matemático (LaTeX) y referencias del mapa de bits
│
├── controls/
│   ├── __init__.py
│   ├── Manual.py               # Control por teclado con fuerza progresiva
│   └── EnemiesAI.py            # Gestión de enemigos reescalados y gancho para ML
│
├── graphics/
│   ├── __init__.py
│   ├── Window.py               # Bucle principal, eventos y renderizado
│   ├── Entity.py               # Física base (Euler, matrices 3x3, impulsos)
│   ├── Car.py                  # Entidad vehículo (modelo, vida, sprites)
│   ├── Wall.py                 # Muros estáticos construidos desde el mapa de bits
│   ├── MapGenerator.py         # Generador y validador de mapas de bits en lazo cerrado
│   ├── Highway.py              # Dibujado del asfalto
│   ├── CollisionHandler.py     # Colisiones optimizadas (móvil-móvil y móvil-muro)
│   └── Button.py               # Panel lateral izquierdo de botones
│
├── ML/                         # [En desarrollo] Red neuronal PyTorch (NNCN.py)
├── assets/                     # [Opcional] Sprites e iconos
└── saved_models/               # [Opcional] Pesos entrenados (.pth) y logs (.csv)
```

---

## ⚙️ Configuración Rápida (`Config.py`)

| Parámetro                        | Función                                           | Valor por defecto      |
| :------------------------------- | :------------------------------------------------ | :--------------------- |
| `WINDOW_WIDTH` / `WINDOW_HEIGHT` | Resolución de la ventana                          | `800` × `600`          |
| `SIDEBAR_WIDTH`                  | Ancho del panel lateral izquierdo                 | `160`                  |
| `MAP_COMPLEXITY`                 | Densidad del circuito (`1` simple a `4` complejo) | `2`                    |
| `DRAG`                           | Fricción aplicada por frame                       | `0.96`                 |
| `COEF_IMPACT`                    | Restitución en choques (`0` a `1`)                | `0.8`                  |
| `BASE_FORCE` / `MAX_FORCE`       | Rango de fuerza del control manual                | `80000.0` – `200000.0` |

---

## 🎮 Controles

- **Teclado (`WASD` o Flechas):** Aplica fuerza al vehículo del jugador (crece mientras se mantiene presionada la tecla).
- **Panel izquierdo:** `Pausa / Reanudar`, `Reiniciar Mapa`, `+ Enemigo` y `- Enemigo`.

---

## 🚀 Instalación y Ejecución

```bash
python -m venv venv
venv\Scripts\activate
pip install pygame numpy
python app.py
```

---

## 🗺️ Próximos Pasos

- [ ] Sensores de distancia (raycasting) en `Car`.
- [ ] Conectar `ML/NNCN.py` (PyTorch + CUDA) en `EnemiesAI.update(dt)`.
- [ ] Sistema de checkpoints y recompensa sobre `road_centers`.
- [ ] Registro de métricas y guardado de modelos en `saved_models/`.
