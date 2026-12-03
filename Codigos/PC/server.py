from flask import Flask, request, jsonify
import os
import json
from datetime import datetime
import threading
import logging

log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

app = Flask(__name__)

CLASES_DISPONIBLES = ["base_azul", "base_verde", "bolita", "centro_azul", "centro_verde"]

RECETA_ACTIVA = {
    "id_pieza": "LOTE-DEFAULT",
    "piezas_esperadas": {}
}

def configurar_receta_pc():
    print("\n=================================")
    print("  CONFIGURACIÓN DE LOTE EN PC")
    print("=================================")
    
    nuevo_id = input("\nIngrese el ID del Lote o Pieza (Ej: 5): ").strip()
    if nuevo_id:
        RECETA_ACTIVA["id_pieza"] = nuevo_id
        
    print("\n--- CONFIGURACIÓN DE PIEZAS ESPERADAS ---")
    for i, nombre in enumerate(CLASES_DISPONIBLES):
        print(f" {i + 1} - {nombre}")
    print(" 0 - Guardar receta y volver a escuchar la red")
    
    RECETA_ACTIVA["piezas_esperadas"] = {} 
    
    while True:
        seleccion = input("\nIngrese el NÚMERO de la pieza (o 0 para guardar): ").strip()
        if seleccion == '0':
            break
            
        try:
            num = int(seleccion)
            if 1 <= num <= len(CLASES_DISPONIBLES):
                pieza = CLASES_DISPONIBLES[num-1]
                cant = int(input(f"¿Cuántas '{pieza}' debe tener?: "))
                if cant > 0:
                    RECETA_ACTIVA["piezas_esperadas"][pieza] = cant
                    print(f"-> Agregado a la receta: {cant} x {pieza}")
            else:
                print("Error: Opción inválida.")
        except ValueError:
            print("Error: Ingrese un número válido.")
            
    print("\n=== NUEVA RECETA CARGADA EN EL SERVIDOR ===")
    print(json.dumps(RECETA_ACTIVA, indent=4))
    print("-> El servidor sigue escuchando. Presione ENTER en cualquier momento para cambiar de lote.")
    print("==================================================\n")

def hilo_menu_interactivo():
    while True:
        input() 
        configurar_receta_pc()

@app.route('/api/receta-activa', methods=['GET'])
def obtener_receta():
    return jsonify(RECETA_ACTIVA)

@app.route('/api/reporte', methods=['POST'])
def recibir_reporte():
    try:
        id_pieza = request.form.get('id_pieza', 'desconocido')
        estado = request.form.get('estado', 'desconocido')
        esperado_str = request.form.get('esperado', '{}')
        detalles_str = request.form.get('detalles_piezas', '[]')
        fecha_hora = request.form.get('fecha_hora', datetime.now().strftime("%Y%m%d_%H%M%S"))
        tiempo_ms = request.form.get('tiempo_ms', '0')

        nombre_carpeta = f"{fecha_hora}_{id_pieza}_{estado}"
        ruta_carpeta = os.path.join('reportes', nombre_carpeta)
        os.makedirs(ruta_carpeta, exist_ok=True)

        datos_reporte = {
            "id_lote": id_pieza,
            "estado": estado,
            "fecha_hora": fecha_hora,
            "ms": int(float(tiempo_ms)), 
            "esperado": json.loads(esperado_str),
            "detectado": json.loads(detalles_str) 
        }
        
        with open(os.path.join(ruta_carpeta, 'datos_inspeccion.json'), 'w') as f:
            json.dump(datos_reporte, f, indent=4)

        if 'imagen_cruda' in request.files:
            request.files['imagen_cruda'].save(os.path.join(ruta_carpeta, 'cruda.jpg'))
        if 'imagen_anotada' in request.files:
            request.files['imagen_anotada'].save(os.path.join(ruta_carpeta, 'anotada.jpg'))

        print(f"-> [OK] Reporte de Lote {id_pieza} recibido y guardado. (Inspección en {datos_reporte['ms']} ms)")
        return jsonify({"status": "ok"}), 200

    except Exception as e:
        print(f"Error procesando reporte: {e}")
        return jsonify({"status": "error", "mensaje": str(e)}), 500

if __name__ == '__main__':
    os.makedirs('reportes', exist_ok=True)
    configurar_receta_pc()
    
    hilo = threading.Thread(target=hilo_menu_interactivo, daemon=True)
    hilo.start()
    
    app.run(host='0.0.0.0', port=5000, debug=False)