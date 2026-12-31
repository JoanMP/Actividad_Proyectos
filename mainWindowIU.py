import tkinter as tk
from tkinter import ttk

import AdminNB2
import AnunciosNB1
import ChollosNB2
import FavoritosNB4
import bd
import AdminNB1
import GraficaNB3


#from anuncios_tab import AnunciosTab


class MainWindow(ttk.Frame):
    def __init__(self, parent, usuario):
        super().__init__(parent, padding=10)
        self.parent = parent
        self.usuario = usuario
        self.datosEmpresa = bd.leer_datos_empresa()

        self.nombreEmpresa = self.datosEmpresa["nombre_empresa"]
        self.campoTexto = self.datosEmpresa["informacion_empresa"]
        self.direccion = self.datosEmpresa["direccion"]
        self.cif = self.datosEmpresa["cif_empresa"]
        self.telefono = self.datosEmpresa["telefono"]
        self.email = self.datosEmpresa["email"]


        self.parent.title(self.nombreEmpresa)
        self.parent.geometry("1400x800+200+100")
        self.pack(fill="both", expand=True)

        self.crearZonaSuperior(self.nombreEmpresa)
        self.crearVentanas()
        self.añadirVentanaAdmin()


    def crearZonaSuperior(self, nombre_empresa):
        frameZonaSuperior = ttk.Frame(self)
        frameZonaSuperior.pack(fill="x", pady = 10, padx=(0,11))
        #añadimos el nombre de la empresa a la izquierda
        frameIzquierdo = ttk.Frame(frameZonaSuperior)
        frameIzquierdo.pack(side="left", anchor='w',padx=(0,10))
        self.etiquetaNombre = ttk.Label(frameIzquierdo, text=nombre_empresa, font=("Segoe UI", 16, "bold"))
        self.etiquetaNombre.pack(anchor="w")

        self.etiquetaDireccion = ttk.Label(frameIzquierdo, text=self.direccion)
        self.etiquetaDireccion.pack(anchor="w")

        self.etiquetaContacto = ttk.Label(
            frameIzquierdo,
            text=f"CIF: {self.cif or ''}  |  Tel: {self.telefono or ''}  |  Email: {self.email or ''}",
        )
        self.etiquetaContacto.pack(anchor="w")


        self.etiquetaTexto = ttk.Label(frameZonaSuperior, text=self.campoTexto)
        self.etiquetaTexto.pack(side="left", padx=10, pady=10, expand=True)

        # añadimos otro contenedor en la zona superior para mostrar el usuario y el boton de cerrar sesion

        zona_usuario = tk.Frame(frameZonaSuperior, bg = "#EEF3F6", padx=10, pady=10, bd=1, relief="solid")
        zona_usuario.pack(side="right",anchor='e')


        nombreRol=tk.Label(zona_usuario, text= self.usuario.nombre_de_usuario + " - Rol: " + self.usuario.rol,  bg = "#eef2f6")
        nombreRol.pack(side="left",padx=10)

        botonSalir = tk.Button(zona_usuario, text="Cerrar sesión", bg = "#e2e8f0", command=self.cerrarSesion)
        botonSalir.pack(side="right")

    def crearVentanas(self):
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True)

        self.anunciosNB = AnunciosNB1.AnunciosNB1(self.notebook, self.usuario)
        self.chollosNB = ChollosNB2.ChollosNB2(self.notebook, self.usuario)
        self.graficaNB = GraficaNB3.GraficaNB3(self.notebook, self.usuario)
        self.favoritosNB = FavoritosNB4.FavoritosNB4(self.notebook, self.usuario)
        self.adminNB1 = AdminNB1.AdminNB1(self.notebook, self.usuario, self)
        self.adminNB2 = AdminNB2.AdminNB2(self.notebook, self.usuario, self)

        self.notebook.add(self.anunciosNB, text="Anuncios")
        self.notebook.add(self.chollosNB, text="Chollos")
        self.notebook.add(self.graficaNB, text="Gráfica")
        self.notebook.add(self.favoritosNB, text="Favoritos")

    def añadirVentanaAdmin(self):
        rol = self.usuario.rol
        if rol == "Admin":
            self.notebook.add(self.adminNB1, text="Logs BD")
            self.notebook.add(self.adminNB2, text="Editar texto")

    def cerrarSesion(self):
        self.destroy()
        self.parent.geometry("500x300")
        from loginScreenIU import LoginScreen
        LoginScreen(self.parent)

    def refrescarDatosEmpresaIU(self):
        datos = bd.leer_datos_empresa()
        self.datosEmpresa = datos
        self.nombreEmpresa = datos["nombre_empresa"]
        self.campoTexto = datos["informacion_empresa"]
        self.direccion= datos["direccion"]
        self.cif = datos["cif_empresa"]
        self.telefono = datos["telefono"]
        self.email = datos["email"]

        self.etiquetaNombre.config(text=self.nombreEmpresa)
        self.parent.title(self.nombreEmpresa)
        self.etiquetaTexto.config(text=self.campoTexto)
        self.etiquetaDireccion.config(text=self.direccion)
        self.etiquetaContacto.config(text=f"CIF: {self.cif or ''}  |  Tel: {self.telefono or ''}  |  Email: {self.email or ''}")