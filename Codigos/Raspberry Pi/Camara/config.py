import os

# --- RUTAS ---
CARPETA_SALIDA = "fotos_dataset"
os.makedirs(CARPETA_SALIDA, exist_ok=True)

# --- CAMARA USB (V4L2) ---
ANCHO_SENSOR = 1920
ALTO_SENSOR = 1080
CALIDAD_JPEG = 95

# --- VALORES PREDETERMINADOS ---
ZOOM_DEF = 10       # 1.0x (rango: 10 a 30)
PAN_X_DEF = 50      # 50%
PAN_Y_DEF = 50      # 50%
ENFOQUE_DEF = 25    # Enfoque manual inicial

# --- TEMA OSCURO ---
COLOR_BG = "#0f172a"       # Fondo principal
COLOR_PANEL = "#1e293b"    # Panel derecho
COLOR_SURFACE = "#334155"  # Botones secundarios
COLOR_TEXT = "#f8fafc"     # Texto blanco
COLOR_MUTED = "#94a3b8"    # Texto secundario
COLOR_ACCENT = "#2563eb"   # Azul capturar
COLOR_SUCCESS = "#10b981"  # Verde confirmacion
