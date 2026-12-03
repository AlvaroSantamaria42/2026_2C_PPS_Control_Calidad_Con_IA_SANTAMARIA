import json
import os
import cv2

ARCHIVO_CONFIG = "configuracion.json"

configuracion_sistema = {
    "modelo": "best_320_ncnn_model", 
    "mostrar_video": True,
    "crop_x": 448,        
    "crop_y": 28,          
    "crop_ancho": 1024,   
    "crop_alto": 1024,
    "autofoco": True,
    "enfoque": 0
}

def cargar_configuracion():
    global configuracion_sistema
    if os.path.exists(ARCHIVO_CONFIG):
        with open(ARCHIVO_CONFIG, 'r') as f:
            try:
                datos_guardados = json.load(f)
                configuracion_sistema.update(datos_guardados)
            except json.JSONDecodeError:
                guardar_configuracion()
    else:
        guardar_configuracion()

def guardar_configuracion():
    with open(ARCHIVO_CONFIG, 'w') as f:
        json.dump(configuracion_sistema, f, indent=4)

cargar_configuracion()

def menu_configuracion_camara():
    print("\nAbriendo cámara en Alta Resolución...")
    print("-> Ajustá la posición (X, Y), tamaño y foco arrastrando las barras.")
    print("-> Presioná 'q' o 'Enter' para GUARDAR y volver.")
    
    cap = cv2.VideoCapture(0) # Sin CAP_DSHOW para Linux
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)
    if not cap.isOpened():
        print("Error: No se pudo acceder a la cámara.")
        return

    ancho_real = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    alto_real = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    if configuracion_sistema["crop_ancho"] > ancho_real: configuracion_sistema["crop_ancho"] = ancho_real
    if configuracion_sistema["crop_alto"] > alto_real: configuracion_sistema["crop_alto"] = alto_real
    
    cv2.namedWindow("Ajuste en Vivo", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Ajuste en Vivo", 1280, 720)
    
    def nothing(val): pass
    cv2.createTrackbar("Posicion X", "Ajuste en Vivo", configuracion_sistema["crop_x"], ancho_real - 1, nothing)
    cv2.createTrackbar("Posicion Y", "Ajuste en Vivo", configuracion_sistema["crop_y"], alto_real - 1, nothing)
    cv2.createTrackbar("Ancho", "Ajuste en Vivo", configuracion_sistema["crop_ancho"], ancho_real, nothing)
    cv2.createTrackbar("Alto", "Ajuste en Vivo", configuracion_sistema["crop_alto"], alto_real, nothing)
    cv2.createTrackbar("1=AutoFoco 0=Manual", "Ajuste en Vivo", 1 if configuracion_sistema["autofoco"] else 0, 1, nothing)
    cv2.createTrackbar("Foco Manual", "Ajuste en Vivo", configuracion_sistema["enfoque"], 255, nothing)

    while True:
        exito, frame = cap.read()
        if not exito: break
            
        x = cv2.getTrackbarPos("Posicion X", "Ajuste en Vivo")
        y = cv2.getTrackbarPos("Posicion Y", "Ajuste en Vivo")
        w = cv2.getTrackbarPos("Ancho", "Ajuste en Vivo")
        h = cv2.getTrackbarPos("Alto", "Ajuste en Vivo")
        autofoco = cv2.getTrackbarPos("1=AutoFoco 0=Manual", "Ajuste en Vivo")
        enfoque = cv2.getTrackbarPos("Foco Manual", "Ajuste en Vivo")
        
        if w < 10: w = 10
        if h < 10: h = 10
        if x + w > ancho_real: x = ancho_real - w; cv2.setTrackbarPos("Posicion X", "Ajuste en Vivo", x)
        if y + h > alto_real: y = alto_real - h; cv2.setTrackbarPos("Posicion Y", "Ajuste en Vivo", y)
            
        if autofoco == 1: cap.set(cv2.CAP_PROP_AUTOFOCUS, 1)
        else: cap.set(cv2.CAP_PROP_AUTOFOCUS, 0); cap.set(cv2.CAP_PROP_FOCUS, enfoque)
            
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (ancho_real, y), (0, 0, 0), -1) 
        cv2.rectangle(overlay, (0, y + h), (ancho_real, alto_real), (0, 0, 0), -1) 
        cv2.rectangle(overlay, (0, y), (x, y + h), (0, 0, 0), -1) 
        cv2.rectangle(overlay, (x + w, y), (ancho_real, y + h), (0, 0, 0), -1) 
        frame_display = cv2.addWeighted(overlay, 0.7, frame, 0.3, 0)
        
        cv2.rectangle(frame_display, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.imshow("Ajuste en Vivo", frame_display)
        
        tecla = cv2.waitKey(1) & 0xFF
        if tecla == ord('q') or tecla == 13: 
            configuracion_sistema.update({"crop_x": x, "crop_y": y, "crop_ancho": w, "crop_alto": h, "autofoco": bool(autofoco), "enfoque": enfoque})
            guardar_configuracion()
            print("\n¡Configuración guardada en caché!")
            break
            
    cap.release()
    cv2.destroyAllWindows()

def menu_configuracion_sistema():
    while True:
        estado_video = "Activado" if configuracion_sistema["mostrar_video"] else "Desactivado"
        print("\n--- CONFIGURACIÓN DEL SISTEMA ---")
        print(f" 1 - Cambiar modelo (Actual: {configuracion_sistema['modelo']})")
        print(f" 2 - Mostrar video en vivo (Actual: {estado_video})")
        print(" 3 - Ajuste de cámara (Posición, tamaño y foco)")
        print(" 0 - Volver al menú")
        
        opcion = input("\nSeleccione una opción: ").strip()
        if opcion == '0': break
        elif opcion == '1':
            print("\n 1 - best.pt (Original)\n 2 - best_320_ncnn_model\n 3 - best_480_ncnn_model\n 4 - best_640_ncnn_model\n 5 - best_1024_ncnn_model")
            mod = input("Opción: ").strip()
            modelos = {'1': "best.pt", '2': "best_320_ncnn_model", '3': "best_480_ncnn_model", '4': "best_640_ncnn_model", '5': "best_1024_ncnn_model"}
            if mod in modelos:
                configuracion_sistema["modelo"] = modelos[mod]
                guardar_configuracion()
                print("Modelo actualizado.")
        elif opcion == '2':
            configuracion_sistema["mostrar_video"] = not configuracion_sistema["mostrar_video"]
            guardar_configuracion()
        elif opcion == '3': menu_configuracion_camara()

def iniciar_menu():
    while True:
        print("\n=== MENÚ PRINCIPAL (RASPBERRY PI) ===")
        print(" 1. Iniciar línea de producción (Esperar PLC)")
        print(" 2. Configuración del sistema (Cámara e IA)")
        print(" 0. Salir")
        
        opcion = input("\nOpción: ").strip()
        if opcion == '0': return None
        elif opcion == '2': menu_configuracion_sistema()
        elif opcion == '1':
            # Solo devolvemos la configuración, la receta ya no existe acá
            return configuracion_sistema