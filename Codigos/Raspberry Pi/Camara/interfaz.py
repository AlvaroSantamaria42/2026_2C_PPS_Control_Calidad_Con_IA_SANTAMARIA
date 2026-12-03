import os
import glob
import subprocess
import tkinter as tk
from tkinter import ttk, messagebox
import cv2
from PIL import Image, ImageTk

import config


class CapturadorApp:
    def __init__(self, root, camara):
        self.root = root
        self.cam = camara
        self.root.title("Camara")
        self.root.geometry("1100x740")
        self.root.minsize(960, 660)
        self.root.resizable(True, True)
        self.root.configure(bg=config.COLOR_BG)

        self.ultimo_cuadro_guardable = None

        # Historial de fotos guardadas
        fotos = sorted(glob.glob(os.path.join(config.CARPETA_SALIDA, "foto_*.jpg")))
        self.contador = len(fotos)
        self.ruta_ultima_foto = fotos[-1] if fotos else None

        self.crear_interfaz()

        # Atajos
        self.root.bind("<space>", lambda e: self.capturar_foto())
        self.root.bind("<Escape>", lambda e: self.cerrar_app())
        self.root.protocol("WM_DELETE_WINDOW", self.cerrar_app)

        if self.ruta_ultima_foto:
            self.actualizar_miniatura(self.ruta_ultima_foto)

        self.actualizar_video()

    def crear_interfaz(self):
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=0)

        # Contenedor del Video
        self.frame_video_container = tk.Frame(self.root, bg=config.COLOR_BG)
        self.frame_video_container.grid(row=0, column=0, sticky="nsew", padx=14, pady=14)

        self.label_video = tk.Label(self.frame_video_container, bg="#000000", bd=2, relief="solid")
        self.label_video.place(relx=0.5, rely=0.5, anchor="center")

        # Panel de Control Derecho
        self.panel_control = tk.Frame(self.root, bg=config.COLOR_PANEL, width=380, padx=16, pady=16)
        self.panel_control.grid(row=0, column=1, sticky="nsew", padx=(0, 14), pady=14)
        self.panel_control.pack_propagate(False)

        # Fila Camara Activa / Selector
        frame_cam_status = tk.Frame(self.panel_control, bg=config.COLOR_PANEL)
        frame_cam_status.pack(fill=tk.X, pady=(0, 10))

        num_cam = f"Camara {self.cam.indice_activo}" if self.cam.indice_activo != -1 else "Sin camara"
        self.lbl_cam_status = tk.Label(
            frame_cam_status, text=num_cam,
            font=("Segoe UI", 9, "bold"), bg=config.COLOR_PANEL, fg=config.COLOR_MUTED
        )
        self.lbl_cam_status.pack(side=tk.LEFT)

        self.btn_switch_cam = tk.Button(
            frame_cam_status, text="Cambiar camara",
            bg=config.COLOR_SURFACE, fg=config.COLOR_TEXT, font=("Segoe UI", 8, "bold"),
            relief="flat", cursor="hand2", command=self.rotar_camara
        )
        self.btn_switch_cam.pack(side=tk.RIGHT)
# Boton Disparador
        self.btn_capturar = tk.Button(
            self.panel_control, text="CAPTURAR FOTO\n[ ESPACIO ]",
            bg=config.COLOR_ACCENT, fg="white", activebackground="#1d4ed8",
            activeforeground="white", font=("Segoe UI", 12, "bold"),
            height=2, relief="flat", cursor="hand2", command=self.capturar_foto
        )
        self.btn_capturar.pack(fill=tk.X, pady=(0, 6))

        self.lbl_contador = tk.Label(
            self.panel_control, text=f"Fotos en dataset: {self.contador}",
            font=("Segoe UI", 11, "bold"), bg=config.COLOR_PANEL, fg=config.COLOR_SUCCESS
        )
        self.lbl_contador.pack(pady=(0, 8))

        # --- SECCION ZOOM ---
        frame_zoom = tk.LabelFrame(
            self.panel_control, text=" Zoom ",
            font=("Segoe UI", 9, "bold"), bg=config.COLOR_PANEL, fg=config.COLOR_MUTED,
            padx=10, pady=6
        )
        frame_zoom.pack(fill=tk.X, pady=(0, 8))

        # Zoom
        f_z = tk.Frame(frame_zoom, bg=config.COLOR_PANEL)
        f_z.pack(fill=tk.X, pady=(2, 0))
        tk.Label(f_z, text="Nivel Zoom:", font=("Segoe UI", 8), bg=config.COLOR_PANEL, fg=config.COLOR_TEXT).pack(side=tk.LEFT)
        self.lbl_val_zoom = tk.Label(f_z, text="1.0x", font=("Segoe UI", 8, "bold"), bg=config.COLOR_PANEL, fg=config.COLOR_SUCCESS)
        self.lbl_val_zoom.pack(side=tk.LEFT, padx=6)
        tk.Button(f_z, text="? Predeterminado", bg=config.COLOR_SURFACE, fg=config.COLOR_TEXT, font=("Segoe UI", 7),
                  relief="flat", cursor="hand2", command=lambda: self.slider_zoom.set(config.ZOOM_DEF)).pack(side=tk.RIGHT)

        self.slider_zoom = tk.Scale(
            frame_zoom, from_=10, to=30, orient=tk.HORIZONTAL, showvalue=False,
            bg=config.COLOR_PANEL, fg=config.COLOR_TEXT, troughcolor=config.COLOR_SURFACE,
            highlightthickness=0, command=self._actualizar_val_zoom
        )
        self.slider_zoom.set(config.ZOOM_DEF)
        self.slider_zoom.pack(fill=tk.X, pady=(0, 4))

        # Pan X
        f_px = tk.Frame(frame_zoom, bg=config.COLOR_PANEL)
        f_px.pack(fill=tk.X, pady=(2, 0))
        tk.Label(f_px, text="Desplazamiento X:", font=("Segoe UI", 8), bg=config.COLOR_PANEL, fg=config.COLOR_TEXT).pack(side=tk.LEFT)
        self.lbl_val_pan_x = tk.Label(f_px, text="50%", font=("Segoe UI", 8, "bold"), bg=config.COLOR_PANEL, fg=config.COLOR_SUCCESS)
        self.lbl_val_pan_x.pack(side=tk.LEFT, padx=6)
        tk.Button(f_px, text="? Predeterminado", bg=config.COLOR_SURFACE, fg=config.COLOR_TEXT, font=("Segoe UI", 7),
                  relief="flat", cursor="hand2", command=lambda: self.slider_pan_x.set(config.PAN_X_DEF)).pack(side=tk.RIGHT)

        self.slider_pan_x = tk.Scale(
            frame_zoom, from_=0, to=100, orient=tk.HORIZONTAL, showvalue=False,
            bg=config.COLOR_PANEL, fg=config.COLOR_TEXT, troughcolor=config.COLOR_SURFACE,
            highlightthickness=0, command=self._actualizar_val_pan_x
        )
        self.slider_pan_x.set(config.PAN_X_DEF)
        self.slider_pan_x.pack(fill=tk.X, pady=(0, 4))
# Pan Y
        f_py = tk.Frame(frame_zoom, bg=config.COLOR_PANEL)
        f_py.pack(fill=tk.X, pady=(2, 0))
        tk.Label(f_py, text="Desplazamiento Y:", font=("Segoe UI", 8), bg=config.COLOR_PANEL, fg=config.COLOR_TEXT).pack(side=tk.LEFT)
        self.lbl_val_pan_y = tk.Label(f_py, text="50%", font=("Segoe UI", 8, "bold"), bg=config.COLOR_PANEL, fg=config.COLOR_SUCCESS)
        self.lbl_val_pan_y.pack(side=tk.LEFT, padx=6)
        tk.Button(f_py, text="? Predeterminado", bg=config.COLOR_SURFACE, fg=config.COLOR_TEXT, font=("Segoe UI", 7),
                  relief="flat", cursor="hand2", command=lambda: self.slider_pan_y.set(config.PAN_Y_DEF)).pack(side=tk.RIGHT)

        self.slider_pan_y = tk.Scale(
            frame_zoom, from_=0, to=100, orient=tk.HORIZONTAL, showvalue=False,
            bg=config.COLOR_PANEL, fg=config.COLOR_TEXT, troughcolor=config.COLOR_SURFACE,
            highlightthickness=0, command=self._actualizar_val_pan_y
        )
        self.slider_pan_y.set(config.PAN_Y_DEF)
        self.slider_pan_y.pack(fill=tk.X, pady=(0, 2))

        # --- SECCION AJUSTES ---
        frame_ajustes = tk.LabelFrame(
            self.panel_control, text=" Ajustes ",
            font=("Segoe UI", 9, "bold"), bg=config.COLOR_PANEL, fg=config.COLOR_MUTED,
            padx=10, pady=6
        )
        frame_ajustes.pack(fill=tk.X, pady=(0, 8))

        f_foc = tk.Frame(frame_ajustes, bg=config.COLOR_PANEL)
        f_foc.pack(fill=tk.X, pady=(2, 0))
        tk.Label(f_foc, text="Enfoque:", font=("Segoe UI", 8), bg=config.COLOR_PANEL, fg=config.COLOR_TEXT).pack(side=tk.LEFT)
        self.lbl_val_enfoque = tk.Label(f_foc, text=str(config.ENFOQUE_DEF), font=("Segoe UI", 8, "bold"), bg=config.COLOR_PANEL, fg=config.COLOR_SUCCESS)
        self.lbl_val_enfoque.pack(side=tk.LEFT, padx=6)
        tk.Button(f_foc, text="? Predeterminado", bg=config.COLOR_SURFACE, fg=config.COLOR_TEXT, font=("Segoe UI", 7),
                  relief="flat", cursor="hand2", command=lambda: self.slider_enfoque.set(config.ENFOQUE_DEF)).pack(side=tk.RIGHT)

        self.slider_enfoque = tk.Scale(
            frame_ajustes, from_=0, to=255, orient=tk.HORIZONTAL, showvalue=False,
            bg=config.COLOR_PANEL, fg=config.COLOR_TEXT, troughcolor=config.COLOR_SURFACE,
            highlightthickness=0, command=self._actualizar_val_enfoque
        )
        self.slider_enfoque.set(config.ENFOQUE_DEF)
        self.slider_enfoque.pack(fill=tk.X, pady=(0, 6))

        # Boton Abrir Carpeta
        tk.Button(
            frame_ajustes, text="Abrir Carpeta de Fotos",
            bg=config.COLOR_SURFACE, fg=config.COLOR_TEXT, font=("Segoe UI", 8, "bold"),
            relief="flat", cursor="hand2", command=self.abrir_carpeta
        ).pack(fill=tk.X, pady=(2, 2))
# --- SECCION ULTIMA FOTO (MINIATURA) ---
        frame_thumb = tk.Frame(self.panel_control, bg="#111827", bd=1, relief="solid", padx=6, pady=6)
        frame_thumb.pack(fill=tk.BOTH, expand=True, side=tk.BOTTOM, pady=(4, 0))

        self.lbl_thumbnail = tk.Label(frame_thumb, bg="#000000")
        self.lbl_thumbnail.pack(expand=True, fill=tk.BOTH)

    def _actualizar_val_zoom(self, val):
        self.lbl_val_zoom.config(text=f"{float(val)/10:.1f}x")

    def _actualizar_val_pan_x(self, val):
        self.lbl_val_pan_x.config(text=f"{int(float(val))}%")

    def _actualizar_val_pan_y(self, val):
        self.lbl_val_pan_y.config(text=f"{int(float(val))}%")

    def _actualizar_val_enfoque(self, val):
        v = int(float(val))
        self.lbl_val_enfoque.config(text=str(v))
        self.cam.set_prop(cv2.CAP_PROP_FOCUS, v)

    def abrir_carpeta(self):
        ruta = os.path.abspath(config.CARPETA_SALIDA)
        try:
            subprocess.run(["xdg-open", ruta])
        except Exception:
            subprocess.run(["pcmanfm", ruta])

    def rotar_camara(self):
        if len(self.cam.camaras_disponibles) <= 1:
            messagebox.showinfo("Aviso", "No se encontraron otras camaras USB.")
            return
        idx = self.cam.cambiar_camara()
        self.lbl_cam_status.config(text=f"Camara {idx}")

    def actualizar_miniatura(self, ruta_imagen):
        try:
            img = Image.open(ruta_imagen)
            img = img.resize((170, 170), Image.Resampling.LANCZOS)
            img_tk = ImageTk.PhotoImage(img)
            self.lbl_thumbnail.img_tk = img_tk
            self.lbl_thumbnail.configure(image=img_tk)
        except Exception:
            pass

    def capturar_foto(self):
        if self.ultimo_cuadro_guardable is not None:
            nombre = os.path.join(config.CARPETA_SALIDA, f"foto_{self.contador:04d}.jpg")
            cv2.imwrite(nombre, self.ultimo_cuadro_guardable, [int(cv2.IMWRITE_JPEG_QUALITY), config.CALIDAD_JPEG])
            self.contador += 1
            self.lbl_contador.config(text=f"Fotos en dataset: {self.contador}")

            self.actualizar_miniatura(nombre)

            self.btn_capturar.config(bg=config.COLOR_SUCCESS)
            self.root.after(80, lambda: self.btn_capturar.config(bg=config.COLOR_ACCENT))

    def actualizar_video(self):
        ret, frame = self.cam.leer()
        if ret and frame is not None:
            alto, ancho = frame.shape[:2]

            factor_zoom = self.slider_zoom.get() / 10.0
            lado_maximo = min(alto, ancho)
            lado = int(lado_maximo / factor_zoom)
            lado = max(100, min(lado, lado_maximo))

            rango_x = ancho - lado
            rango_y = alto - lado

            pct_x = self.slider_pan_x.get() / 100.0
            pct_y = self.slider_pan_y.get() / 100.0

            inicio_x = max(0, min(int(rango_x * pct_x), ancho - lado))
            inicio_y = max(0, min(int(rango_y * pct_y), alto - lado))

            cuadro_1_1 = frame[inicio_y:inicio_y + lado, inicio_x:inicio_x + lado]
            self.ultimo_cuadro_guardable = cuadro_1_1

            w_disp = self.frame_video_container.winfo_width()
            h_disp = self.frame_video_container.winfo_height()
            tamano_preview = min(w_disp, h_disp) - 10
            if tamano_preview < 150:
                tamano_preview = 520

            cuadro_preview = cv2.resize(cuadro_1_1, (tamano_preview, tamano_preview))
            cuadro_rgb = cv2.cvtColor(cuadro_preview, cv2.COLOR_BGR2RGB)

            img = Image.fromarray(cuadro_rgb)
            img_tk = ImageTk.PhotoImage(image=img)

            self.label_video.img_tk = img_tk
            self.label_video.configure(image=img_tk)

        self.root.after(16, self.actualizar_video)

    def cerrar_app(self):
        self.cam.cerrar()
        self.root.destroy()
