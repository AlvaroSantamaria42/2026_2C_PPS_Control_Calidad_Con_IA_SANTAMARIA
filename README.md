![Logo Institucional](https://github.com/JonatanBogadoUNLZ/PPS-Jonatan-Bogado/blob/9952aac097aca83a1aadfc26679fc7ec57369d82/LOGO%20AZUL%20HORIZONTAL%20-%20fondo%20transparente.png)

# UNLZ — Facultad de Ingeniería (Plantilla de Proyecto)
## Ingeniería Mecatrónica — README + estructura estándar

Este repositorio es una **PLANTILLA**.  
Los estudiantes deben **usar este repo como base** (fork o “Use this template”) y **reemplazar los textos entre corchetes** `[ ... ]` con la información real de su proyecto.

---

## 📛 Naming del repositorio (OBLIGATORIO)

El nombre del repositorio debe seguir este esquema:

**`ANIO_CUATRIMESTRE_TIPO_PROYECTO_APELLIDOS`**

Donde:
- **ANIO**: año de cursada (ej. `2026`)
- **CUATRIMESTRE**: `1C` o `2C`
- **TIPO**: `PPS` o `PF` (Proyecto Final)
- **PROYECTO**: nombre corto *sin espacios* (recomendado: `kebab-case` o `CamelCase`)
- **APELLIDOS**: apellidos de integrantes separados por `_` (sin tildes, sin ñ)

✅ Ejemplos:
- `2026_1C_PPS_ComederoSmart_Salto_Vazquez`
- `2026_2C_PF_MecaChess_Duarte_Diaz`
- `2025_2C_PPS_Escaner3D_DalleRivePrieto_Labreniuk`

> Nota: GitHub **no permite** usar “/” en el nombre del repositorio.  
> Por eso se usa **TIPO = PPS o PF** como campo separado.

---

## 🧩 Cómo usar esta plantilla (estudiantes)

0) **Crear el repo con el nombre correcto (OBLIGATORIO)**  
   Esquema: `ANIO_CUATRIMESTRE_TIPO_PROYECTO_APELLIDOS`

1) Crear tu repositorio desde esta plantilla:
- Opción A (recomendada): **Use this template** → Create a new repository  
- Opción B: **Fork**

2) Editar este archivo `README.md` completando todos los campos `[ ... ]`.

3) Subir archivos a las carpetas correspondientes:
- Código en `CODIGO/`
- Planos y esquemas en `PLANOS/`
- Fotos / videos en `MULTIMEDIA/`
- Datasheets en `DATASHEET/`
- Informes en `INFORMES/`

---

## ✅ Checklist de entrega
- [x] Naming correcto del repo: `2026_2C_PPS_Control_Calidad_Con_IA_SANTAMARIA`
- [x] Título, autores, materia, **tipo (PPS/PF)**, año y cuatrimestre completos
- [x] Brief completo (one-liner + pitch + problema + solución + alcance + estado)
- [x] Instrucciones de uso reproducibles (otro puede correrlo)
- [x] Lista de componentes con cantidades y modelos
- [x] Esquemáticos/planos adjuntos en `PLANOS/`
- [x] Fotos / video demostración en `MULTIMEDIA/`
- [x] Informe PDF en `INFORMES/` (si aplica)

---

# Inspección de piezas con visión con Inteligencia Artificial — Robot SCORA ER-14

**Tipo:** PPS  
**Año:** 2026 — **Cuatrimestre:** 2C  

**Carrera:** Ingeniería Mecatrónica  
**Materia / Curso:** Práctica Profesional Supervisada (PPS)  
**Docente / Cátedra:** Ing. Cristian Lukaszewicz · Ing. Martin Gonzales · Ing. Nicolas Franco · Ing. Matias Hirak  
**Autor/es:** Santamaria, Alvaro — 40.514.994

---

## Introducción / Objetivo

**Contexto (2–4 líneas):**  
Práctica Profesional Supervisada realizada en el Laboratorio CIM de la Facultad de Ingeniería (UNLZ), en la Estación 4, sobre el robot manipulador SCORA ER-14. El sistema integra rutinas robóticas, una Raspberry Pi 4 con conexión Ethernet y una cámara webcam para realizar inspección visual por inteligencia artificial sobre el palet con piezas.

**Problema a resolver:**  
Realizar de forma sistemática y repetible la verificación de las piezas y bolitas de acero en el palet según la receta del lote en la Estación 4 del Laboratorio CIM, evitando revisiones manuales lentas, errores al poner 0 bolitas o colisiones y falta de visibilidad de las piezas en el encuadre.

**Objetivo general:**  
Implementar y documentar un sistema de control de calidad con visión por inteligencia artificial coordinado con la Estación 4 (SCORA ER-14) y una Raspberry Pi 4 conectada por red a una PC servidor.

**Objetivos específicos (opcional):**
- Ajustar el programa en ACL (`JOB01`) para permitir 0 bolitas de acero según la receta, evitar colisiones en el *home* y modificar en OnShape dos piezas 3D con una inclinación de 3 grados para mejorar la visibilidad ante la cámara.
- Entrenar un modelo de detección con Roboflow / YOLOv8 (`best.pt`) y exportarlo a formato NCNN (`best_1024_ncnn_model`) a resolución 1024x1024 para reconocer `base_azul`, `base_verde`, `bolita`, `centro_azul` y `centro_verde`.
- Implementar la comunicación por red (HTTP/REST vía `cliente_api.py` y `server.py`), señales GPIO en la Raspberry Pi y el guardado de reportes con imágenes y datos en JSON.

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
Sistema de inspección visual por inteligencia artificial en la Estación 4 del Laboratorio CIM (SCORA ER-14) con Raspberry Pi 4, cámara C930e y servidor Flask para validar piezas y bolitas según la receta del lote.

**Elevator pitch (30 segundos):**  
Este proyecto **Inspección de piezas con visión con Inteligencia Artificial — Robot SCORA ER-14** (tipo **PPS**, **2026** **2C**) resuelve **la verificación manual y la falta de trazabilidad o visibilidad en el control de piezas del palet en la Estación 4** mediante **detección con IA (YOLOv8 exportado a NCNN 1024x1024), coordinación en Raspberry Pi 4 y un servidor REST en Python/Flask**.  
Está orientado a **docentes, laboratorios de robótica y procesos de control de calidad en el Laboratorio CIM** y permite **verificar automáticamente el armado contra la receta del lote, activar señales de aprobado/desaprobado y registrar reportes con imágenes**.  
Se implementa con **SCORA ER-14 (ACL), Raspberry Pi 4, Logitech C930e, Roboflow, YOLOv8/NCNN, Python y Flask** y se valida mediante **pruebas en la Estación 4 del Laboratorio CIM con lotes de piezas, simulación de señal GPIO y guardado de reportes**.

### Problema
- **Contexto:** Estación 4 del Laboratorio CIM (FI-UNLZ) con robot SCORA ER-14, cinta/carrito/almacenamiento, palet con piezas impresas en 3D y Raspberry Pi 4 (`192.168.10.3`).
- **Dolor principal:** Revisión manual lenta o propensa a fallos, limitación previa en `JOB01` para operar con 0 bolitas, colisión en *home* y oclusión visual de las bolitas por la pieza superior.
- **Impacto:** Riesgo de lotes mal armados, recorridos poco fiables y falta de registro automático de cada inspección.

### Solución propuesta
- **Qué hace (features):**
  - Captura una imagen a 1920x1080 al recibir la señal de posición del palet, la recorta a 1024x1024 y ejecuta la inferencia con `best_1024_ncnn_model`.
  - Consulta la receta activa del lote a `server.py` (GET), compara las cantidades detectadas (`base_azul`, `base_verde`, `bolita`, `centro_azul`, `centro_verde`) y envía el resultado y las fotos (POST).
  - Activa las salidas GPIO de APROBADO (`GPIO 17`) o DESAPROBADO (`GPIO 27`) y guarda carpetas en `reportes/` con `datos_inspeccion.json`, `cruda.jpg` y `anotada.jpg`.
  - Incluye la aplicación `Camara` para armar el dataset (`fotos_dataset`) y ajustes de *home*/`JOB01` y piezas 3D en OnShape.
- **Cómo lo hace (alto nivel):** Señal de posición del palet (`GPIO 22`) → captura 1920x1080 y recorte 1024x1024 en Raspberry Pi 4 → inferencia NCNN y comparación con receta de `server.py` → salida GPIO 17/27 y envío de reporte a PC.
- **Valor diferencial:** Integra la modificación mecánica/ACL de la estación, captura dedicada para dataset, modelo NCNN optimizado a 1024x1024 en Raspberry Pi y trazabilidad automática por lote.

### Alcance
**Incluye:**
- Ajustes en programa ACL (`JOB01`), corrección de colisión en *home* y modificación de 2 piezas 3D en OnShape (inclinación de 3 grados).
- Scripts en Raspberry Pi (`main.py`, `menu.py`, `cliente_api.py`, `exportar_best.pt`), aplicación `Camara` (`main.py`, `cámara.py`, `config.py`, `interfaz.py`), servidor en PC (`server.py`) y modelo NCNN (`best_1024_ncnn_model`).

**No incluye (por ahora):**
- Conexión física definitiva con optoacopladores al PLC general (actualmente se prueba/simula la entrada por GPIO).
- Paso automático de la señal desde el robot al PLC y del PLC a la Raspberry Pi en la integración final de línea.

### Estado del proyecto
- **Madurez:** prototipo funcional / probado en estación
- **Qué funciona hoy:** Cambios en `JOB01` (soporte para 0 bolitas), corrección de colisión en *home*, piezas 3D inclinadas 3° en OnShape, conexión Ethernet/SSH/RealVNC a `192.168.10.3`, captura de dataset con `Camara`, entrenamiento en Roboflow/Colab y exportación a `best_1024_ncnn_model`, flujo `main.py` / `menu.py` / `cliente_api.py` / `server.py`, señales GPIO 17/27 y generación de reportes.
- **Próximos pasos:** Integrar la señal de llegada del palet desde el robot hacia el PLC y de ahí a la Raspberry Pi, e instalar optoacopladores para conectar las entradas y salidas al PLC general.

### Demo rápida
- **Video / GIF:** `MULTIMEDIA/[COMPLETAR: archivo_demo]`
- **Instrucciones express (2 minutos):**
  1) Conectar Raspberry Pi (`192.168.10.3`) y PC por Ethernet y ejecutar `server.py` en la PC cargando el ID del lote y las cantidades esperadas.
  2) Abrir el acceso directo `Control_Calidad_R4` en la Raspberry Pi, elegir la opción `1. Iniciar línea de producción (Esperar PLC)` y activar la señal en `GPIO 22` (o simular con `pinctrl set 26 op dh` conectado a `GPIO 22`).
  3) Verificar el estado APROBADO/DESAPROBADO, la activación de `GPIO 17` o `GPIO 27` y la carpeta generada en `reportes/` de la PC.

---

## Descripción técnica
El sistema opera entre una **PC** (con `server.py` escuchando por red para gestionar la receta del lote y recibir inspecciones) y una **Raspberry Pi 4** (`lab-robotica`, IP fija `192.168.10.3` por Ethernet, usuario/contraseña `admin`) con una **Webcam C930e Logitech**.  
Al iniciarse `Control_Calidad_R4` en la Raspberry Pi, `menu.py` gestiona la configuración y la guarda en `configuracion.json` (ventana de video, encuadre/recorte, enfoque y modelo). En el ciclo de `main.py`, al recibir un `1` lógico en `GPIO 22`, solicita la receta activa vía `cliente_api.py` (GET), captura a `1920x1080`, recorta a `1024x1024` y ejecuta la inferencia con `best_1024_ncnn_model` (exportado desde `best.pt` entrenado en Roboflow / Google Colab con GPU T4 y YOLOv8 mediante `exportar_best.pt`) para detectar `base_azul`, `base_verde`, `bolita`, `centro_azul` y `centro_verde`. Compara el conteo con la receta, habilita `GPIO 17` (3.3 V) para APROBADO o `GPIO 27` (3.3 V) para DESAPROBADO y envía por POST el resultado y las imágenes a `server.py`, que crea una carpeta en `reportes/` con `datos_inspeccion.json`, `cruda.jpg` y `anotada.jpg`.

---

## Arquitectura del sistema

**Entradas (sensores / señales):**
- Señal de posición del palet en `GPIO 22` de la Raspberry Pi (simulada en pruebas puenteando con `GPIO 26` mediante `pinctrl set 26 op dh`, pendiente de optoacopladores al PLC).
- Captura de imagen desde Webcam C930e Logitech (`1920x1080` recortada a `1024x1024`).
- Receta del lote (ID y cantidades esperadas de piezas/bolitas) ingresada en `server.py` y consultada por GET.

**Procesamiento / Control:**
- Robot SCORA ER-14 en Estación 4 del Laboratorio CIM programado en ACL (`JOB01` y rutinas de manipulación/posicionamiento).
- Raspberry Pi 4 (`192.168.10.3`) ejecutando `main.py`, `menu.py` y `cliente_api.py` con modelo NCNN `best_1024_ncnn_model` (1024x1024).
- PC ejecutando `server.py` para administrar el lote y registrar reportes.

**Salidas (actuadores / señales):**
- `GPIO 17` en alto (3.3 V) cuando el lote queda APROBADO.
- `GPIO 27` en alto (3.3 V) cuando el lote queda DESAPROBADO.
- Envío POST a `server.py` que guarda en `reportes/` la carpeta de la inspección con `datos_inspeccion.json`, `cruda.jpg` y `anotada.jpg`.

**Interfaz (si aplica):**
- Consola interactiva en PC (`server.py`) y terminal/menú en Raspberry Pi (`Control_Calidad_R4` / `menu.py`), más ventana de visualización de inspección y aplicación `Camara` para captura de dataset.

> (Opcional) Insertar diagrama:
![Diagrama de bloques](PLANOS/diagrama_bloques.png)

---

## Instrucciones de uso

### Requisitos previos
- Conexión Ethernet directa o en la misma red entre la PC y la Raspberry Pi 4 (`192.168.10.3`).
- Python 3 con dependencias de servidor/cliente, visión y Ultralytics/NCNN instalados según corresponda en PC y Raspberry Pi.
- Webcam C930e Logitech conectada y modelo exportado `best_1024_ncnn_model` disponible en la carpeta del proyecto en la Raspberry Pi.

### Instalación / Puesta en marcha
1) Descargar o clonar el repositorio y ubicar los scripts en sus carpetas correspondientes (`server.py` en la PC y los scripts de control/visión en `/home/admin/Desktop/Laboratorio C.I.M/Control_Calidad_R4` o en `CODIGO/` según corresponda).
2) Verificar la conexión Ethernet y el acceso por SSH (`ssh admin@192.168.10.3`) o RealVNC (`192.168.10.3`, usuario `admin`, contraseña `admin`).
3) Preparar el modelo `best_1024_ncnn_model` a partir de `best.pt` mediante `exportar_best.pt` si se actualiza el entrenamiento.
4) Iniciar `server.py` en la PC y abrir `Control_Calidad_R4` en la Raspberry Pi para validar un ciclo de inspección.

### Uso
- **Modo normal:** Ejecutar `server.py` en la PC, cargar el ID del lote y las cantidades de `base_azul`, `base_verde`, `bolita`, `centro_azul` y `centro_verde` (0 si no lleva bolitas); luego en la Raspberry Pi abrir `Control_Calidad_R4`, elegir opción `1` (`Iniciar línea de producción (Esperar PLC)`) y esperar la señal en `GPIO 22`. Para cambiar de lote en `server.py`, presionar `ENTER` en la ventana del servidor.
- **Calibración (si aplica):** Usar la opción `2` (`Configuración del sistema (Cámara e IA)`) o `menu.py` para ajustar video, encuadre/recorte, enfoque y modelo (guardado en `configuracion.json`), y usar la aplicación `Camara` (`/home/admin/Desktop/Laboratorio C.I.M/Camara`) para capturar fotos en `fotos_dataset` ajustando zoom, X/Y y enfoque.
- **Notas:** Para simular la llegada de señal del PLC sin optoacopladores aún, conectar `GPIO 22` con `GPIO 26` y ejecutar `pinctrl set 26 op dh` en otra terminal. La inferencia se realiza sobre recorte `1024x1024` a partir de captura `1920x1080` con `best_1024_ncnn_model`.

### Troubleshooting (opcional)
- **Problema:** No hay respuesta o falla la comunicación entre la PC y la Raspberry Pi (`192.168.10.3`) → **Solución:** Revisar el cable Ethernet, la configuración de red de la PC y `server.py` en ejecución; probar `ping 192.168.10.3` o `ssh admin@192.168.10.3`.
- **Problema:** El sistema queda en `ESPERANDO SENAL DEL PLC...` → **Solución:** Verificar el nivel lógico en `GPIO 22` (o el puente con `GPIO 26` y `pinctrl set 26 op dh` durante pruebas).

---

## Tecnologías utilizadas
- **Robótica / Control:** Robot SCORA ER-14, lenguaje ACL (`JOB01`), Raspberry Pi 4 (`192.168.10.3`, GPIO 17 / 22 / 26 / 27), OnShape (piezas 3D con inclinación de 3°).
- **Electrónica:** Webcam C930e Logitech, interfaz GPIO de Raspberry Pi 4 (pendiente optoacopladores hacia PLC).
- **Programación:** Python (`main.py`, `menu.py`, `cliente_api.py`, `exportar_best.pt`, `server.py`, y módulos de `Camara`), ACL.
- **Plataformas / Tools:** Git / GitLab, SSH, RealVNC, Roboflow, Google Colab (GPU T4).
- **IA (si aplica):** Ultralytics YOLOv8 (`best.pt`) exportado a NCNN (`best_1024_ncnn_model`, 1024x1024) para detección de `base_azul`, `base_verde`, `bolita`, `centro_azul` y `centro_verde`.

---

## Listado de componentes

| Componente | Cantidad | Modelo / Especificación | Función |
|---|---:|---|---|
| Robot manipulador | 1 | SCORA ER-14 (Estación 4, Lab. CIM) | Manipulación de palet, armado y rutinas ACL (`JOB01`) |
| Computadora de placa única | 1 | Raspberry Pi 4 (`192.168.10.3`, carcasa con ventilación) | Control de ciclo, captura, inferencia NCNN y GPIO |
| Cámara web | 1 | Logitech C930e | Captura de imágenes del palet (1920x1080 / dataset) |
| Estación de cómputo / servidor | 1 | PC (conexión Ethernet, `server.py`) | Gestión de receta del lote y recepción de reportes |
| Piezas y bolitas del palet | 1 set | `base_azul`, `base_verde`, `bolita`, `centro_azul`, `centro_verde` | Piezas inspeccionadas (incluye 2 piezas 3D ajustadas a 3° en OnShape) |

---

## Esquemáticos / Planos
- Diagrama de bloques / arquitectura → `PLANOS/[COMPLETAR: archivo]`
- Piezas 3D / planos de estación → `PLANOS/[COMPLETAR: archivo]`

---

## Fotos / Videos
- Estación 4 y flujo de etapas → `MULTIMEDIA/[COMPLETAR: archivo]`
- Captura de inspección APROBADO (`best_1024_ncnn_model`) → `MULTIMEDIA/[COMPLETAR: archivo]`
- Video demostración → `MULTIMEDIA/[COMPLETAR: archivo]` o `[COMPLETAR: link]`

---

## Estructura del repositorio
- `CODIGO/` — Código fuente del proyecto.
- `MULTIMEDIA/` — Imágenes y videos.
- `PLANOS/` — Esquemáticos y diagramas.
- `DATASHEET/` — Hojas de datos y especificaciones.
- `INFORMES/` — Informes, Gantt, manuales, PDFs.

---

## Autor
**Santamaria, Alvaro** — 40.514.994  
Contacto: alvaro.santamaria42@gmail.com

---

## Licencia
[COMPLETAR: Definir según la cátedra: MIT / uso académico / etc.]