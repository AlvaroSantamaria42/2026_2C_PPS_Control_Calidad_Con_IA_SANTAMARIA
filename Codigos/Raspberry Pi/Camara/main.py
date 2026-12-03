import tkinter as tk
from camara import CamaraThread
from interfaz import CapturadorApp


def main():
    cam = CamaraThread()
    ventana = tk.Tk()
    app = CapturadorApp(ventana, cam)
    ventana.mainloop()


if __name__ == "__main__":
    main()
