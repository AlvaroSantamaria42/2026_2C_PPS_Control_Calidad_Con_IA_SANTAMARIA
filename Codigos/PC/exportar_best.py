import os
import shutil
from ultralytics import YOLO

modelo = YOLO("best.pt")
resoluciones = [1024]

for res in resoluciones:
    print(f"\n================ Exportando a {res}x{res} ================")
    ruta_exportada = modelo.export(format="ncnn", imgsz=res)
 
    # carp  destino
    carpeta_destino = f"best_{res}_ncnn_model"
    
    # si la carp ya existia se borra
    if os.path.exists(carpeta_destino):
        shutil.rmtree(carpeta_destino)
        
    # renombra la carpeta
    os.rename(ruta_exportada, carpeta_destino)
    print(f"-> Listo: {carpeta_destino}/")

print("\nExportacion completada")