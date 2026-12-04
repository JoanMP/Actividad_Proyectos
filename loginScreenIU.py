import tkinter as tk
from tkinter import ttk, messagebox

import bd
import mainWindowIU


class LoginScreen(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.parent.geometry("500x300+700+400")
        self.pack(fill="both", expand=True)

        filaInfo = bd.leer_datos_empresa()
        self.infoEmpresa = filaInfo["informacion_empresa"]
        nombreEmpresa = filaInfo["nombre_empresa"]
        self.parent.title(nombreEmpresa + " - Inicio de sesión")

        self.crearCampos()

    def crearCampos(self):
        self.etiquetaTitulo = ttk.Label(self, text="CazaChollos Motor S.L.", font=("Segoe UI", 16, "bold"))
        self.etiquetaTitulo.pack(side="top", padx=10, pady=10)


        ttk.Label(self, text=self.infoEmpresa).pack(pady=10)

        # Etiqueta y campo de entrada para el nombre de usuario
        ttk.Label(self, text="Nombre de usuario:").pack(pady=(10,2))
        self.username_entry = ttk.Entry(self)
        self.username_entry.pack(pady=(2,10))

        self.username_entry.insert(0, "admin_chollos")  # para ahorrar tiempo durante testeo

        # Etiqueta y campo de entrada para la contraseña
        ttk.Label(self, text="Contraseña:").pack(pady=(10,2))
        self.password_entry = ttk.Entry(self, show="*")
        self.password_entry.pack(pady=(2,10))

        self.password_entry.insert(0, "Clave0") #para ahorrar tiempo durante testeo

        # Botón de inicio de sesión
        login_button = ttk.Button(self, text="Iniciar sesión", command=self.login)
        login_button.pack(pady=10)

    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showwarning("Aviso", "Introduce nombre de usuario y contraseña.")
            return

        user = bd.loginUsuario(username, password)

        if user:
            #messagebox.showinfo("Éxito", "Bienvenido, " + user.nombre_de_usuario + "!")
            # Aquí puedes agregar la lógica para abrir la ventana principal de la aplicación
            # Por ejemplo: self.parent.destroy() y abrir otra ventana.
            self.destroy()
            mainWindowIU.MainWindow(self.parent, user)


        else:
            messagebox.showerror("Error", "Nombre de usuario o contraseña incorrectos.")
            # Limpiar los campos de entrada
            self.password_entry.delete(0, tk.END)