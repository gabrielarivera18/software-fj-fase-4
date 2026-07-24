import tkinter as tk
from tkinter import ttk, messagebox

from modelos.reserva_sala import ReservaSala
from modelos.alquiler_equipo import AlquilerEquipo
from modelos.asesoria import Asesoria

from servicios.gestor import GestorSistema

from excepciones.excepciones_personalizadas import ErrorSistema


class InterfazSistema:
    """
    Interfaz gráfica principal del sistema Software FJ.
    """

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Software FJ - Management System"
        )

        self.root.geometry(
            "1100x750"
        )

        self.root.minsize(
            1000,
            700
        )

        # =================================================
        # GESTOR PRINCIPAL DEL SISTEMA
        # =================================================

        self.gestor = GestorSistema()

        # =================================================
        # CONFIGURACIÓN VISUAL
        # =================================================

        self.configurar_estilos()

        # =================================================
        # CARGAR SERVICIOS
        # =================================================

        self.cargar_servicios()

        # =================================================
        # CREAR INTERFAZ
        # =================================================

        self.crear_interfaz()

    # =====================================================
    # CONFIGURACIÓN VISUAL
    # =====================================================

    def configurar_estilos(self):

        # ================================================
        # PALETA DE COLORES MORADOS PASTEL
        # ================================================

        # Fondo general
        self.fondo = "#F6F1FA"

        # Morado principal
        self.morado = "#9B7EBD"

        # Morado pastel claro
        self.morado_claro = "#C7B2D8"

        # Fondo muy claro para listas y campos
        self.morado_muy_claro = "#FBF8FD"

        # Lila claro
        self.lila_claro = "#E9DFF0"

        # Paneles
        self.panel = "#FFFFFF"

        # Color del texto
        self.texto = "#4A3A55"

        # ================================================
        # FONDO GENERAL
        # ================================================

        self.root.configure(
            bg=self.fondo
        )

        estilo = ttk.Style()

        estilo.theme_use(
            "clam"
        )

        # ================================================
        # BOTONES
        # ================================================

        estilo.configure(
            "TButton",
            font=(
                "Arial",
                10,
                "bold"
            ),
            padding=8,
            background=self.morado,
            foreground="white",
            borderwidth=0
        )

        estilo.map(
            "TButton",
            background=[
                (
                    "active",
                    self.morado_claro
                ),
                (
                    "pressed",
                    "#8065A3"
                )
            ],
            foreground=[
                (
                    "active",
                    "white"
                )
            ]
        )

        # ================================================
        # ETIQUETAS
        # ================================================

        estilo.configure(
            "TLabel",
            background=self.fondo,
            foreground=self.texto,
            font=(
                "Arial",
                10
            )
        )

        # ================================================
        # TÍTULO
        # ================================================

        estilo.configure(
            "Title.TLabel",
            background=self.morado,
            foreground="white",
            font=(
                "Arial",
                24,
                "bold"
            )
        )

        # ================================================
        # SUBTÍTULO
        # ================================================

        estilo.configure(
            "Subtitle.TLabel",
            background=self.morado,
            foreground="white",
            font=(
                "Arial",
                11
            )
        )

        # ================================================
        # PANELES
        # ================================================

        estilo.configure(
            "Section.TLabelframe",
            background=self.panel,
            foreground=self.morado,
            font=(
                "Arial",
                11,
                "bold"
            )
        )

        estilo.configure(
            "Section.TLabelframe.Label",
            background=self.panel,
            foreground=self.morado,
            font=(
                "Arial",
                11,
                "bold"
            )
        )

        # ================================================
        # COMBOBOX
        # ================================================

        estilo.configure(
            "TCombobox",
            fieldbackground=self.morado_muy_claro,
            background=self.morado,
            foreground=self.texto
        )

    # =====================================================
    # CARGAR SERVICIOS
    # =====================================================

    def cargar_servicios(self):

        servicios = [

            ReservaSala(
                "S001",
                "Meeting Room",
                50000,
                10
            ),

            AlquilerEquipo(
                "S002",
                "Laptop Rental",
                30000,
                "Laptop"
            ),

            Asesoria(
                "S003",
                "Software Consulting",
                80000,
                "Software Development"
            )
        ]

        for servicio in servicios:

            try:

                self.gestor.registrar_servicio(
                    servicio
                )

            except ErrorSistema:

                pass

    # =====================================================
    # CREAR INTERFAZ
    # =====================================================

    def crear_interfaz(self):

        # =================================================
        # ENCABEZADO
        # =================================================

        encabezado = tk.Frame(
            self.root,
            bg=self.morado,
            height=110
        )

        encabezado.pack(
            fill="x"
        )

        encabezado.pack_propagate(
            False
        )

        titulo = ttk.Label(
            encabezado,
            text="SOFTWARE FJ",
            style="Title.TLabel"
        )

        titulo.pack(
            pady=(
                20,
                2
            )
        )

        subtitulo = ttk.Label(
            encabezado,
            text=(
                "Integrated Client, Service "
                "and Reservation Management System"
            ),
            style="Subtitle.TLabel"
        )

        subtitulo.pack()

        # =================================================
        # CONTENEDOR PRINCIPAL
        # =================================================

        contenedor = tk.Frame(
            self.root,
            bg=self.fondo
        )

        contenedor.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        # =================================================
        # COLUMNA IZQUIERDA
        # =================================================

        izquierda = tk.Frame(
            contenedor,
            bg=self.fondo
        )

        izquierda.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(
                0,
                10
            )
        )

        # =================================================
        # REGISTRO DE CLIENTES
        # =================================================

        frame_cliente = ttk.LabelFrame(
            izquierda,
            text="  Client Registration  ",
            style="Section.TLabelframe"
        )

        frame_cliente.pack(
            fill="x",
            pady=(
                0,
                15
            )
        )

        # ID

        ttk.Label(
            frame_cliente,
            text="ID:"
        ).grid(
            row=0,
            column=0,
            padx=10,
            pady=8,
            sticky="w"
        )

        self.entrada_id = ttk.Entry(
            frame_cliente,
            width=25
        )

        self.entrada_id.grid(
            row=0,
            column=1,
            padx=10,
            pady=8
        )

        # Nombre

        ttk.Label(
            frame_cliente,
            text="Name:"
        ).grid(
            row=1,
            column=0,
            padx=10,
            pady=8,
            sticky="w"
        )

        self.entrada_nombre = ttk.Entry(
            frame_cliente,
            width=25
        )

        self.entrada_nombre.grid(
            row=1,
            column=1,
            padx=10,
            pady=8
        )

        # Correo

        ttk.Label(
            frame_cliente,
            text="Email:"
        ).grid(
            row=2,
            column=0,
            padx=10,
            pady=8,
            sticky="w"
        )

        self.entrada_correo = ttk.Entry(
            frame_cliente,
            width=25
        )

        self.entrada_correo.grid(
            row=2,
            column=1,
            padx=10,
            pady=8
        )

        # Teléfono

        ttk.Label(
            frame_cliente,
            text="Phone:"
        ).grid(
            row=3,
            column=0,
            padx=10,
            pady=8,
            sticky="w"
        )

        self.entrada_telefono = ttk.Entry(
            frame_cliente,
            width=25
        )

        self.entrada_telefono.grid(
            row=3,
            column=1,
            padx=10,
            pady=8
        )

        # Botón registrar

        ttk.Button(
            frame_cliente,
            text="REGISTER CLIENT",
            command=self.registrar_cliente
        ).grid(
            row=4,
            column=0,
            columnspan=2,
            pady=15
        )

        # =================================================
        # SERVICIOS DISPONIBLES
        # =================================================

        frame_servicios = ttk.LabelFrame(
            izquierda,
            text="  Available Services  ",
            style="Section.TLabelframe"
        )

        frame_servicios.pack(
            fill="both",
            expand=True
        )

        # Contenedor para lista y barra vertical

        contenedor_lista = tk.Frame(
            frame_servicios,
            bg=self.panel
        )

        contenedor_lista.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        # Lista de servicios

        self.lista_servicios = tk.Listbox(
            contenedor_lista,
            font=(
                "Arial",
                10
            ),
            bg=self.morado_muy_claro,
            fg=self.texto,
            selectbackground=self.morado,
            selectforeground="white",
            relief="solid",
            borderwidth=1,
            highlightthickness=0
        )

        self.lista_servicios.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Barra vertical

        scrollbar_vertical = tk.Scrollbar(
            contenedor_lista,
            orient="vertical",
            command=self.lista_servicios.yview
        )

        scrollbar_vertical.pack(
            side="right",
            fill="y"
        )

        self.lista_servicios.config(
            yscrollcommand=scrollbar_vertical.set
        )

        # Barra horizontal

        scrollbar_horizontal = tk.Scrollbar(
            frame_servicios,
            orient="horizontal",
            command=self.lista_servicios.xview
        )

        scrollbar_horizontal.pack(
            fill="x",
            padx=10,
            pady=(
                0,
                10
            )
        )

        self.lista_servicios.config(
            xscrollcommand=scrollbar_horizontal.set
        )

        # Cargar servicios

        self.actualizar_lista_servicios()

        # =================================================
        # COLUMNA DERECHA
        # =================================================

        derecha = tk.Frame(
            contenedor,
            bg=self.fondo
        )

        derecha.pack(
            side="right",
            fill="both",
            expand=True,
            padx=(
                10,
                0
            )
        )

        # =================================================
        # CREAR RESERVA
        # =================================================

        frame_reserva = ttk.LabelFrame(
            derecha,
            text="  Create Reservation  ",
            style="Section.TLabelframe"
        )

        frame_reserva.pack(
            fill="x",
            pady=(
                0,
                15
            )
        )

        # ID Reserva

        ttk.Label(
            frame_reserva,
            text="Reservation ID:"
        ).grid(
            row=0,
            column=0,
            padx=10,
            pady=8,
            sticky="w"
        )

        self.entrada_reserva = ttk.Entry(
            frame_reserva,
            width=22
        )

        self.entrada_reserva.grid(
            row=0,
            column=1,
            padx=10,
            pady=8
        )

        # ID Cliente

        ttk.Label(
            frame_reserva,
            text="Client ID:"
        ).grid(
            row=1,
            column=0,
            padx=10,
            pady=8,
            sticky="w"
        )

        self.entrada_cliente_reserva = ttk.Entry(
            frame_reserva,
            width=22
        )

        self.entrada_cliente_reserva.grid(
            row=1,
            column=1,
            padx=10,
            pady=8
        )

        # Servicio

        ttk.Label(
            frame_reserva,
            text="Service:"
        ).grid(
            row=2,
            column=0,
            padx=10,
            pady=8,
            sticky="w"
        )

        self.combo_servicio = ttk.Combobox(
            frame_reserva,
            width=20,
            state="readonly"
        )

        self.combo_servicio.grid(
            row=2,
            column=1,
            padx=10,
            pady=8
        )

        self.actualizar_combo_servicios()

        # Duración

        ttk.Label(
            frame_reserva,
            text="Duration (hours):"
        ).grid(
            row=3,
            column=0,
            padx=10,
            pady=8,
            sticky="w"
        )

        self.entrada_duracion = ttk.Entry(
            frame_reserva,
            width=22
        )

        self.entrada_duracion.grid(
            row=3,
            column=1,
            padx=10,
            pady=8
        )

        # Botón crear

        ttk.Button(
            frame_reserva,
            text="CREATE RESERVATION",
            command=self.crear_reserva
        ).grid(
            row=4,
            column=0,
            columnspan=2,
            pady=15
        )

        # =================================================
        # ACCIONES DE RESERVA
        # =================================================

        frame_acciones = ttk.LabelFrame(
            derecha,
            text="  Reservation Actions  ",
            style="Section.TLabelframe"
        )

        frame_acciones.pack(
            fill="x",
            pady=(
                0,
                15
            )
        )

        ttk.Label(
            frame_acciones,
            text="Reservation ID:"
        ).pack(
            side="left",
            padx=10,
            pady=15
        )

        self.entrada_accion = ttk.Entry(
            frame_acciones,
            width=15
        )

        self.entrada_accion.pack(
            side="left",
            padx=5
        )

        # Confirmar

        ttk.Button(
            frame_acciones,
            text="CONFIRM",
            command=self.confirmar_reserva
        ).pack(
            side="left",
            padx=5
        )

        # Cancelar

        ttk.Button(
            frame_acciones,
            text="CANCEL",
            command=self.cancelar_reserva
        ).pack(
            side="left",
            padx=5
        )

        # =================================================
        # RESULTADOS
        # =================================================

        frame_resultados = ttk.LabelFrame(
            derecha,
            text="  System Results  ",
            style="Section.TLabelframe"
        )

        frame_resultados.pack(
            fill="both",
            expand=True
        )

        self.area_resultados = tk.Text(
            frame_resultados,
            height=10,
            font=(
                "Consolas",
                10
            ),
            bg=self.morado_muy_claro,
            fg=self.texto,
            insertbackground=self.texto,
            selectbackground=self.morado,
            selectforeground="white",
            relief="solid",
            borderwidth=1,
            state="disabled"
        )

        self.area_resultados.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        # Botón mostrar reservas

        ttk.Button(
            frame_resultados,
            text="SHOW ALL RESERVATIONS",
            command=self.mostrar_reservas
        ).pack(
            pady=(
                0,
                10
            )
        )

    # =====================================================
    # REGISTRAR CLIENTE
    # =====================================================

    def registrar_cliente(self):

        try:

            cliente = self.gestor.registrar_cliente(
                self.entrada_id.get(),
                self.entrada_nombre.get(),
                self.entrada_correo.get(),
                self.entrada_telefono.get()
            )

            self.mostrar_mensaje(
                "Client registered successfully:\n"
                + cliente.obtener_resumen()
            )

            self.limpiar_clientes()

        except ErrorSistema as error:

            messagebox.showerror(
                "Registration Error",
                str(error)
            )

    # =====================================================
    # LIMPIAR CAMPOS DE CLIENTE
    # =====================================================

    def limpiar_clientes(self):

        self.entrada_id.delete(
            0,
            tk.END
        )

        self.entrada_nombre.delete(
            0,
            tk.END
        )

        self.entrada_correo.delete(
            0,
            tk.END
        )

        self.entrada_telefono.delete(
            0,
            tk.END
        )

    # =====================================================
    # CREAR RESERVA
    # =====================================================

    def crear_reserva(self):

        try:

            servicio_seleccionado = (
                self.combo_servicio.get()
            )

            if not servicio_seleccionado:

                raise ValueError(
                    "Please select a service."
                )

            codigo_servicio = (
                servicio_seleccionado.split(
                    " - "
                )[0]
            )

            duracion = int(
                self.entrada_duracion.get()
            )

            reserva = self.gestor.crear_reserva(
                self.entrada_reserva.get(),
                self.entrada_cliente_reserva.get(),
                codigo_servicio,
                duracion
            )

            self.mostrar_mensaje(
                "Reservation created successfully:\n"
                + reserva.obtener_resumen()
            )

            self.entrada_reserva.delete(
                0,
                tk.END
            )

            self.entrada_cliente_reserva.delete(
                0,
                tk.END
            )

            self.entrada_duracion.delete(
                0,
                tk.END
            )

        except ValueError as error:

            messagebox.showerror(
                "Invalid Data",
                str(error)
            )

        except ErrorSistema as error:

            messagebox.showerror(
                "Reservation Error",
                str(error)
            )

    # =====================================================
    # CONFIRMAR RESERVA
    # =====================================================

    def confirmar_reserva(self):

        try:

            identificador = (
                self.entrada_accion.get()
            )

            self.gestor.confirmar_reserva(
                identificador
            )

            self.mostrar_mensaje(
                f"Reservation {identificador} "
                f"confirmed successfully."
            )

        except ErrorSistema as error:

            messagebox.showerror(
                "Confirmation Error",
                str(error)
            )

    # =====================================================
    # CANCELAR RESERVA
    # =====================================================

    def cancelar_reserva(self):

        try:

            identificador = (
                self.entrada_accion.get()
            )

            self.gestor.cancelar_reserva(
                identificador
            )

            self.mostrar_mensaje(
                f"Reservation {identificador} "
                f"cancelled successfully."
            )

        except ErrorSistema as error:

            messagebox.showerror(
                "Cancellation Error",
                str(error)
            )

    # =====================================================
    # MOSTRAR RESERVAS
    # =====================================================

    def mostrar_reservas(self):

        reservas = (
            self.gestor.obtener_reservas()
        )

        if not reservas:

            self.mostrar_mensaje(
                "There are no reservations registered."
            )

            return

        texto = ""

        for reserva in reservas:

            texto += (
                reserva.obtener_resumen()
                + "\n"
            )

        self.mostrar_mensaje(
            texto
        )

    # =====================================================
    # MOSTRAR MENSAJES
    # =====================================================

    def mostrar_mensaje(
        self,
        mensaje
    ):

        self.area_resultados.config(
            state="normal"
        )

        self.area_resultados.delete(
            "1.0",
            tk.END
        )

        self.area_resultados.insert(
            tk.END,
            mensaje
        )

        self.area_resultados.config(
            state="disabled"
        )

    # =====================================================
    # ACTUALIZAR LISTA DE SERVICIOS
    # =====================================================

    def actualizar_lista_servicios(self):

        self.lista_servicios.delete(
            0,
            tk.END
        )

        for servicio in (
            self.gestor.obtener_servicios()
        ):

            texto = (
                f"{servicio.codigo} | "
                f"{servicio.nombre} | "
                f"{servicio.obtener_descripcion()}"
            )

            self.lista_servicios.insert(
                tk.END,
                texto
            )

    # =====================================================
    # ACTUALIZAR COMBOBOX DE SERVICIOS
    # =====================================================

    def actualizar_combo_servicios(self):

        valores = []

        for servicio in (
            self.gestor.obtener_servicios()
        ):

            valores.append(
                f"{servicio.codigo} - "
                f"{servicio.nombre}"
            )

        self.combo_servicio[
            "values"
        ] = valores

        if valores:

            self.combo_servicio.current(
                0
            )


# =========================================================
# EJECUCIÓN DIRECTA DE LA INTERFAZ
# =========================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = InterfazSistema(
        root
    )

    root.mainloop()