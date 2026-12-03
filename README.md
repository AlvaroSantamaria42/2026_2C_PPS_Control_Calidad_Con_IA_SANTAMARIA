![Logo Institucional](https://github.com/JonatanBogadoUNLZ/PPS-Jonatan-Bogado/blob/9952aac097aca83a1aadfc26679fc7ec57369d82/LOGO%20AZUL%20HORIZONTAL%20-%20fondo%20transparente.png)

# Inspección de piezas con visión con Inteligencia Artificial — Robot SCORA ER-14

**Repositorio:** `2026_2C_PPS_Control_Calidad_Con_IA_SANTAMARIA`  
**Tipo:** PPS  
**Año:** 2026 — **Cuatrimestre:** 2C  

**Carrera:** Ingeniería Mecatrónica  
**Materia / Curso:** Práctica Profesional Supervisada  
**Docente / Cátedra:** Ing. Cristian Lukaszewicz · Ing. Martin Gonzales · Ing. Nicolas Franco · Ing. Matias Hirak  
**Autor:** Santamaria, Alvaro — 40.514.994

---

## ✅ Checklist de entrega
- [x] Naming correcto del repo: `2026_2C_PPS_Control_Calidad_Con_IA_SANTAMARIA`
- [x] Título, autor, materia, **tipo (PPS)**, año y cuatrimestre completos
- [x] Brief completo (one-liner + pitch + problema + solución + alcance + estado)
- [x] Instrucciones de uso reproducibles
- [x] Lista de componentes con cantidades y modelos
- [ ] Esquemáticos/planos adjuntos en `PLANOS/`
- [ ] Fotos / video demostración en `MULTIMEDIA/`
- [ ] Informe PDF en `INFORMES/`

---

## Introducción / Objetivo

**Contexto:**  
Práctica Profesional Supervisada realizada en el Laboratorio CIM de la Facultad de Ingeniería (UNLZ), en la Estación 4, sobre el robot manipulador SCORA ER-14. El sistema integra rutinas robóticas, una Raspberry Pi 4 conectada por Ethernet (`192.168.10.3`) y una webcam Logitech C930e junto a un servidor en PC para realizar inspección visual por inteligencia artificial sobre el palet con piezas.

**Problema a resolver:**  
Realizar de forma sistemática y repetible la verificación de las piezas y bolitas de acero en el palet según la receta del lote en la Estación 4 del Laboratorio CIM, evitando revisiones manuales lentas, la limitación previa en `JOB01` para trabajar con 0 bolitas, colisiones al hacer *home* y la falta de visibilidad de las bolitas en el encuadre.

**Objetivo general:**  
Implementar y documentar un sistema de control de calidad con visión por inteligencia artificial coordinado con la Estación 4 (SCORA ER-14), una Raspberry Pi 4 y un servidor en PC para validar el armado contra la receta del lote, activar señales de aprobado/desaprobado y registrar reportes.

**Objetivos específicos:**
- Ajustar el programa en ACL (`JOB01`) para permitir 0 bolitas cuando lo indique la receta, evitar colisiones en *home* y modificar en OnShape dos piezas 3D con una inclinación de 3 grados para mejorar la visibilidad ante la cámara.
- Entrenar un modelo de detección en Roboflow / YOLOv8 (`best.pt`) y exportarlo a formato NCNN (`best_1024_ncnn_model` a resolución 1024x1024) para detectar `base_azul`, `base_verde`, `bolita`, `centro_azul` y `centro_verde`.
- Implementar la comunicación por red entre Raspberry Pi y PC (`cliente_api.py` y `server.py`), las salidas GPIO de aprobado/desaprobado y el guardado de reportes con imágenes y JSON en la PC.

---

## Índice
- [Brief](#brief)
- [Descripción técnica](#descripción-técnica)
- [Arquitectura del sistema](#arquitectura-del-sistema)
- [Instrucciones de uso](#instrucciones-de-uso)
- [Tecnologías utilizadas](#tecnologías-utilizadas)
- [Listado de componentes](#listado-de-componentes)
- [Esquemáticos / Planos](#esquemáticos--planos)
- [Fotos / Videos](#fotos--videos)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Autor](#autor)
- [Licencia](#licencia)

---

## Brief

**One-liner (1 frase):**  
Sistema de inspección visual con inteligencia artificial en la Estación 4 del Laboratorio CIM (robot SCORA ER-14, Raspberry Pi 4, webcam C930e y servidor Flask) para validar piezas y bolitas según la receta del lote, activar señales GPIO de aprobado/desaprobado y guardar reportes.

**Elevator pitch (30 segundos):**  
Este proyecto **2026_2C_PPS_Control_Calidad_Con_IA_SANTAMARIA** (tipo **PPS**, **2026** **2C**) resuelve **la verificación manual de piezas y bolitas en el palet, la limitación previa para operar con 0 bolitas, las colisiones al hacer home y la oclusión visual de las piezas** mediante **ajustes en ACL (`JOB01`) y piezas 3D en OnShape, inferencia con YOLOv8 exportado a NCNN (1024x1024) en Raspberry Pi 4 y un servidor REST en Python/Flask en la PC**.  
Está orientado a **docentes, laboratorios de robótica y el control de calidad en el Laboratorio CIM (FI-UNLZ)** y permite **inspeccionar automáticamente el armado frente a la receta del lote, activar salidas GPIO de aprobado/desaprobado y guardar reportes con imágenes y JSON**.  
Se implementa con **SCORA ER-14 (ACL), Raspberry Pi 4 (`192.168.10.3`), Logitech C930e, Roboflow, YOLOv8/NCNN, Python y Flask** y se valida mediante **pruebas en la Estación 4 del Laboratorio CIM con lotes de piezas, simulación de señal GPIO y registro de reportes en `reportes/`**.

### Problema
- **Contexto:** Estación 4 del Laboratorio CIM (FI-UNLZ) con robot SCORA ER-14, cinta/carrito/almacenamiento, palet con piezas impresas en 3D y Raspberry Pi 4 (`192.168.10.3`).
- **Dolor principal:** Revisión manual lenta o inconsistente, imposibilidad previa en `JOB01` de colocar 0 bolitas cuando la receta lo indica, choque en *home* contra un elemento que impedía guardar bien las posiciones y oclusión de las bolitas por la pieza superior.
- **Impacto:** Mayor tiempo de verificación, riesgo de lotes mal armados, recorridos afectados por colisiones y falta de trazabilidad automática de cada revisión.

### Solución propuesta
- **Qué hace (features):**
  - Captura una imagen a `1920x1080` al recibir la señal de posición del palet, la recorta a `1024x1024` y ejecuta la inferencia con `best_1024_ncnn_model` para detectar `base_azul`, `base_verde`, `bolita`, `centro_azul` y `centro_verde`.
  - Consulta la receta activa del lote a `server.py` (GET), compara las cantidades detectadas contra lo esperado y envía el resultado y las fotos (POST).
  - Activa `GPIO 17` en alto (3.3 V) si queda APROBADO o `GPIO 27` en alto (3.3 V) si queda DESAPROBADO, y guarda en `reportes/` una carpeta con `datos_inspeccion.json`, `cruda.jpg` y `anotada.jpg`.
  - Incluye la aplicación `Camara` para capturar fotos en `fotos_dataset` y los ajustes en `JOB01` / *home* y piezas 3D en OnShape (inclinación de 3°).
- **Cómo lo hace (alto nivel):** Señal de posición del palet (`GPIO 22`) → captura `1920x1080` y recorte `1024x1024` en Raspberry Pi 4 → inferencia NCNN (`best_1024_ncnn_model`) y comparación con receta de `server.py` → salida `GPIO 17` / `GPIO 27` y guardado de reporte con imágenes y JSON en la PC.
- **Valor diferencial:** Une los ajustes mecánicos/ACL de la estación (soporte de 0 bolitas en `JOB01`, corrección de *home* e inclinación de 3° en OnShape) con un modelo NCNN a `1024x1024` en Raspberry Pi 4 y registro automático de cada inspección.

### Alcance
**Incluye:**
- Modificaciones en el programa ACL (`JOB01`), ajuste para evitar colisión en *home* y rediseño en OnShape de 2 piezas 3D con inclinación de 3°.
- Scripts en Raspberry Pi (`main.py`, `menu.py`, `cliente_api.py`, `exportar_best.pt`), aplicación `Camara` (`main.py`, `cámara.py`, `config.py`, `interfaz.py`), servidor en PC (`server.py`) y modelo `best_1024_ncnn_model`.

**No incluye (por ahora):**
- Conexión física definitiva con optoacopladores hacia el PLC general (actualmente se simula la entrada en pruebas).
- Paso automático de la señal desde el robot al PLC y del PLC a la Raspberry Pi en la integración final de línea.

### Estado del proyecto
- **Madurez:** prototipo funcional / probado en estación.
- **Qué funciona hoy:** Cambios en `JOB01` (0 bolitas), corrección de colisión en *home*, piezas 3D con 3° en OnShape, red Ethernet/SSH/RealVNC a `192.168.10.3`, captura de dataset con `Camara`, entrenamiento en Roboflow/Colab y exportación a `best_1024_ncnn_model`, scripts `main.py` / `menu.py` / `cliente_api.py` / `server.py`, salidas GPIO 17/27 y guardado de reportes en `reportes/`.
- **Próximos pasos:** Conectar la señal de llegada del palet desde el robot al PLC y del PLC a la Raspberry Pi, e instalar optoacopladores para vincular entradas y salidas al PLC general.

### Demo rápida
- **Video / GIF:** `MULTIMEDIA/demo.mp4` *(reemplazar por el nombre exacto del archivo subido en `MULTIMEDIA/`)*
- **Instrucciones express (2 minutos):**
  1) Conectar la Raspberry Pi (`192.168.10.3`) y la PC por cable Ethernet y ejecutar `server.py` en la PC cargando el ID del lote y las cantidades esperadas.
  2) Abrir el acceso directo `Control_Calidad_R4` en la Raspberry Pi, seleccionar `1. Iniciar línea de producción (Esperar PLC)` y activar `GPIO 22` (o simular con `pinctrl set 26 op dh` puenteado a `GPIO 22`).
  3) Verificar el estado APROBADO/DESAPROBADO, la salida en `GPIO 17` o `GPIO 27` y la carpeta creada en `reportes/` de la PC con `datos_inspeccion.json`, `cruda.jpg` y `anotada.jpg`.

---

## Descripción técnica
El sistema se divide entre una **PC** (que ejecuta `server.py` para cargar/actualizar el ID del lote y las cantidades esperadas de `base_azul`, `base_verde`, `bolita`, `centro_azul` y `centro_verde`, y recibir los resultados e imágenes de cada revisión) y una **Raspberry Pi 4** (`lab-robotica`, IP fija `192.168.10.3` por Ethernet, usuario/contraseña `admin`) con una **Webcam C930e Logitech**.  
En la Raspberry Pi (`/home/admin/Desktop/Laboratorio C.I.M/Control_Calidad_R4`), `menu.py` permite configurar la visualización de video, el encuadre/recorte, el enfoque y el modelo guardándolos en `configuracion.json`, mientras que `main.py` espera el `1` lógico en `GPIO 22` (simulado en pruebas con `GPIO 26` mediante `pinctrl set 26 op dh`), consulta la receta activa vía `cliente_api.py` (GET), captura a `1920x1080`, recorta a `1024x1024` y corre la inferencia con `best_1024_ncnn_model` (exportado desde `best.pt` entrenado en Roboflow / Google Colab con GPU T4 y YOLOv8 mediante `exportar_best.pt`). Tras comparar las detecciones con la receta, activa `GPIO 17` (3.3 V) para APROBADO o `GPIO 27` (3.3 V) para DESAPROBADO y envía por POST el resultado y las imágenes a `server.py`, que los guarda en `reportes/` (`datos_inspeccion.json`, `cruda.jpg` y `anotada.jpg`).

---

## Arquitectura del sistema

**Entradas (sensores / señales):**
- Señal de posición del palet en `GPIO 22` de la Raspberry Pi 4 (simulada en pruebas con `GPIO 26` mediante `pinctrl set 26 op dh`, pendiente de optoacopladores al PLC).
- Imagen capturada por la Webcam C930e Logitech (`1920x1080` recortada a `1024x1024`).
- Receta activa del lote (ID y cantidades esperadas de piezas/bolitas) cargada en `server.py` y consultada por GET.

**Procesamiento / Control:**
- Robot SCORA ER-14 en la Estación 4 del Laboratorio CIM programado en ACL (`JOB01` y rutinas de manipulación/posicionamiento).
- Raspberry Pi 4 (`192.168.10.3`) ejecutando `main.py`, `menu.py` y `cliente_api.py` con el modelo NCNN `best_1024_ncnn_model` (`1024x1024`).
- PC ejecutando `server.py` para gestionar lotes y guardar reportes de inspección.

**Salidas (actuadores / señales):**
- `GPIO 17` en alto (3.3 V) cuando el lote queda APROBADO.
- `GPIO 27` en alto (3.3 V) cuando el lote queda DESAPROBADO.
- Envío POST a `server.py` que crea en `reportes/` la carpeta del lote/inspección con `datos_inspeccion.json`, `cruda.jpg` y `anotada.jpg`.

**Interfaz (si aplica):**
- Consola interactiva en PC (`server.py`) y terminal/menú en Raspberry Pi (`Control_Calidad_R4` / `menu.py`), ventana de visualización de inspección y aplicación `Camara` para armar `fotos_dataset`.

> (Opcional) Insertar diagrama:
![Diagrama de bloques](PLANOS/diagrama_bloques.png)

---

## Instrucciones de uso

### Requisitos previos
- Conexión Ethernet entre la PC y la Raspberry Pi 4 (`192.168.10.3`) en la misma red.
- Python 3 con las librerías requeridas para el servidor Flask, el cliente/control y la inferencia con Ultralytics / NCNN.
- Webcam C930e Logitech conectada y carpeta de modelo `best_1024_ncnn_model` disponible en la Raspberry Pi.

### Instalación / Puesta en marcha
1) Descargar o clonar el repositorio y ubicar los archivos (`server.py` en la PC y los scripts de control/visión en `/home/admin/Desktop/Laboratorio C.I.M/Control_Calidad_R4` o en `CODIGO/`).
2) Verificar la red Ethernet y el acceso por SSH (`ssh admin@192.168.10.3`) o RealVNC (`192.168.10.3`, usuario `admin`, contraseña `admin`).
3) Exportar el modelo entrenado (`best.pt`) a formato NCNN (`best_1024_ncnn_model`) con `exportar_best.pt` si corresponde.
4) Arrancar `server.py` en la PC y abrir `Control_Calidad_R4` en la Raspberry Pi para probar una inspección.

### Uso
- **Modo normal:** Ejecutar `server.py` en la PC, ingresar el ID del lote y las cantidades de `base_azul`, `base_verde`, `bolita`, `centro_azul` y `centro_verde` (0 si no lleva bolitas); luego en la Raspberry Pi abrir `Control_Calidad_R4`, elegir la opción `1` (`Iniciar línea de producción (Esperar PLC)`) y esperar la señal en `GPIO 22`. Para cambiar de lote en `server.py`, presionar `ENTER` en la ventana del servidor.
- **Calibración:** Usar la opción `2` (`Configuración del sistema (Cámara e IA)`) o `menu.py` para configurar video, encuadre/recorte, enfoque y modelo en `configuracion.json`, y usar la aplicación `Camara` (`/home/admin/Desktop/Laboratorio C.I.M/Camara`) para tomar fotos en `fotos_dataset` ajustando zoom, X/Y y enfoque.
- **Notas:** Para simular la señal del PLC antes de instalar los optoacopladores, conectar `GPIO 22` con `GPIO 26` y ejecutar `pinctrl set 26 op dh` en otra terminal. La captura se realiza a `1920x1080`, se recorta a `1024x1024` y se evalúa con `best_1024_ncnn_model`.

### Troubleshooting
- **Problema:** Falla la comunicación entre la PC y la Raspberry Pi (`192.168.10.3`) → **Solución:** Revisar el cable Ethernet, la red de la PC y que `server.py` esté activo; probar `ping 192.168.10.3` o `ssh admin@192.168.10.3`.
- **Problema:** Queda en `ESPERANDO SENAL DEL PLC...` → **Solución:** Verificar el estado de `GPIO 22` (o el puente con `GPIO 26` y `pinctrl set 26 op dh` durante pruebas).

---

## Tecnologías utilizadas
- **Robótica / Control:** Robot SCORA ER-14, lenguaje ACL (`JOB01`), Raspberry Pi 4 (`192.168.10.3`, GPIO 17 / 22 / 26 / 27), OnShape (piezas 3D con inclinación de 3°).
- **Electrónica:** Webcam C930e Logitech, pines GPIO de Raspberry Pi 4 (pendiente optoacopladores al PLC).
- **Programación:** Python (`main.py`, `menu.py`, `cliente_api.py`, `exportar_best.pt`, `server.py` y módulos de `Camara`), ACL.
- **Plataformas / Tools:** Git / GitLab, SSH, RealVNC, Roboflow, Google Colab (GPU T4).
- **IA:** Ultralytics YOLOv8 (`best.pt`) exportado a NCNN (`best_1024_ncnn_model`, `1024x1024`) para detectar `base_azul`, `base_verde`, `bolita`, `centro_azul` y `centro_verde`.

---

## Listado de componentes

| Componente | Cantidad | Modelo / Especificación | Función |
|---|---:|---|---|
| Robot manipulador | 1 | SCORA ER-14 (Estación 4, Lab. CIM) | Manipulación de palet, armado y rutinas ACL (`JOB01`) |
| Computadora de placa única | 1 | Raspberry Pi 4 (`192.168.10.3`, carcasa con ventilación) | Control de ciclo, captura, inferencia NCNN y GPIO |
| Cámara web | 1 | Logitech C930e | Captura de imágenes del palet (`1920x1080` / dataset) |
| Estación de cómputo / servidor | 1 | PC (conexión Ethernet, `server.py`) | Gestión de receta del lote y recepción de reportes |
| Piezas y bolitas del palet | 1 set | `base_azul`, `base_verde`, `bolita`, `centro_azul`, `centro_verde` | Piezas inspeccionadas (incluye 2 piezas 3D modificadas a 3° en OnShape) |

---

## Esquemáticos / Planos
- Diagrama de bloques / arquitectura del sistema → `PLANOS/diagrama_bloques.png`
- Piezas 3D modificadas a 3° en OnShape → `PLANOS/piezas_3d_onshape.step`

---

## Fotos / Videos
- Estación 4 y flujo de etapas del proceso → `MULTIMEDIA/estacion4_etapas.jpg`
- Captura de inspección con detección y estado APROBADO → `MULTIMEDIA/inspeccion_aprobado.jpg`
- Video demostración del funcionamiento → `MULTIMEDIA/demo.mp4`

---

## Estructura del repositorio
- `CODIGO/` — Código fuente del proyecto (`server.py`, scripts de Raspberry Pi, aplicación `Camara` y exportación NCNN).
- `MULTIMEDIA/` — Imágenes y videos de la estación, capturas de prueba y demostración.
- `PLANOS/` — Esquemáticos, diagramas y archivos CAD/3D.
- `DATASHEET/` — Hojas de datos y especificaciones de hardware.
- `INFORMES/` — Informe de PPS (`Informe.pdf`) y documentación complementaria.

---

## Autor
**Santamaria, Alvaro** — 40.514.994  
Contacto: alvaro.santamaria42@gmail.com

---

## Licencia
Uso académico — Facultad de Ingeniería, Universidad Nacional de Lomas de Zamora (FI-UNLZ).

---

## About (descripción corta del repositorio)

**PPS — 2026_2C_PPS_Control_Calidad_Con_IA_SANTAMARIA — FI-UNLZ — 2026 2C — Santamaria**
