from tkinter import ttk, messagebox
import tkinter as tk

import bd
import mainWindowIU


class AdminNB2(ttk.Frame):
    def __init__(self, parent, usuario, mainWindow=None):
        super().__init__(parent, padding=10)
        self.mainWindow = mainWindow
        self.crearTitulo()
        self.crearCampos()
        self.usuario = usuario

    def crearTitulo(self):
        frameTitulo = tk.Frame(self, bg="#E1F2F2", bd=1, relief="solid", padx=10, pady=10)
        frameTitulo.pack(fill="x", side="top", pady=5)

        etiquetaTitulo = tk.Label(
            frameTitulo,
            text="Editar campos de texto",
            bg="#E1F2F2",
            font=("Segoe UI", 14, "bold"),
        )
        etiquetaTitulo.pack(side="left", expand=True, pady=5, padx=5)

    def crearCampos(self):
        frame = tk.Frame(self, bg="#EEF3F6", bd=1, relief="groove", padx=120, pady=40)
        frame.pack(expand=True, fill="both", pady=10)

        # 6 columnas de igual peso para poder dividir la fila en 2 (3+3), 3 (2+2+2) o 1 (6)
        for col in range(6):
            frame.columnconfigure(col, weight=1, uniform="grupo")

        # Reparte el espacio vertical sobrante debajo de cada línea de campos
        # y empuja el botón de guardar hasta abajo
        for fila in (1, 3, 5):
            frame.rowconfigure(fila, weight=1)

        # --- FILA 0: Nombre y Dirección (80 px de separación entre columnas) ---
        tk.Label(frame, text="Nombre de la empresa:", bg="#EEF3F6").grid(
            row=0, column=0, columnspan=3, sticky="w", padx=(0, 40), pady=(10, 5)
        )
        self.nombreEntrada = ttk.Entry(frame)
        self.nombreEntrada.grid(
            row=1, column=0, columnspan=3, sticky="new", padx=(0, 40), pady=(0, 20)
        )

        tk.Label(frame, text="Dirección de la empresa:", bg="#EEF3F6").grid(
            row=0, column=3, columnspan=3, sticky="w", padx=(40, 0), pady=(10, 5)
        )
        self.direccionEntrada = ttk.Entry(frame)
        self.direccionEntrada.grid(
            row=1, column=3, columnspan=3, sticky="new", padx=(40, 0), pady=(0, 20)
        )

        # FILA 1: CIF, Teléfono y Email
        tk.Label(frame, text="CIF:", bg="#EEF3F6").grid(
            row=2, column=0, columnspan=2, sticky="w", padx=(0, 40), pady=(5, 5)
        )
        self.cifEntrada = ttk.Entry(frame)
        self.cifEntrada.grid(
            row=3, column=0, columnspan=2, sticky="new", padx=(0, 40), pady=(0, 20)
        )

        tk.Label(frame, text="Teléfono:", bg="#EEF3F6").grid(
            row=2, column=2, columnspan=2, sticky="w", padx=(20, 20), pady=(5, 5)
        )
        self.telefonoEntrada = ttk.Entry(frame)
        self.telefonoEntrada.grid(
            row=3, column=2, columnspan=2, sticky="new", padx=(20, 20), pady=(0, 20)
        )

        tk.Label(frame, text="Email:", bg="#EEF3F6").grid(
            row=2, column=4, columnspan=2, sticky="w", padx=(40, 0), pady=(5, 5)
        )
        self.emailEntrada = ttk.Entry(frame)
        self.emailEntrada.grid(
            row=3, column=4, columnspan=2, sticky="new", padx=(40, 0), pady=(0, 20)
        )

        #FILA 2: Campo de texto informativo
        tk.Label(frame, text="Campo de texto informativo:", bg="#EEF3F6").grid(
            row=4, column=0, columnspan=6, sticky="w", padx=0, pady=(5, 5)
        )
        self.textoEntrada = tk.Entry(frame)
        self.textoEntrada.grid(
            row=5, column=0, columnspan=6, sticky="new", padx=0, pady=(0, 25), ipady=25
        )

        # FILA 3: Botón Guardar anclado abajo
        botonGuardar = tk.Button(
            frame, text="Guardar cambios", command = self.guardarCambios, bg="#EEF3F6"
        )
        botonGuardar.grid(row=6, column=0, columnspan=6, sticky="s", pady=(10, 0))

    def guardarCambios(self):
        nombre_nuevo = self.nombreEntrada.get().strip()
        direccion_nueva = self.direccionEntrada.get().strip()
        cif_nuevo = self.cifEntrada.get().strip()
        telefono_nuevo = self.telefonoEntrada.get().strip()
        email_nuevo = self.emailEntrada.get().strip()
        info_nueva = self.textoEntrada.get().strip()

        if not any([nombre_nuevo, direccion_nueva, cif_nuevo, telefono_nuevo, email_nuevo, info_nueva]):
            messagebox.showwarning(
                "Sin cambios",
                "Escribe al menos en un campo para actualizar.",
            )
            return

        datosActuales = bd.leer_datos_empresa()

        nombre_final = nombre_nuevo or datosActuales["nombre_empresa"]
        direccion_final = direccion_nueva or datosActuales["direccion"]
        cif_final = cif_nuevo or datosActuales["cif_empresa"]
        telefono_final = telefono_nuevo or datosActuales["telefono"]
        email_final = email_nuevo or datosActuales["email"]
        info_final = info_nueva or datosActuales["informacion_empresa"]

        bd.actualizar_datosEmpresaBD(self.usuario.id_usuario, nombre_final, cif_final, direccion_final, telefono_final, email_final, info_final)
        mainWindowIU.MainWindow.refrescarDatosEmpresaIU(self.mainWindow)
        self.nombreEntrada.delete(0, "end")
        self.direccionEntrada.delete(0, "end")
        self.textoEntrada.delete(0, "end")
        self.telefonoEntrada.delete(0, "end")
        self.emailEntrada.delete(0, "end")
        self.cifEntrada.delete(0, "end")