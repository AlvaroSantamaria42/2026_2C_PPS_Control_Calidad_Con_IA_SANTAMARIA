import os
os.environ["QT_LOGGING_RULES"] = "qt.qpa.*=false"

import cv2
import time
from datetime import datetime
from gpiozero import LED, DigitalInputDevice
from menu import iniciar_menu
from cliente_api import ClienteInspeccion

# Configuración de red
cliente_red = ClienteInspeccion(ip_servidor='192.168.0.18')

# Configuración de pines GPIO (Raspberry Pi)
pin_entrada = DigitalInputDevice(22, pull_up=False) 
pin_aprobado = LED(17)
pin_rechazado = LED(27)

while True:
    pin_aprobado.off()
    pin_rechazado.off()

    config = iniciar_menu()

    if not config:
        print("Cerrando programa.")
        break  

    print(f"\nIniciando motor de Inteligencia Artificial ({config['modelo']}) y cámara...")
    from ultralytics import YOLO
    model = YOLO(config['modelo']) 

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

    if config['autofoco']:
        cap.set(cv2.CAP_PROP_AUTOFOCUS, 1)
    else:
        cap.set(cv2.CAP_PROP_AUTOFOCUS, 0)
        cap.set(cv2.CAP_PROP_FOCUS, config['enfoque'])

    x_crop, y_crop = config['crop_x'], config['crop_y']
    w_crop, h_crop = config['crop_ancho'], config['crop_alto']

    # --- CALENTAMIENTO DEL MOTOR (WARM-UP) ---
    print("\nCalentando el motor NCNN para eliminar el delay inicial...")
    for _ in range(5): cap.read() 
    exito_warmup, frame_warmup = cap.read()
    if exito_warmup:
        frame_recortado = frame_warmup[y_crop:y_crop+h_crop, x_crop:x_crop+w_crop]
        model.predict(frame_recortado, conf=0.7, verbose=False)
    print("¡Motor IA listo al 100%! La primera pieza se leerá a máxima velocidad.")
    # -----------------------------------------

    estado_anterior_pin = False

    if config['mostrar_video']:
        print("Cámara lista. Presiona 'q' o 'm' en la ventana para volver al MENÚ.")
        cv2.namedWindow("Control de Calidad", cv2.WINDOW_NORMAL)
    else:
        print("Cámara lista en Modo Silencioso (Sin Video). PRESIONA 'Ctrl + C' PARA DETENER.")

    print("\nEsperando que el robot posicione el palet (Señal HIGH en pin 22)...")

    try:
        while cap.isOpened():
            exito, frame = cap.read()
            if not exito:
                break

            estado_actual_pin = pin_entrada.is_active

            if estado_actual_pin and not estado_anterior_pin:
                print("\n[ROBOT] Palet en posición.")
                
                receta = cliente_red.obtener_receta()
                piezas_a_buscar = receta['piezas_esperadas']
                print(f"[RED] Inspeccionando receta: {receta['id_pieza']}")
                
                for _ in range(3): cap.read()
                exito_foto, frame_foto = cap.read()
                
                if exito_foto:
                    frame_recortado = frame_foto[y_crop:y_crop+h_crop, x_crop:x_crop+w_crop]

                    t_inicio = time.time()
                    resultados = model.predict(frame_recortado, conf=0.7, verbose=False)
                    t_fin = time.time()
                    
                    tiempo_procesamiento_ms = int((t_fin - t_inicio) * 1000) 

                    conteo_actual = {}
                    detalles_piezas = []
                    
                    if resultados[0].boxes is not None:
                        for caja in resultados[0].boxes:
                            id_clase = int(caja.cls[0])
                            nombre_clase = model.names[id_clase]
                            confianza = float(caja.conf[0]) 
                            
                            conteo_actual[nombre_clase] = conteo_actual.get(nombre_clase, 0) + 1
                            detalles_piezas.append({
                                "pieza": nombre_clase,
                                "confiabilidad": round(confianza * 100, 2)
                            })

                    aprobado = True
                    for pieza, cantidad in piezas_a_buscar.items():
                        if conteo_actual.get(pieza, 0) != cantidad:
                            aprobado = False
                            break
                    if aprobado:
                        for pieza_detectada in conteo_actual:
                            if pieza_detectada not in piezas_a_buscar:
                                aprobado = False
                                break

                    estado_txt = "APROBADO" if aprobado else "DESAPROBADO"

                    if aprobado:
                        print(f"-> [RESULTADO] APROBADO en {tiempo_procesamiento_ms}ms. Enviando 3.3V al pin 17.")
                        pin_aprobado.on()
                        pin_rechazado.off()
                    else:
                        print(f"-> [RESULTADO] DESAPROBADO en {tiempo_procesamiento_ms}ms. Enviando 3.3V al pin 27.")
                        pin_rechazado.on()
                        pin_aprobado.off()

                    if config['mostrar_video']:
                        frame_plot = resultados[0].plot()
                        color = (0, 255, 0) if aprobado else (0, 0, 255)
                        cv2.putText(frame_plot, estado_txt, (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 3)
                        cv2.imshow("Control de Calidad", frame_plot)
                    else:
                        frame_plot = resultados[0].plot()

                    fecha_hora = datetime.now().strftime("%Y%m%d_%H%M%S")
                    cliente_red.enviar_reporte(
                        id_pieza=receta['id_pieza'],
                        estado=estado_txt,
                        esperado=piezas_a_buscar,
                        detalles_piezas=detalles_piezas,
                        fecha_hora=fecha_hora,
                        tiempo_ms=tiempo_procesamiento_ms,
                        frame_crudo=frame_recortado,
                        frame_anotado=frame_plot
                    )

            elif not estado_actual_pin and estado_anterior_pin:
                print("\n[ROBOT] Palet retirado. Apagando señales y esperando próximo ciclo...")
                pin_aprobado.off()
                pin_rechazado.off()

            if not estado_actual_pin:
                if config['mostrar_video']:
                    frame_vista = frame[y_crop:y_crop+h_crop, x_crop:x_crop+w_crop]
                    cv2.putText(frame_vista, "ESPERANDO SENAL DEL PLC...", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 165, 255), 2)
                    cv2.imshow("Control de Calidad", frame_vista)

            estado_anterior_pin = estado_actual_pin

            if config['mostrar_video']:
                tecla = cv2.waitKey(1) & 0xFF
                if tecla == ord("q") or tecla == ord("m"):
                    print("\nDeteniendo cámara y volviendo al menú...")
                    break
            else:
                cv2.waitKey(1)

    except KeyboardInterrupt:
        print("\nDetención manual detectada. Volviendo al menú principal...")
    
    finally:
        pin_aprobado.off()
        pin_rechazado.off()
        cap.release()
        cv2.destroyAllWindows()