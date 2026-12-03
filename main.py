import tkinter as tk
from interfaz import VentanaLogin

def main():
    ventana = tk.Tk()
    app = VentanaLogin(ventana)
    ventana.mainloop()

if __name__ == "__main__":
    main()