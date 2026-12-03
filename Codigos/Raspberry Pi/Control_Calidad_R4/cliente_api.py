import requests
import time
import cv2
import json

class ClienteInspeccion:
    def __init__(self, ip_servidor, puerto=5000):
        self.url_base = f"http://{ip_servidor}:{puerto}/api"

    def obtener_receta(self):
        url = f"{self.url_base}/receta-activa"
        while True:
            try:
                respuesta = requests.get(url, timeout=3)
                if respuesta.status_code == 200:
                    return respuesta.json()
                else:
                    print(f"[RED] Error del servidor: HTTP {respuesta.status_code}")
            except requests.exceptions.RequestException:
                print("[RED] Falla de conexión con la PC. Reintentando en 1s para bloquear al PLC...")
            
            time.sleep(1)

    def enviar_reporte(self, id_pieza, estado, esperado, detalles_piezas, fecha_hora, tiempo_ms, frame_crudo, frame_anotado):
        url = f"{self.url_base}/reporte"
        
        _, cruda_jpg = cv2.imencode('.jpg', frame_crudo)
        _, anotada_jpg = cv2.imencode('.jpg', frame_anotado)

        datos = {
            'id_pieza': id_pieza,
            'estado': estado,
            'esperado': json.dumps(esperado),
            'detalles_piezas': json.dumps(detalles_piezas), 
            'fecha_hora': fecha_hora,
            'tiempo_ms': int(tiempo_ms) 
        }

        archivos = {
            'imagen_cruda': ('cruda.jpg', cruda_jpg.tobytes(), 'image/jpeg'),
            'imagen_anotada': ('anotada.jpg', anotada_jpg.tobytes(), 'image/jpeg')
        }

        try:
            respuesta = requests.post(url, data=datos, files=archivos, timeout=5)
            if respuesta.status_code == 200:
                print("[RED] Reporte e imágenes subidas con éxito a la PC.")
        except requests.exceptions.RequestException as e:
            print(f"[RED] Advertencia: No se pudo subir el reporte a la PC ({e})")