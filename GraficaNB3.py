from tkinter import ttk, messagebox
import tkinter as tk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import logica
import bd


class GraficaNB3(ttk.Frame):
    def __init__(self, parent, usuario):
        super().__init__(parent, padding=10)
        self.usuario = usuario
        self.marcas = bd.leer_marcas()
        self.modelos = []

        self.frame = tk.Frame(self, bg="#E1F2F2", bd=1, relief="solid", padx=10, pady=10)
        self.frame.pack(fill="x", side="top", pady=5)

        self.crear_ComboBoxes()
        self.crear_Botones()
        self.cargar_Marcas()
        self.crearAreaGrafica()

    def crear_ComboBoxes(self):
        self.etiquetaMarca = tk.Label(self.frame, bg="#E1F2F2", text="Marca:")
        self.etiquetaMarca.pack(side="left", pady=5, padx=5)
        self.marcaCombobox = ttk.Combobox(self.frame, state="readonly")
        self.marcaCombobox.pack(side="left", pady=5, padx=5)
        self.marcaCombobox.bind("<<ComboboxSelected>>", self.seleccionar_Marca)

        self.etiquetaModelo = tk.Label(self.frame, bg="#E1F2F2", text="Modelo:")
        self.etiquetaModelo.pack(side="left", pady=5, padx=5)
        self.modeloCombobox = ttk.Combobox(self.frame, state="disabled")
        self.modeloCombobox.pack(side="left", pady=5, padx=5)
        self.modeloCombobox.bind("<<ComboboxSelected>>", self.seleccionarModelo)

    def crear_Botones(self):
        self.botonCargar = ttk.Button(self.frame, text="Cargar", command=self.cargarEvento)
        self.botonCargar.pack(side="left", pady=5, padx=5)
        self.botonCargar.state(["disabled"])

    def cargar_Marcas(self):
        self.marcaCombobox["values"] = [marca[1] for marca in self.marcas]

    def seleccionar_Marca(self, event=None):
        marca_seleccionada = self.marcaCombobox.get()
        id_marca = None

        for marca in self.marcas:
            if marca[1] == marca_seleccionada:
                id_marca = marca[0]
                break

        if id_marca is None:
            return

        self.modelos = bd.leer_modelos_marca(id_marca)
        self.modeloCombobox["values"] = [modelo[1] for modelo in self.modelos]
        self.modeloCombobox.config(state="readonly")
        self.modeloCombobox.set("")

        self.botonCargar.state(["disabled"])
        self.limpiarGrafica()

    def seleccionarModelo(self, event=None):
        self.botonCargar.state(["!disabled"])
        self.limpiarGrafica()

    def crearAreaGrafica(self):
        self.frameGrafica = tk.Frame(self, bg="white", bd=1, relief="solid")
        self.frameGrafica.pack(fill="both", expand=True, pady=10)

        self.figura = Figure(figsize=(8, 4.5), dpi=100)
        self.ejes = self.figura.add_subplot(111)

        self.canvas = FigureCanvasTkAgg(self.figura, master=self.frameGrafica)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def cargarEvento(self, event=None):
        modelo_seleccionado = self.modeloCombobox.get()
        id_modelo = None

        for modelo in self.modelos:
            if modelo[1] == modelo_seleccionado:
                id_modelo = modelo[0]
                break

        if id_modelo is None:
            return

        paresBD = bd.obtener_historico_precio_segun_kilometraje(id_modelo)
        paresLimpio = []
        for fila in paresBD:
            if fila[0] is not None and fila[1] is not None:
                paresLimpio.append((float(fila[0]), float(fila[1])))

        reg = logica.RegresionLineal(paresLimpio)
        if reg.pendiente is None:
            self.limpiarGrafica()
            messagebox.showinfo(
                "Datos insuficientes",
                "No hay suficientes datos del modelo seleccionado para dibujar la gráfica de depreciación.",
            )
            return

        titulo = self.marcaCombobox.get() + " " + modelo_seleccionado
        self.dibujarGrafica(paresLimpio, reg, titulo)

    def dibujarGrafica(self, pares, reg, titulo):
        self.ejes.clear()

        kms = [p[0] for p in pares]
        precios = [p[1] for p in pares]

        x_recta = [min(kms), max(kms)]
        y_recta = [reg.estimar_precio(x) for x in x_recta]

        self.ejes.scatter(kms, precios, color="#1F77B4", label="Datos")
        self.ejes.plot(x_recta, y_recta, color="#D9534F", linewidth=2, label="Recta de regresión")
        self.ejes.set_title(titulo)
        self.ejes.set_xlabel("Kilometraje (km)")
        self.ejes.set_ylabel("Precio (€)")
        self.ejes.ticklabel_format(style="plain", axis="both")
        self.ejes.grid(True, linestyle="--", alpha=0.5)
        self.ejes.legend()

        self.figura.tight_layout()
        self.canvas.draw()

    def limpiarGrafica(self):
        self.ejes.clear()
        self.canvas.draw()