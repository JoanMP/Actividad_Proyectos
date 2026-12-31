import tkinter as tk
from tkinter import ttk, messagebox

import bd
import mainWindowIU


class LoginScreen(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.parent.geometry("450x250+700+400")
        self.pack(fill="both", expand=True)

        estilo = ttk.Style()
        estilo.configure("Login.TFrame", background="#E1F2F2")
        self.configure(style="Login.TFrame")

        filaInfo = bd.leer_datos_empresa()
        self.nombreEmpresa = filaInfo["nombre_empresa"]
        self.parent.title(self.nombreEmpresa + " - Inicio de sesión")

        self.crearCampos()

    def crearCampos(self):
        self.etiquetaTitulo = tk.Label(self, text=self.nombreEmpresa, bg ="#E1F2F2" ,font=("Segoe UI", 16, "bold"))
        self.etiquetaTitulo.pack(side="top", padx=10, pady=10)

        # Etiqueta y campo de entrada para el nombre de usuario
        self.etiquetaUsuario = tk.Label(self, text="Nombre de usuario:",bg ="#E1F2F2" )
        self.etiquetaUsuario.pack(pady=(10,2))

        self.entradaUsuario = ttk.Entry(self)
        self.entradaUsuario.pack(pady=(2,10))

        ###### para ahorrar tiempo durante testeo
        self.entradaUsuario.insert(0, "admin_chollos")
        #####

        # Etiqueta y campo de entrada para la contraseña
        self.etiquetaContra = tk.Label(self, text="Contraseña:", bg ="#E1F2F2")
        self.etiquetaContra.pack(pady=(10,2))
        self.entradaContra = ttk.Entry(self, show="*")
        self.entradaContra.pack(pady=(2,10))

        ###### para ahorrar tiempo durante testeo
        self.entradaContra.insert(0, "Clave0")
        #####

        # Botón de inicio de sesión
        login_button = tk.Button(self, text="Iniciar sesión", command= self.login, bg ="#E1F2F2" )
        login_button.pack(pady=10)

    def login(self):
        username = self.entradaUsuario.get().strip()
        password = self.entradaContra.get()

        if not username or not password:
            messagebox.showwarning("Aviso", "Introduce nombre de usuario y contraseña.")
            return

        user = bd.loginUsuario(username, password)

        if user:

            self.destroy()
            mainWindowIU.MainWindow(self.parent, user)


        else:
            messagebox.showerror("Error", "Nombre de usuario o contraseña incorrectos.")
            # Limpiar los campos de entrada
            self.entradaContra.delete(0, tk.END)