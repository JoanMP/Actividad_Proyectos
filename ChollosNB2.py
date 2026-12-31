from tkinter import ttk, messagebox
import tkinter as tk
import logica
import bd


class ChollosNB2(ttk.Frame):
    def __init__(self, parent, usuario):
        super().__init__(parent, padding=10)
        self.usuario = usuario
        self.marcas = bd.leer_marcas()
        self.modelos = []
        factor = bd.leer_factorChollo(self.usuario.id_usuario)
        self.factor_chollo = factor if factor is not None else 20.0
        self.frame = tk.Frame(self, bg="#E1F2F2", bd=1, relief="solid", padx=10, pady=10)
        self.frame.pack(fill = "x", side = "top", pady = 5)
        self.crear_ComboBoxes()
        self.crear_Botones()
        self.cargar_Marcas()
        self.crear_TablaAnuncios()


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
        self.modeloCombobox.bind("<<ComboboxSelected>>", self.seleccionar_Modelo)


    def crear_Botones(self):
        self.botonBuscar = ttk.Button(self.frame, text="Buscar", command=self.buscarEvento)
        self.botonBuscar.pack(side="left", pady=5, padx=5)
        self.botonBuscar.state(["disabled"])  # Desactivado inicialmente

        self.etiquetaFactor = tk.Label(self.frame, bg="#E1F2F2", text="Factor chollo (%):")
        self.etiquetaFactor.pack(side="left", pady=5, padx=(50, 5))
        self.entradaFactor = ttk.Entry(self.frame, width=6)
        self.entradaFactor.pack(side="left", pady=5, padx=5)
        self.entradaFactor.insert(0, str(self.factor_chollo))
        self.botonFactor = ttk.Button(self.frame, text="Aplicar", command=self.guardarFactor)
        self.botonFactor.pack(side="left", pady=5, padx=5)

        self.botonFavoritos2 = ttk.Button(self.frame, text="Desmarcar como favorito", command=self.eliminarFavorito)
        self.botonFavoritos2.pack(side="right", pady=5, padx=5)

        self.botonFavoritos = ttk.Button(self.frame, text="Marcar de favoritos", command=self.agregarFavorito)
        self.botonFavoritos.pack(side="right", pady=5, padx=(50, 5))

        self.botonFavoritos2.state(["disabled"])
        self.botonFavoritos.state(["disabled"])

    def cargar_Marcas(self):
        self.marcaCombobox['values'] = [marca[1] for marca in self.marcas]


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
        self.modeloCombobox['values'] = [modelo[1] for modelo in self.modelos]
        self.modeloCombobox.config(state="readonly")
        self.modeloCombobox.set('')  # Limpiar selección previa del modelo
        # Desactivar el botón de buscar y los botones de favoritos hasta que se seleccione un modelo
        self.botonBuscar.state(["disabled"])
        self.botonFavoritos2.state(["disabled"])
        self.botonFavoritos.state(["disabled"])
        self.tabla.selection_set(())
        self.vaciarTabla()


    def seleccionar_Modelo(self, event=None):
        # activamos el boton de buscar cuando se selecciona un modelo
        # y desactivamos los botones de favoritos hasta que se seleccione un anuncio
        self.botonBuscar.state(["!disabled"])
        self.botonFavoritos2.state(["disabled"])
        self.botonFavoritos.state(["disabled"])
        self.tabla.selection_set(())
        self.vaciarTabla()

    def guardarFactor(self):
        texto = self.entradaFactor.get().strip().replace(",", ".")
        try:
            nuevo_factor = float(texto)
        except ValueError:
            messagebox.showwarning("Valor inválido", "Introduce un porcentaje numérico válido.")
            return

        if nuevo_factor < 0 or nuevo_factor >= 100:
            messagebox.showwarning("Valor inválido", "El porcentaje debe estar entre 0 y 99.")
            return

        bd.actualizar_factorChollo(self.usuario.id_usuario, nuevo_factor)
        self.factor_chollo = nuevo_factor

        if self.modeloCombobox.get():
            self.buscarEvento()
        else:
            messagebox.showinfo(
                "Umbral actualizado",
                f"Se ha guardado el nuevo factor chollo: {self.factor_chollo}%.",
            )

    def buscarEvento(self, event=None):
        # buscamos la id del modelo seleccionado para buscar los chollos de ese modelo
        modelo_seleccionado = self.modeloCombobox.get()
        id_modelo = None
        for modelo in self.modelos:
            if modelo[1] == modelo_seleccionado:
                id_modelo = modelo[0]
                break
        if id_modelo is None:
            return

        pares = bd.obtener_historico_precio_segun_kilometraje(id_modelo)
        reg = logica.RegresionLineal(pares)
        if reg.pendiente is None:
            messagebox.showinfo(
                "Datos insuficientes",
                "No se encontraron suficientes datos para estimar chollos del modelo seleccionado.",
            )
            self.vaciarTabla()
            self.ids_anuncios = []
            self.botonFavoritos2.state(["disabled"])
            self.botonFavoritos.state(["disabled"])
            return

        anuncios = bd.obtener_anuncios_actuales_modelo(id_modelo, self.usuario.id_usuario)
        chollos = reg.detectar_chollos(anuncios, self.factor_chollo)
        if not chollos:
            messagebox.showinfo(
                "Sin resultados",
                f"No se encontraron chollos con al menos un {self.factor_chollo}% de descuento.",
            )
        self.cargar_TablaAnuncios(chollos)
        # Desactivamos de nuevo los botones de favoritos después de cargar los chollos
        self.botonFavoritos2.state(["disabled"])
        self.botonFavoritos.state(["disabled"])


    def crear_TablaAnuncios(self):
        self.frameTabla = ttk.Frame(self)
        self.frameTabla.pack(fill="both", expand=True, pady=10)
        self.frameTabla.rowconfigure(0, weight=1)
        self.frameTabla.columnconfigure(0, weight=1)

        self.tabla = ttk.Treeview(self.frameTabla, columns=("Título", "Precio", "Km", "Matriculacion", "Cambio",
                                                            "Ubicacion","Telefono","Favorito"), show="headings", height=25)

        self.tabla.heading("Título", text="Título")
        self.tabla.heading("Precio", text="Precio")
        self.tabla.heading("Km", text="Km")
        self.tabla.heading("Matriculacion", text="Matriculación")
        self.tabla.heading("Cambio", text="Cambio")
        self.tabla.heading("Ubicacion", text="Ubicación")
        self.tabla.heading("Telefono", text="Teléfono")
        self.tabla.heading("Favorito", text="Favorito")


        self.tabla.column("Título", width=300, anchor="w")
        self.tabla.column("Precio", width=150, anchor="e")
        self.tabla.column("Km", width=150, anchor="e")
        self.tabla.column("Matriculacion", width=150, anchor="e")
        self.tabla.column("Cambio", width=150, anchor="e")
        self.tabla.column("Ubicacion", width=200, anchor="e")
        self.tabla.column("Telefono", width=150, anchor="e")
        self.tabla.column("Favorito", width=80, anchor="center")

        scroll_y = ttk.Scrollbar(self.frameTabla, orient="vertical", command=self.tabla.yview)
        #scroll_x = ttk.Scrollbar(self.frameTabla, orient="horizontal", command=self.tabla.xview)
        self.tabla.configure(yscrollcommand=scroll_y.set)#, xscrollcommand=scroll_x.set)

        self.tabla.grid(row=0, column=0, sticky="nsew") #tabla pegada a los bordes del frame
        scroll_y.grid(row=0, column=1, sticky="ns") #scroll bar pegada a la derecha del frame
        #scroll_x.grid(row=1, column=0, sticky="ew")

        # vinculamos la seleccion de una fila con la activacion de los botones de favoritos
        self.tabla.bind("<<TreeviewSelect>>", self.activarBotonesFavorito)

    def cargar_TablaAnuncios(self, anuncios):
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        self.ids_anuncios = []

        for fila in anuncios:
            titulo = fila[1]
            anio = fila[2]
            km = str(fila[3]) + " km" if fila[3] is not None else ""
            cambio = fila[4] if fila[4] is not None else ""
            ubicacion = fila[11] if fila[11] is not None else ""
            telefono = fila[12] if fila[12] is not None else ""
            precio = str(fila[14]) + " €" if fila[14] is not None else ""
            favorito = "♥" if fila[15] is not None else ""

            self.tabla.insert(
                "",
                "end",
                values=(titulo, precio, km, anio, cambio, ubicacion, telefono, favorito),
            )
            id = fila[0]  # el ID del anuncio está en la primera posición de la tupla
            self.ids_anuncios.append(id)


    def agregarFavorito(self, event=None):
        selected_item = self.tabla.selection()
        if not selected_item:
            return

        anuncio_index = self.tabla.index(selected_item)
        anuncio_id = self.ids_anuncios[anuncio_index]

        bd.agregar_favorito(self.usuario.id_usuario, anuncio_id)
        self.buscarEvento()


    def eliminarFavorito(self, event=None):
        selected_item = self.tabla.selection()
        if not selected_item:
            return

        anuncio_index = self.tabla.index(selected_item)
        anuncio_id = self.ids_anuncios[anuncio_index]

        bd.eliminar_favorito(self.usuario.id_usuario, anuncio_id)
        self.buscarEvento()

    def activarBotonesFavorito(self, event=None):
        self.botonFavoritos.state(["!disabled"])
        self.botonFavoritos2.state(["!disabled"])

    def vaciarTabla(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)