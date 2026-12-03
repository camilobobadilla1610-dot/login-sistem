import tkinter as tk
from tkinter import ttk, messagebox

from usuarios import Usuario
from logica_negocio import LogicaNegocio


class VentanaLogin:
    """Construye la ventana gráfica y gestiona el inicio de sesión."""

    def __init__(self, raiz: tk.Tk):
        self.raiz = raiz
        self.raiz.title("Sistema de Login")
        self.raiz.geometry("520x390")
        self.raiz.resizable(False, False)

        self.logica = LogicaNegocio()
        self.var_correo = tk.StringVar()
        self.var_contrasenia = tk.StringVar()

        self._construir_interfaz()

    def _construir_interfaz(self) -> None:
        contenedor = ttk.Frame(self.raiz, padding=30)
        contenedor.pack(expand=True, fill="both")

        titulo = ttk.Label(
            contenedor,
            text="INICIO DE SESIÓN",
            font=("Arial", 18, "bold")
        )
        titulo.pack(pady=(12, 30))

        formulario = ttk.Frame(contenedor)
        formulario.pack()

        ttk.Label(
            formulario, text="Correo Electrónico:", font=("Arial", 11)
        ).grid(row=0, column=0, sticky="w", padx=(0, 12), pady=12)

        entrada_correo = ttk.Entry(
            formulario, textvariable=self.var_correo, width=30
        )
        entrada_correo.grid(row=0, column=1, pady=12)
        entrada_correo.focus()

        ttk.Label(
            formulario, text="Contraseña:", font=("Arial", 11)
        ).grid(row=1, column=0, sticky="w", padx=(0, 12), pady=12)

        entrada_contrasenia = ttk.Entry(
            formulario,
            textvariable=self.var_contrasenia,
            show="*",
            width=30
        )
        entrada_contrasenia.grid(row=1, column=1, pady=12)

        boton_ingresar = ttk.Button(contenedor, text="Ingresar", command=self.intentar_ingreso )
        boton_ingresar.pack(pady=28)

        self.raiz.bind("<Return>", lambda evento: self.intentar_ingreso())

    def intentar_ingreso(self) -> None:
        correo = self.var_correo.get().strip()
        contrasenia = self.var_contrasenia.get()

        if not correo or not contrasenia:
            messagebox.showwarning(
                "Campos vacíos", "Por favor, complete el correo y la contraseña."
            )
            return

        if not self.logica.validar_formato_correo(correo):
            messagebox.showerror(
                "Correo no válido", "Ingrese un correo electrónico válido."
            )
            return

        if not self.logica.validar_seguridad_contrasenia(contrasenia):
            messagebox.showerror(
                "Contraseña no válida",
                "La contraseña debe tener al menos 8 caracteres."
            )
            return

        usuario = Usuario(correo, contrasenia)

        if self.logica.verificar_credenciales(usuario):
            messagebox.showinfo(
                "Acceso correcto", f"Bienvenido, {usuario.correo}."
            )
            self.var_contrasenia.set("")
        else:
            messagebox.showerror(
                "Acceso denegado", "El correo o la contraseña son incorrectos."
            )
            self.var_contrasenia.set("")