from tkinter import ttk, messagebox
import tkinter as tk
import bd


class AnunciosNB1(ttk.Frame):
    def __init__(self, parent, usuario):
        super().__init__(parent, padding=10)
        self.usuario = usuario
        self.marcas = bd.leer_marcas()
        self.modelos = []
        self.frame = tk.Frame(self, bg="#E1F2F2", bd=1, relief="solid", padx=10, pady=10)
        self.frame.pack(expand = True, fill = "x", side = "top", pady = 5)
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
        # vaciamos tabla(para evitar que se intenten añadir sin exito a favoritos los anuncios del filtro anterior,
        # ya que ya no es posible tras cambiar el modelo)
        self.vaciarTabla()


    def seleccionar_Modelo(self, event=None):
        #activamos el boton de buscar cuando se selecciona un modelo
        #y desactivamos los botones de favoritos hasta que se seleccione un anuncio
        self.botonBuscar.state(["!disabled"])
        self.botonFavoritos2.state(["disabled"])
        self.botonFavoritos.state(["disabled"])
        self.tabla.selection_set(())
        #vaciamos tabla por lo mismo motivo que en seleccionar_Marca
        self.vaciarTabla()

    def buscarEvento(self, event=None):
        # buscamos la id del modelo seleccionado para buscar los anuncios de ese modelo
        modelo_seleccionado = self.modeloCombobox.get()
        id_modelo = None
        for modelo in self.modelos:
            if modelo[1] == modelo_seleccionado:
                id_modelo = modelo[0]
                break
        if id_modelo is None:
            return
        anuncios = bd.obtener_anuncios_actuales_modelo(id_modelo, self.usuario.id_usuario)
        if not anuncios:
            messagebox.showinfo(
                "Sin resultados",
                "No se encontraron anuncios activos para el modelo seleccionado.",
            )
        self.cargar_TablaAnuncios(anuncios)
        # Desactivamos de nuevo los botones de favoritos después de cargar los anuncios
        self.botonFavoritos2.state(["disabled"])
        self.botonFavoritos.state(["disabled"])


    #tiene q ser una scroll bar para poder ver todos los anuncios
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
        # obtenemos el id del anuncio seleccionado en la tabla
        selected_item = self.tabla.selection()
        if not selected_item:
            return  # No hay ningún anuncio seleccionado

        anuncio_index = self.tabla.index(selected_item)
        anuncio_id = self.ids_anuncios[anuncio_index]  # obtenemos el id del anuncio correspondiente al índice seleccionado

        # agregamos el anuncio a favoritos en la base de datos
        bd.agregar_favorito(self.usuario.id_usuario, anuncio_id)
        # actualizamos la tabla para reflejar el cambio
        self.buscarEvento()  # Esto recargará la tabla con los anuncios actuales y sus estados de favorito


    def eliminarFavorito(self, event=None):
        # obtenemos el id del anuncio seleccionado en la tabla
        selected_item = self.tabla.selection()
        if not selected_item:
            return  # No hay ningún anuncio seleccionado

        anuncio_index = self.tabla.index(selected_item)
        anuncio_id = self.ids_anuncios[anuncio_index]  # obtenemos el id del anuncio correspondiente al índice seleccionado

        # eliminamos el anuncio de favoritos en la base de datos
        bd.eliminar_favorito(self.usuario.id_usuario, anuncio_id)
        # actualizamos la tabla para reflejar el cambio
        self.buscarEvento()  # Esto recargará la tabla con los anuncios actuales y sus estados de favorito

    def activarBotonesFavorito(self, event=None):
        self.botonFavoritos.state(["!disabled"])
        self.botonFavoritos2.state(["!disabled"])

    def vaciarTabla(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)