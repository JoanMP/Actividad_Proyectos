from tkinter import ttk, messagebox, filedialog
import tkinter as tk
import bd


class AdminNB1(ttk.Frame):
    def __init__(self, parent, usuario, mainWindow=None):
        super().__init__(parent, padding=10)
        self.usuario = usuario
        self.mainWindow = mainWindow
        self.master.bind("<<NotebookTabChanged>>", self.alCambiarPestana, add="+")

        self.frame = tk.Frame(self, bg="#E1F2F2", bd=1, relief="solid", padx=10, pady=10)
        self.frame.pack(fill="x", side="top", pady=5)

        self.crear_Botones()
        self.crear_TablaLogs()

    def crear_Botones(self):

        self.etiquetaTitulo = tk.Label(
            self.frame, text="                          Logs BD y Backups", bg="#E1F2F2", font=("Segoe UI", 14, "bold")
        )
        self.etiquetaTitulo.pack(side="left", expand=True, pady=5, padx=5)

        self.frameBotones = tk.Frame(self.frame, bg="#E1F2F2")
        self.frameBotones.pack(side="right", pady=5, padx=5)

        self.botonBackup = ttk.Button(
            self.frameBotones, text="Crear backup", command=self.crearBackup
        )
        self.botonBackup.pack(side="left", pady=5, padx=5)

        self.botonRestaurar = ttk.Button(
            self.frameBotones, text="Restaurar backup", command=self.restaurarBackup
        )
        self.botonRestaurar.pack(side="left", pady=5, padx=5)

    def crear_TablaLogs(self):
        self.frameTabla = ttk.Frame(self)
        self.frameTabla.pack(fill="both", expand=True, pady=10)
        self.frameTabla.rowconfigure(0, weight=1)
        self.frameTabla.columnconfigure(0, weight=1)

        self.tabla = ttk.Treeview(
            self.frameTabla,
            columns=("ID", "Fecha", "Usuario", "Tabla", "Operacion", "Detalles"),
            show="headings",
            height=25,
        )

        self.tabla.heading("ID", text="ID")
        self.tabla.heading("Fecha", text="Fecha y hora")
        self.tabla.heading("Usuario", text="Usuario")
        self.tabla.heading("Tabla", text="Tabla afectada")
        self.tabla.heading("Operacion", text="Operación")
        self.tabla.heading("Detalles", text="Detalles")

        self.tabla.column("ID", width=80, anchor="center")
        self.tabla.column("Fecha", width=150, anchor="center")
        self.tabla.column("Usuario", width=150, anchor="w")
        self.tabla.column("Tabla", width=150, anchor="w")
        self.tabla.column("Operacion", width=120, anchor="w")
        self.tabla.column("Detalles", width=330, anchor="w")

        scroll_y = ttk.Scrollbar(self.frameTabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scroll_y.set)

        self.tabla.grid(row=0, column=0, sticky="nsew")
        scroll_y.grid(row=0, column=1, sticky="ns")

    def alCambiarPestana(self, event=None):
        # Índice 4 = pestaña "Logs BD"
        if event.widget.index("current") == 4:
            self.cargar_Logs()

    def cargar_Logs(self):
        self.vaciarTabla()
        logs = bd.obtener_logs_bd()
        for fila in logs:
            self.tabla.insert(
                "",
                "end",
                values=(
                    fila["id_log"],
                    fila["fecha_hora"],
                    fila["nombre_de_usuario"],
                    fila["tabla_afectada"],
                    fila["tipo_operacion"],
                    fila["detalles"] or "",
                ),
            )

    def crearBackup(self):
        if self.usuario.rol != "Admin":
            return
        try:
            ruta = bd.crear_backup(self.usuario.id_usuario)
            messagebox.showinfo("Backup creado", f"Copia guardada en:\n{ruta}")
            self.cargar_Logs()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo crear el backup:\n{e}")

    def restaurarBackup(self):
        if self.usuario.rol != "Admin":
            return

        carpeta_inicial = (
            bd.CARPETA_BACKUPS if bd.CARPETA_BACKUPS.exists() else bd.RUTA_BD.parent
        )
        ruta = filedialog.askopenfilename(
            title="Seleccionar un archivo de backup",
            initialdir=str(carpeta_inicial),
            filetypes=[("Base de datos SQLite", "*.db")],
        )
        if not ruta:
            return

        confirmar = messagebox.askyesno(
            "Confirmar restauración",
            "Se reemplazará la base de datos actual por el backup seleccionado.\n¿Continuar?",
        )
        if not confirmar:
            return

        try:
            bd.restaurar_backup(self.usuario.id_usuario,ruta)
            self.cargar_Logs()
            if self.mainWindow is not None:
                self.mainWindow.refrescarDatosEmpresaIU()
            messagebox.showinfo("Restauración completada", "Base de datos restaurada correctamente.")
            self.cargar_Logs()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo restaurar el backup:\n{e}")

    def vaciarTabla(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)