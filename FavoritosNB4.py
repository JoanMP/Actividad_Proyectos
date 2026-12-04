from tkinter import ttk, messagebox
import tkinter as tk
import bd


class FavoritosNB4(ttk.Frame):
    def __init__(self, parent, usuario):
        super().__init__(parent, padding=10)
        self.usuario = usuario
        self.ids_anuncios = []
        self.master.bind("<<NotebookTabChanged>>", self.alCambiarPestana)
        self.frame = tk.Frame(self, bg="#E1F2F2", bd=1, relief="solid", padx=10, pady=10)
        self.frame.pack(expand=True, fill="x", side="top", pady=5)

        self.crear_Botones()
        self.crear_TablaFavoritos()

    def crear_Botones(self):
        self.etiquetaTituloFavoritos = tk.Label(self.frame, text="Favoritos", bg="#E1F2F2", font=("Segoe UI", 14, "bold"))
        self.etiquetaTituloFavoritos.pack(side="left", expand=True, pady=5, padx=5)

        self.botonEliminarFavorito = ttk.Button(self.frame, text="Desmarcar", command=self.eliminarFavorito)
        self.botonEliminarFavorito.pack(side="right", pady=5, padx=5)

        self.botonEliminarFavorito.state(["disabled"])

    def crear_TablaFavoritos(self):
        self.frameTabla = ttk.Frame(self)
        self.frameTabla.pack(fill="both", expand=True, pady=10)
        self.frameTabla.rowconfigure(0, weight=1)
        self.frameTabla.columnconfigure(0, weight=1)

        self.tabla = ttk.Treeview(
            self.frameTabla,
            columns=(
                "Título",
                "Precio",
                "Km",
                "Matriculacion",
                "Cambio",
                "Ubicacion",
                "Telefono",
                "Favorito",
            ),
            show="headings",
            height=25,
        )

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
        self.tabla.configure(yscrollcommand=scroll_y.set)

        self.tabla.grid(row=0, column=0, sticky="nsew")
        scroll_y.grid(row=0, column=1, sticky="ns")

        self.tabla.bind("<<TreeviewSelect>>", self.activarBotonesFavorito)

    def alCambiarPestana(self, event=None):
        # Si la pestaña actual es la de favoritos
        if event.widget.index("current") == 3:
            self.cargar_Favoritos()


    def cargar_Favoritos(self, event=None):
        self.vaciarTabla()
        self.ids_anuncios = []
        self.tabla.selection_set(())
        self.botonEliminarFavorito.state(["disabled"])

        # Cambia el nombre si en tu bd.py la función se llama distinto
        anuncios = bd.obtener_favoritos_actuales_usuario(self.usuario.id_usuario)
        if not anuncios:
            messagebox.showinfo(
                "Sin resultados",
                "No se encontraron anuncios favoritos para su usuario.",
            )
            return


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
            id_anuncio = fila[0]
            self.ids_anuncios.append(id_anuncio)

    def agregarFavorito(self, event=None):
        selected_item = self.tabla.selection()
        if not selected_item:
            return

        anuncio_index = self.tabla.index(selected_item)
        anuncio_id = self.ids_anuncios[anuncio_index]

        bd.agregar_favorito(self.usuario.id_usuario, anuncio_id)
        self.cargar_Favoritos()

    def eliminarFavorito(self, event=None):
        selected_item = self.tabla.selection()
        if not selected_item:
            return

        anuncio_index = self.tabla.index(selected_item)
        anuncio_id = self.ids_anuncios[anuncio_index]

        bd.eliminar_favorito(self.usuario.id_usuario, anuncio_id)
        self.cargar_Favoritos()

    def activarBotonesFavorito(self, event=None):
        self.botonEliminarFavorito.state(["!disabled"])

    def vaciarTabla(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)