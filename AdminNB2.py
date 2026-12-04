from tkinter import ttk, messagebox
import tkinter as tk

import bd
import mainWindowIU


class AdminNB2(ttk.Frame):
    def __init__(self, parent, mainWindow=None):
        super().__init__(parent, padding=10)
        self.mainWindow = mainWindow

        self.crearCampos()



    def crearCampos(self):
        self.frame = tk.Frame(self, bg="#EEF3F6", bd=1, relief="solid", padx= 200, pady=120)
        self.frame.pack(expand=True, fill="both")

        self.nombreLabel = tk.Label(self.frame, text="Nombre de la empresa:", bg="#EEF3F6")
        self.nombreLabel.grid(row=0, column=0, sticky="w", padx=20, pady=30)

        self.nombreEntrada = ttk.Entry(self.frame)
        self.nombreEntrada.grid(row=0, column=1, sticky="ew", padx=20, pady=30)

        self.direccionLabel = tk.Label(self.frame, text="Direccion de la empresa:", bg="#EEF3F6")
        self.direccionLabel.grid(row=1,column=0,sticky="w", padx=20, pady=30)

        self.direccionEntrada = ttk.Entry(self.frame)
        self.direccionEntrada.grid(row=1,column=1,sticky="ew", padx=20, pady=30)

        self.textoLabel = tk.Label(self.frame, text="Campo de texto informativo:", bg="#EEF3F6")
        self.textoLabel.grid(row=2, column=0, sticky="w", padx=20, pady=30)

        self.textoEntrada = tk.Entry(self.frame, width=30)
        self.textoEntrada.grid(row=2, column=1, sticky="ew", padx=20, pady=30, ipady=25)
        self.frame.columnconfigure(1, weight=1)

        self.botonGuardar = tk.Button(self.frame, text="Guardar cambios", command=self.guardarCambios, bg="#EEF3F6")
        self.botonGuardar.grid(row=3, column=1, padx=10, pady=30)

    def guardarCambios(self):
        nombre_nuevo = self.nombreEntrada.get().strip()
        direccion_nueva = self.direccionEntrada.get().strip()
        info_nueva = self.textoEntrada.get().strip()

        if not nombre_nuevo and not direccion_nueva and not info_nueva:
            messagebox.showwarning(
                "Sin cambios",
                "Escribe al menos en un campo para actualizar.",
            )
            return
        #leemos datos actuales
        datosActuales = bd.leer_datos_empresa()

        if nombre_nuevo:
            nombre_final = nombre_nuevo
        else:
            nombre_final = datosActuales["nombre_empresa"]

        if direccion_nueva:
            direccion_final = direccion_nueva
        else:
            direccion_final = datosActuales["direccion"]

        if info_nueva:
            info_final = info_nueva
        else:
            info_final = datosActuales["informacion_empresa"]

        bd.actualizar_datosEmpresaBD(nombre_final, direccion_final, info_final)
        mainWindowIU.MainWindow.refrescarDatosEmpresaIU(self.mainWindow)
        self.nombreEntrada.delete(0,"end")
        self.direccionEntrada.delete(0,"end")
        self.textoEntrada.delete(0,"end")
