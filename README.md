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
- [x] Esquemáticos/planos adjuntos en `PLANOS/`
- [x] Fotos / video demostración en `MULTIMEDIA/`
- [x] Informe PDF en `INFORMES/`

---

![demostracion.gif](https://github.com/AlvaroSantamaria42/2026_2C_PPS_Control_Calidad_Con_IA_SANTAMARIA/blob/main/Multimedia/Video/demostracion.gif)

## Introducción / Objetivo

**Contexto:**  
Práctica Profesional Supervisada realizada en el Laboratorio CIM de la Facultad de Ingeniería (UNLZ), en la Estación 4, sobre el robot manipulador SCORA ER-14. El sistema integra rutinas robóticas, una Raspberry Pi 4 conectada por Ethernet y una webcam Logitech C930e junto a un servidor en PC para realizar inspección visual por inteligencia artificial sobre el palet con piezas.

**Problema a resolver:**  
Realizar un sistema de control de calidad con camara, usando inteligencia artificial. Se debe verificar las piezas y bolitas de acero en el palet según el lote en la Estación 4 del Laboratorio CIM, evitando revisiones manuales lentas, adeams de la adaptacion del programa del robot SCORA ER-14.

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

Control de calidad por visión con IA en la Estación 4 del Lab. CIM (SCORA ER-14, Raspberry Pi 4, webcam C930e y Flask) para revisar las piezas del palet según el lote, activar señales de aprobado/desaprobado y guardar reportes.

Este proyecto **2026_2C_PPS_Control_Calidad_Con_IA_SANTAMARIA** (tipo **PPS**, **2026** **2C**) automatiza la revisión de piezas y bolitas en la Estación 4 del Laboratorio CIM, corrige los problemas previos de poner 0 bolitas en `JOB01`, los choques al hacer *home* y la visibilidad de las piezas mediante ajustes en ACL y OnShape, detección con YOLOv8/NCNN en Raspberry Pi 4 y un servidor en Flask. Está pensado para el laboratorio y la cátedra, permitiendo validar cada lote contra lo esperado, sacar señales por GPIO y guardar un registro con fotos y JSON.

### Problema
- **Contexto:** Estación 4 del Laboratorio CIM (FI-UNLZ) con el robot SCORA ER-14, el palet de piezas y una Raspberry Pi 4 (`192.168.10.3`).
- **Dolor principal:** Revisar las piezas a mano lleva tiempo y se presta a errores; además, `JOB01` no dejaba poner 0 bolitas, el robot chocaba al ir a *home* y la pieza de arriba tapaba parte de las bolitas.
- **Impacto:** Armados menos confiables, movimientos trabados o con choques y sin historial automático de cada inspección.

### Solución propuesta
- **Qué hace:**
  - Saca una foto a `1920x1080` cuando llega la señal del palet, la recorta a `1024x1024` y corre el modelo `best_1024_ncnn_model` para detectar `base_azul`, `base_verde`, `bolita`, `centro_azul` y `centro_verde`.
  - Pide la receta del lote a `server.py`, compara lo detectado con lo pedido y manda el resultado y las fotos a la PC.
  - Levanta `GPIO 17` (3.3 V) si está APROBADO o `GPIO 27` (3.3 V) si está DESAPROBADO, y guarda en `reportes/` el JSON, la foto cruda y la foto anotada.
  - Suma la app `Camara` para juntar fotos del dataset, el ajuste de *home* y `JOB01`, y dos piezas 3D retocadas en OnShape con 3° de inclinación.
- **Cómo lo hace:** Señal en `GPIO 22` → foto y recorte `1024x1024` en la Raspberry Pi 4 → detección NCNN y chequeo contra el lote en `server.py` → salida por `GPIO 17`/`27` y reporte guardado en la PC.
- **Valor diferencial:** Resuelve tanto la parte de visión y reportes como los detalles físicos y del robot (`JOB01`, *home* y piezas de 3°) que complicaban el proceso en la estación.

### Alcance
**Incluye:**
- Cambios en `JOB01`, arreglo del choque en *home* y modificación de 2 piezas 3D en OnShape (3°).
- Scripts de la Raspberry Pi (`main.py`, `menu.py`, `cliente_api.py`, `exportar_best.pt`), app `Camara`, servidor `server.py` y modelo `best_1024_ncnn_model`.

**No incluye (por ahora):**
- Conexión final con optoacopladores al PLC general (en las pruebas se simula la señal por GPIO).
- Integración completa de la señal robot → PLC → Raspberry Pi.

### Estado del proyecto
- **Madurez:** prototipo funcionando en estación.
- **Qué funciona hoy:** programa del robot `JOB01`, piezas 3D, conexión por Ethernet/SSH/VNC, captura con `Camara`, modelo de IA Con YoloV8, scripts en Pi y PC, salidas GPIO 17/27.

### Demo rápida
- Video: [video_demostracion.mp4](https://github.com/AlvaroSantamaria42/2026_2C_PPS_Control_Calidad_Con_IA_SANTAMARIA/blob/main/Multimedia/Video/video_demostracion.mp4)
- **Instrucciones express (2 minutos):**
  1) Conectar Raspberry Pi (`192.168.10.3`) y PC por Ethernet y arrancar `server.py` en la PC cargando el lote y las cantidades esperadas.
  2) Abrir `Control_Calidad_R4` en la Raspberry Pi, elegir la opción `1` y mandar el `1` a `GPIO 22` (o puentear con `GPIO 26` usando `pinctrl set 26 op dh`).
  3) Mirar si quedó APROBADO o DESAPROBADO, revisar los GPIO 17/27 y ver la carpeta nueva en `reportes/` de la PC.

---

## Descripción técnica
El sistema se reparte entre una **PC** (donde corre `server.py` para cargar el lote y las cantidades esperadas de `base_azul`, `base_verde`, `bolita`, `centro_azul` y `centro_verde`, y guardar lo que devuelve cada inspección) y una **Raspberry Pi 4** (`lab-robotica`, IP fija `192.168.10.3` por Ethernet, usuario y clave `admin`) con una **Logitech C930e**.  
En la Raspberry Pi (`/home/admin/Desktop/Laboratorio C.I.M/Control_Calidad_R4`), `menu.py` guarda en `configuracion.json` opciones como ventana de video, recorte, enfoque y modelo. Cuando toca revisar, `main.py` espera un `1` en `GPIO 22` (en pruebas se simula puenteando con `GPIO 26` y corriendo `pinctrl set 26 op dh`), pide la receta a la PC con `cliente_api.py`, saca una foto a `1920x1080`, la recorta a `1024x1024` y pasa la imagen por `best_1024_ncnn_model` (el `best.pt` entrenado en Roboflow/Colab con YOLOv8 y convertido a NCNN con `exportar_best.pt`). Si coincide con el lote, levanta `GPIO 17` (3.3 V); si no, `GPIO 27` (3.3 V), y manda el resultado y las fotos a `server.py` para que cree la carpeta en `reportes/` con `datos_inspeccion.json`, `cruda.jpg` y `anotada.jpg`.

---

## Arquitectura del sistema

**Entradas:**
- Señal de llegada del palet en `GPIO 22` (simulada en pruebas con `GPIO 26` usando `pinctrl set 26 op dh`; falta conectar vía optoacopladores al PLC).
- Foto tomada con la webcam Logitech C930e (`1920x1080`, recortada a `1024x1024`).
- Datos del lote (ID y cantidades esperadas) cargados en `server.py` y pedidos por GET.

**Procesamiento:**
- Robot SCORA ER-14 en la Estación 4 del Lab. CIM programado en ACL (`JOB01` y rutinas de movimiento/palet).
- Raspberry Pi 4 (`192.168.10.3`) corriendo `main.py`, `menu.py` y `cliente_api.py` con el modelo NCNN `best_1024_ncnn_model` (`1024x1024`).
- PC corriendo `server.py` para manejar el lote y guardar los reportes.

**Salidas:**
- `GPIO 17` en alto (3.3 V) si el lote queda APROBADO.
- `GPIO 27` en alto (3.3 V) si el lote queda DESAPROBADO.
- Envío POST a `server.py`, que arma en `reportes/` una carpeta con `datos_inspeccion.json`, `cruda.jpg` y `anotada.jpg`.

**Interfaz:**
- Consola de `server.py` en la PC, menú en terminal de `Control_Calidad_R4` (`menu.py`) en la Raspberry Pi, ventana de inspección y app `Camara` para sacar fotos del dataset (`fotos_dataset`).

---

## Instrucciones de uso

### Requisitos previos
- Cable Ethernet entre la PC y la Raspberry Pi 4 (`192.168.10.3`) en la misma red.
- Python 3 con las librerías necesarias para el servidor, el cliente y la inferencia con Ultralytics / NCNN.
- Webcam Logitech C930e conectada y la carpeta `best_1024_ncnn_model` en la Raspberry Pi.

### Instalación / Puesta en marcha
1) Bajar o clonar el repo y poner `server.py` en la PC y los scripts de control/visión en `/home/admin/Desktop/Laboratorio C.I.M/Control_Calidad_R4`.
2) Revisar la conexión Ethernet y entrar por SSH (`ssh admin@192.168.10.3`) o RealVNC (`192.168.10.3`, usuario `admin`, clave `admin`).
3) Iniciar `server.py` en la PC y abrir `Control_Calidad_R4` en la Raspberry Pi para hacer una prueba.

### Uso
- **Modo normal:** Levantar `server.py` en la PC, poner el ID del lote y las cantidades de `base_azul`, `base_verde`, `bolita`, `centro_azul` y `centro_verde` (`0` si no lleva bolitas). Después abrir `Control_Calidad_R4` en la Raspberry Pi, elegir la opción `1` (`Iniciar línea de producción (Esperar PLC)`) y esperar la señal en `GPIO 22`. Para cambiar de lote, tocar `ENTER` en la ventana de `server.py`.
- **Notas:** Mientras no estén puestos los optoacopladores al PLC, se puede probar uniendo `GPIO 22` con `GPIO 26` y corriendo `pinctrl set 26 op dh` en otra consola.

---

## Tecnologías utilizadas
- **Robótica / Control:** SCORA ER-14, ACL (`JOB01`), Raspberry Pi 4 (`192.168.10.3`, GPIO 17, 22, 26 y 27).
- **Electrónica:** Webcam Logitech C930e, GPIO de Raspberry Pi 4.
- **Programación:** Python (`main.py`, `menu.py`, `cliente_api.py`, `exportar_best.pt`, `server.py` y archivos de `Camara`), ACL.
- **Plataformas / Tools:** Git / GitLab, SSH, RealVNC, Roboflow, Google Colab.
- **IA:** Ultralytics YOLOv8

---

## Listado de componentes

| Componente | Cantidad | Modelo / Especificación | Función |
|---|---:|---|---|
| Robot | 1 | SCORA ER-14 (Estación 4, Lab. CIM) | Mover el palet, armar y correr rutinas ACL (`JOB01`) |
| Placa de control | 1 | Raspberry Pi 4 | Manejar la IA, sacar fotos, correr NCNN y usar GPIO |
| Webcam | 1 | Logitech C930e | Sacar fotos del palet (`1920x1080` y dataset) |
| PC | 1 | Equipo por Ethernet corriendo `server.py` | Cargar el lote y guardar los reportes |
| Piezas y bolitas | 1 set | `base_azul`, `base_verde`, `bolita`, `centro_azul`, `centro_verde` | Forman parte de la pieza a controlar |

---

## Planos
- Piezas 3D con inclinación de 3° en OnShape → `PLANOS`

---

## Fotos / Videos
- Captura con detecciones y estado APROBADO → ![Captura de inspección](https://github.com/AlvaroSantamaria42/2026_2C_PPS_Control_Calidad_Con_IA_SANTAMARIA/raw/main/Multimedia/Imagenes/Etapa_6.jpg)
- Video de prueba → [video_demostracion.mp4](https://github.com/AlvaroSantamaria42/2026_2C_PPS_Control_Calidad_Con_IA_SANTAMARIA/blob/main/Multimedia/Video/video_demostracion.mp4)

---

## Estructura del repositorio
- `CODIGO/` — Scripts y archivos del proyecto (`server.py`, códigos de la Pi, `Camara` y exportación NCNN).
- `MULTIMEDIA/` — Fotos y videos de la estación, pruebas y demo.
- `PLANOS/` — Diagramas y archivos CAD-3D.
- `INFORMES/` — Informe de la PPS (`Informe.pdf`) y Guia Roboflow.
- `Datasheet/` — Documentos consultados para el proyecto.

---

## Autor
**Santamaria, Alvaro** — 40.514.994  
Contacto: alvaro.santamaria42@gmail.com

---

## Licencia
Uso académico — Facultad de Ingeniería, Universidad Nacional de Lomas de Zamora (FI-UNLZ).

---

## Sistema de control de calidad por visión artificial en la Estación 4 del Lab. CIM (robot SCORA ER-14, Raspberry Pi 4, webcam C930e y servidor en Flask) para validar lotes de piezas, sacar señales por GPIO y guardar reportes con fotos y JSON.

**PPS — 2026_2C_PPS_Control_Calidad_Con_IA_SANTAMARIA — FI-UNLZ — 2026 2C — Santamaria**
