import os
import time
import threading
import cv2
from config import ANCHO_SENSOR, ALTO_SENSOR

# Silenciar salidas de depuracion en consola
os.environ["OPENCV_LOG_LEVEL"] = "OFF"

try:
    cv2.utils.logging.setLogLevel(cv2.utils.logging.LOG_LEVEL_SILENT)
except Exception:
    pass


class CamaraThread:
    """Lectura continua V4L2 en segundo plano para Raspberry Pi."""
    def __init__(self):
        self.cap = None
        self.ret = False
        self.frame = None
        self.corriendo = True
        self.pausado = False
        self.lock = threading.Lock()

        # 1. Escanear puertos /dev/videoX validos al iniciar
        self.camaras_disponibles = self._detectar_camaras()
        self.pos_actual = 0
        self.indice_activo = -1

        # 2. Conectar a la primera camara encontrada
        if self.camaras_disponibles:
            self._abrir_dispositivo(self.camaras_disponibles[0])

        # 3. Iniciar hilo de lectura continuo
        self.thread = threading.Thread(target=self._bucle_captura, daemon=True)
        self.thread.start()

    def _detectar_camaras(self, max_test=6):
        """En Linux las webcams USB suelen generar nodos en /dev/video0, video2, etc."""
        encontradas = []
        for idx in range(max_test):
            cap = cv2.VideoCapture(idx, cv2.CAP_V4L2)
            if cap.isOpened():
                ret, test = cap.read()
                if ret and test is not None:
                    encontradas.append(idx)
                cap.release()
        return encontradas

    def _abrir_dispositivo(self, idx):
        cap = cv2.VideoCapture(idx, cv2.CAP_V4L2)
        if cap.isOpened():
            # Forzar MJPG para alta tasa de cuadros en Raspberry Pi
            cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, ANCHO_SENSOR)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, ALTO_SENSOR)
            cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
            cap.set(cv2.CAP_PROP_AUTOFOCUS, 0)
            with self.lock:
                self.cap = cap
                self.indice_activo = idx
            return True
        return False

    def _bucle_captura(self):
        while self.corriendo:
            if self.pausado:
                time.sleep(0.04)
                continue

            with self.lock:
                cap_ref = self.cap

            if cap_ref and cap_ref.isOpened():
                ret, frame = cap_ref.read()
                if ret and frame is not None:
                    with self.lock:
                        self.frame = frame
                        self.ret = ret
                else:
                    time.sleep(0.01)
            else:
                time.sleep(0.04)

    def cambiar_camara(self):
        """Alterna entre los puertos USB detectados."""
        if len(self.camaras_disponibles) <= 1:
            return self.indice_activo

        self.pausado = True
        time.sleep(0.08)

        with self.lock:
            if self.cap and self.cap.isOpened():
                self.cap.release()
                self.cap = None
            self.frame = None
            self.ret = False

        self.pos_actual = (self.pos_actual + 1) % len(self.camaras_disponibles)
        nuevo_idx = self.camaras_disponibles[self.pos_actual]
        self._abrir_dispositivo(nuevo_idx)

        self.pausado = False
        return nuevo_idx

    def leer(self):
        with self.lock:
            if self.frame is not None:
                return self.ret, self.frame.copy()
            return False, None

    def set_prop(self, prop, valor):
        with self.lock:
            if self.cap and self.cap.isOpened():
                self.cap.set(prop, valor)

    def cerrar(self):
        self.corriendo = False
        if hasattr(self, 'thread') and self.thread.is_alive():
            self.thread.join(timeout=0.3)
        with self.lock:
            if self.cap and self.cap.isOpened():
                self.cap.release()
