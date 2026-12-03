INSTALACION EN PC NUEVA

1. Tener Python instalado

2. Instalar librerias para "server.py"
- Ejecutar en consola:
  pip install flask
- Verificar con:
  python -c "import flask; print('OK')"

3. Instalar librerias para "exportar_best.py"
- Ejecutar en consola:
  pip install ultralytics
- Verificar con:
  python -c "from ultralytics import YOLO; print('OK')"

PUESTA EN MARCHA: SERVER EN PC Y RASPBERRY PI

1. Preparar red y abrir el servidor en la PC
- Conectar la PC y la Raspberry Pi por Ethernet.
- Abrir una terminal en la PC en la carpeta donde esta server.py.
- Ejecutar:
  python server.py
- Ingresar el ID del lote o pieza y elegir las piezas esperadas con sus cantidades.
- Dejar esa consola abierta.

2. Conectarse a la Raspberry Pi
- Por SSH desde la consola de la PC:
  ssh admin@192.168.10.3
  (contrasena: admin)
- O por RealVNC Viewer:
  conectar a 192.168.10.3 con usuario admin y contrasena admin.

3. Ir a la carpeta del proyecto en la Raspberry Pi
- Ejecutar en la terminal de la Raspberry Pi:
  cd "/home/admin/Desktop/Laboratorio C.I.M/Control_Calidad_R4"

4. Simular señal de entrada
- Puantear GPIO 22 con GPIO 26 y activar el pin en alto desde terminal:
  pinctrl set 26 op dh

5. Iniciar el programa en la Raspberry Pi
- Ejecutar el menu de configuracion o el script principal:
  python menu.py
