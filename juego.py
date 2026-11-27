import math
import random
import tkinter as tk
from tkinter import messagebox, ttk

from datos_teoria import NIVELES_CONFIG, PASOS_TUTORIAL, TARJETAS_TEORIA
from generador_ejercicios import (
    factor_af,
    factor_ap,
    factor_fa,
    factor_fp,
    factor_pa,
    factor_pf,
    generar_ronda_nivel,
)
from gestor_datos import CAPITAL_INICIAL, TOTAL_NIVELES, GestorDatos


# Paleta ejecutiva clara: Fondo blanco, texto negro, casillas azul oscuro, fórmulas azul claro
COLORES = {
    "bg": "#FFFFFF",
    "surface": "#F1F5F9",
    "dark_blue": "#0F294A",
    "dark_blue_hover": "#1B3F6E",
    "accent_blue": "#1D4ED8",
    "light_blue": "#DCEBFF",
    "light_blue_border": "#60A5FA",
    "border": "#CBD5E1",
    "text": "#0F172A",
    "subtext": "#334155",
    "text_on_dark": "#FFFFFF",
    "subtext_on_dark": "#DBEAFE",
    "green": "#15803D",
    "green_on_dark": "#86EFAC",
    "green_bg": "#DCFCE7",
    "red": "#B91C1C",
    "red_on_dark": "#FCA5A5",
    "red_bg": "#FEE2E2",
    "gold": "#B45309",
    "gold_on_dark": "#FDE68A",
    "gold_bg": "#FEF3C7",
    "disabled_bg": "#E2E8F0",
    "disabled_fg": "#64748B",
}


class JuegoIngenieriaEconomica:
    def __init__(self, root, gestor=None):
        self.root = root
        self.root.title("TechCorp Empire — Simulador de Ingeniería Económica (UNIMAR)")
        self.root.configure(bg=COLORES["bg"])

        # Pantalla completa con bordes (ventana maximizada)
        self._activar_pantalla_completa_con_bordes()

        # Gestor de jugadores, tutorial, ascensos y récords
        self.gestor = gestor if gestor is not None else GestorDatos()

        # Estado de la sesión actual de un piso
        self.nivel_actual = None
        self.ejercicios_nivel = []
        self.indice_ronda = 0
        self.max_rondas = 5
        self.max_intentos = 3
        self.intentos_restantes = 3
        self.aciertos_nivel = 0
        self.respondidas_nivel = 0
        self.intento_finalizado = False
        self.tmar = 0.12
        self.capital_sesion = CAPITAL_INICIAL
        self.capital_inicio_nivel = CAPITAL_INICIAL
        self.respuesta_evaluada = False

        # Controles de respuesta dinámicos
        self.btn_tutorial = None
        self.btn_jugar = None
        self.entry_calculo = None
        self.var_opcion_unica = None
        self.vars_opciones_multiples = []
        self.var_vf = None
        self.lbl_pista_formula = None
        self.frame_feedback = None
        self.btn_verificar = None
        self.btn_siguiente = None
        self.zona_pregunta = None
        self.canvas_juego = None

        # Configurar estilos ttk (Treeview y Scrollbar)
        self._configurar_estilos()

        # Contenedor principal
        self.contenedor = tk.Frame(self.root, bg=COLORES["bg"])
        self.contenedor.pack(fill="both", expand=True)

        self.mostrar_menu_principal()

    def _activar_pantalla_completa_con_bordes(self):
        try:
            self.root.state("zoomed")
        except tk.TclError:
            w = self.root.winfo_screenwidth()
            h = self.root.winfo_screenheight()
            self.root.geometry(f"{w}x{h}+0+0")
        self.root.minsize(1080, 720)

    def _configurar_estilos(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Records.Treeview",
            background=COLORES["bg"],
            foreground=COLORES["text"],
            fieldbackground=COLORES["bg"],
            rowheight=36,
            font=("Segoe UI", 12),
            borderwidth=0,
        )
        style.configure(
            "Records.Treeview.Heading",
            background=COLORES["dark_blue"],
            foreground=COLORES["text_on_dark"],
            font=("Segoe UI", 12, "bold"),
            relief="flat",
            padding=(8, 8),
        )
        style.map(
            "Records.Treeview.Heading",
            background=[("active", COLORES["dark_blue_hover"])],
        )
        style.map(
            "Records.Treeview",
            background=[("selected", "#BFDBFE")],
            foreground=[("selected", COLORES["dark_blue"])],
        )

    def _limpiar_contenedor(self):
        self.root.unbind("<Return>")
        self.root.unbind_all("<MouseWheel>")
        for widget in self.contenedor.winfo_children():
            widget.destroy()

    def _crear_boton(
        self,
        parent,
        texto,
        comando,
        bg=COLORES["dark_blue"],
        fg=COLORES["text_on_dark"],
        font=("Segoe UI", 14, "bold"),
        padx=22,
        pady=11,
        width=None,
        state="normal",
    ):
        btn = tk.Button(
            parent,
            text=texto,
            command=comando,
            bg=bg if state == "normal" else COLORES["disabled_bg"],
            fg=fg if state == "normal" else COLORES["disabled_fg"],
            disabledforeground=COLORES["disabled_fg"],
            activebackground=COLORES["dark_blue_hover"] if bg == COLORES["dark_blue"] else bg,
            activeforeground=fg,
            font=font,
            relief="flat",
            bd=0,
            cursor="hand2" if state == "normal" else "arrow",
            padx=padx,
            pady=pady,
            state=state,
        )
        if width is not None:
            btn.configure(width=width)
        return btn

    def _centrar_modal(self, modal, ancho, alto):
        self.root.update_idletasks()
        x = self.root.winfo_rootx() + (self.root.winfo_width() - ancho) // 2
        y = self.root.winfo_rooty() + (self.root.winfo_height() - alto) // 2
        modal.geometry(f"{ancho}x{alto}+{max(0, x)}+{max(0, y)}")

    # =========================================================================
    # PANTALLA 1: MENÚ PRINCIPAL (TÍTULO, LORE, BOTONES, TUTORIAL GATE Y 2 TABLAS)
    # =========================================================================
    def mostrar_menu_principal(self):
        self._limpiar_contenedor()
        perfil = self.gestor.obtener_jugador_actual()
        puesto = self.gestor.obtener_puesto_actual(perfil)
        tutorial_ok = bool(perfil.get("tutorial_completado", False))

        # Barra superior azul oscuro
        barra_top = tk.Frame(
            self.contenedor, bg=COLORES["dark_blue"], padx=28, pady=15
        )
        barra_top.pack(fill="x")

        tk.Label(
            barra_top,
            text="🎓 UNIVERSIDAD DE MARGARITA • INGENIERÍA ECONÓMICA (INE0904341)",
            font=("Segoe UI", 12, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["subtext_on_dark"],
        ).pack(side="left")

        frame_jugador = tk.Frame(barra_top, bg=COLORES["dark_blue"])
        frame_jugador.pack(side="right")

        tk.Label(
            frame_jugador,
            text=(
                f"👤 {perfil['nombre']}   |   💼 {puesto}   |   "
                f"💰 ${perfil['capital_actual']:,.2f}   |   🏢 Piso {perfil['nivel_desbloqueado']}/{TOTAL_NIVELES}"
            ),
            font=("Segoe UI", 12, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["text_on_dark"],
        ).pack(side="left", padx=(0, 16))

        self._crear_boton(
            frame_jugador,
            "🔄 Cambiar de Jugador",
            self.abrir_selector_jugador,
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
            font=("Segoe UI", 11, "bold"),
            padx=16,
            pady=7,
        ).pack(side="left")

        # Cuerpo principal blanco
        cuerpo = tk.Frame(self.contenedor, bg=COLORES["bg"], padx=40, pady=18)
        cuerpo.pack(fill="both", expand=True)

        # Cabecera / Título central
        hero = tk.Frame(cuerpo, bg=COLORES["bg"])
        hero.pack(fill="x", pady=(6, 12))

        tk.Label(
            hero,
            text="🏛️ TECHCORP EMPIRE",
            font=("Segoe UI", 38, "bold"),
            bg=COLORES["bg"],
            fg=COLORES["dark_blue"],
        ).pack()

        tk.Label(
            hero,
            text=(
                "Firma de Economistas — Comienza como Empleado Novato, supera los 6 Pisos "
                "y conviértete en el Jefe de la Empresa"
            ),
            font=("Segoe UI", 15),
            bg=COLORES["bg"],
            fg=COLORES["subtext"],
        ).pack(pady=(4, 16))

        # Botones principales: Tutorial (al lado de Jugar), Jugar, Teoría, Salir
        frame_btns = tk.Frame(hero, bg=COLORES["bg"])
        frame_btns.pack(pady=6)

        txt_tut = "✅  TUTORIAL" if tutorial_ok else "📖  TUTORIAL"
        self.btn_tutorial = self._crear_boton(
            frame_btns,
            txt_tut,
            lambda: self.mostrar_tutorial(0),
            bg=COLORES["accent_blue"] if not tutorial_ok else COLORES["dark_blue_hover"],
            fg=COLORES["text_on_dark"],
            font=("Segoe UI", 15, "bold"),
            padx=26,
            pady=13,
            width=14,
        )
        self.btn_tutorial.grid(row=0, column=0, padx=10)

        self.btn_jugar = self._crear_boton(
            frame_btns,
            "▶  JUGAR" if tutorial_ok else "🔒  JUGAR",
            self.mostrar_menu_temas,
            bg=COLORES["green"],
            fg=COLORES["text_on_dark"],
            font=("Segoe UI", 15, "bold"),
            padx=26,
            pady=13,
            width=14,
            state="normal" if tutorial_ok else "disabled",
        )
        self.btn_jugar.grid(row=0, column=1, padx=10)

        self._crear_boton(
            frame_btns,
            "📚  TEORÍA",
            self.mostrar_menu_teoria,
            bg=COLORES["dark_blue"],
            fg=COLORES["text_on_dark"],
            font=("Segoe UI", 15, "bold"),
            padx=26,
            pady=13,
            width=14,
        ).grid(row=0, column=2, padx=10)

        self._crear_boton(
            frame_btns,
            "🚪  SALIR",
            self.salir_juego,
            bg=COLORES["red"],
            fg=COLORES["text_on_dark"],
            font=("Segoe UI", 15, "bold"),
            padx=26,
            pady=13,
            width=14,
        ).grid(row=0, column=3, padx=10)

        if not tutorial_ok:
            aviso = tk.Frame(
                hero,
                bg=COLORES["light_blue"],
                highlightbackground=COLORES["light_blue_border"],
                highlightthickness=2,
                padx=20,
                pady=10,
            )
            aviso.pack(pady=(14, 2))
            tk.Label(
                aviso,
                text="⚠️ Completa primero el Tutorial para desbloquear el botón Jugar y comenzar tu carrera en la firma.",
                font=("Segoe UI", 13, "bold"),
                bg=COLORES["light_blue"],
                fg=COLORES["dark_blue"],
            ).pack()

        # Panel con las DOS tablas de mejores resultados
        frame_tablas = tk.Frame(cuerpo, bg=COLORES["bg"])
        frame_tablas.pack(fill="both", expand=True, pady=(14, 8))
        frame_tablas.columnconfigure(0, weight=1)
        frame_tablas.columnconfigure(1, weight=1)
        frame_tablas.rowconfigure(0, weight=1)

        # Tabla 1: Mejores resultados en aciertos
        card_aciertos = tk.Frame(
            frame_tablas,
            bg=COLORES["surface"],
            highlightbackground=COLORES["dark_blue"],
            highlightthickness=2,
            padx=18,
            pady=14,
        )
        card_aciertos.grid(row=0, column=0, sticky="nsew", padx=(0, 12))

        tk.Label(
            card_aciertos,
            text="🏆 Mejores Resultados en Aciertos",
            font=("Segoe UI", 16, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["dark_blue"],
        ).pack(anchor="w", pady=(0, 10))

        cols_a = ("pos", "jugador", "aciertos", "racha", "precision")
        tree_a = ttk.Treeview(
            card_aciertos,
            columns=cols_a,
            show="headings",
            style="Records.Treeview",
            height=7,
        )
        tree_a.heading("pos", text="#")
        tree_a.heading("jugador", text="Jugador")
        tree_a.heading("aciertos", text="Aciertos")
        tree_a.heading("racha", text="Mejor Piso (/5)")
        tree_a.heading("precision", text="Precisión")

        tree_a.column("pos", width=55, anchor="center")
        tree_a.column("jugador", width=185, anchor="w")
        tree_a.column("aciertos", width=110, anchor="center")
        tree_a.column("racha", width=130, anchor="center")
        tree_a.column("precision", width=105, anchor="center")

        for idx, p in enumerate(self.gestor.top_aciertos(), start=1):
            resp = p.get("ejercicios_respondidos", 0)
            acc = p.get("aciertos_totales", 0)
            prec = f"{(acc / resp * 100):.0f}%" if resp > 0 else "—"
            medalla = {1: "🥇", 2: "🥈", 3: "🥉"}.get(idx, str(idx))
            tree_a.insert(
                "",
                "end",
                values=(
                    medalla,
                    p["nombre"],
                    acc,
                    f"{p.get('mejor_racha_aciertos', 0)} / 5",
                    prec,
                ),
            )
        tree_a.pack(fill="both", expand=True)

        # Tabla 2: Máximo capital adquirido
        card_capital = tk.Frame(
            frame_tablas,
            bg=COLORES["surface"],
            highlightbackground=COLORES["dark_blue"],
            highlightthickness=2,
            padx=18,
            pady=14,
        )
        card_capital.grid(row=0, column=1, sticky="nsew", padx=(12, 0))

        tk.Label(
            card_capital,
            text="💎 Máximo Capital Adquirido",
            font=("Segoe UI", 16, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["dark_blue"],
        ).pack(anchor="w", pady=(0, 10))

        cols_c = ("pos", "jugador", "max_cap", "cap_actual", "pisos")
        tree_c = ttk.Treeview(
            card_capital,
            columns=cols_c,
            show="headings",
            style="Records.Treeview",
            height=7,
        )
        tree_c.heading("pos", text="#")
        tree_c.heading("jugador", text="Jugador")
        tree_c.heading("max_cap", text="Máx. Capital")
        tree_c.heading("cap_actual", text="Capital Actual")
        tree_c.heading("pisos", text="Pisos")

        tree_c.column("pos", width=55, anchor="center")
        tree_c.column("jugador", width=165, anchor="w")
        tree_c.column("max_cap", width=145, anchor="e")
        tree_c.column("cap_actual", width=145, anchor="e")
        tree_c.column("pisos", width=90, anchor="center")

        for idx, p in enumerate(self.gestor.top_capital(), start=1):
            medalla = {1: "🥇", 2: "🥈", 3: "🥉"}.get(idx, str(idx))
            tree_c.insert(
                "",
                "end",
                values=(
                    medalla,
                    p["nombre"],
                    f"${p.get('max_capital', CAPITAL_INICIAL):,.2f}",
                    f"${p.get('capital_actual', CAPITAL_INICIAL):,.2f}",
                    f"{len(p.get('niveles_completados', []))} / {TOTAL_NIVELES}",
                ),
            )
        tree_c.pack(fill="both", expand=True)

        # Pie informativo
        tk.Label(
            self.contenedor,
            text=(
                "💡 6 Pisos corporativos • 5 rondas mezcladas por piso • Salario creciente + Interés compuesto • "
                "El capital guardado solo cambia al terminar el intento del piso."
            ),
            font=("Segoe UI", 11, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["dark_blue"],
            pady=10,
        ).pack(side="bottom", fill="x")

    # =========================================================================
    # PANTALLA DE TUTORIAL INTERACTIVO EN MÚLTIPLES PANTALLAS
    # =========================================================================
    def mostrar_tutorial(self, paso=0):
        self._limpiar_contenedor()
        total_pasos = len(PASOS_TUTORIAL)
        paso = max(0, min(paso, total_pasos - 1))
        info = PASOS_TUTORIAL[paso]
        perfil = self.gestor.obtener_jugador_actual()

        # Barra superior azul oscuro
        barra = tk.Frame(self.contenedor, bg=COLORES["dark_blue"], padx=28, pady=14)
        barra.pack(fill="x")

        self._crear_boton(
            barra,
            "⬅ Menú Principal",
            self.mostrar_menu_principal,
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
            font=("Segoe UI", 12, "bold"),
            padx=16,
            pady=8,
        ).pack(side="left")

        tk.Label(
            barra,
            text=f"📖 TUTORIAL DE INDUCCIÓN — PASO {paso + 1} DE {total_pasos}",
            font=("Segoe UI", 17, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["text_on_dark"],
        ).pack(side="left", padx=24)

        tk.Label(
            barra,
            text=f"👤 {perfil['nombre']}",
            font=("Segoe UI", 12, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["subtext_on_dark"],
        ).pack(side="right")

        # Indicadores visuales de progreso por pantalla
        barra_pasos = tk.Frame(self.contenedor, bg=COLORES["surface"], pady=12)
        barra_pasos.pack(fill="x")
        fila_dots = tk.Frame(barra_pasos, bg=COLORES["surface"])
        fila_dots.pack()

        for i in range(total_pasos):
            es_actual = i == paso
            completado = i < paso
            bg_dot = (
                COLORES["dark_blue"]
                if es_actual
                else (COLORES["green"] if completado else COLORES["disabled_bg"])
            )
            fg_dot = (
                COLORES["text_on_dark"]
                if (es_actual or completado)
                else COLORES["text"]
            )
            self._crear_boton(
                fila_dots,
                f"Paso {i + 1}",
                lambda p=i: self.mostrar_tutorial(p),
                bg=bg_dot,
                fg=fg_dot,
                font=("Segoe UI", 11, "bold"),
                padx=16,
                pady=6,
            ).pack(side="left", padx=6)

        # Tarjeta central del paso actual
        area = tk.Frame(self.contenedor, bg=COLORES["bg"], padx=80, pady=20)
        area.pack(fill="both", expand=True)

        card = tk.Frame(
            area,
            bg=COLORES["bg"],
            highlightbackground=COLORES["dark_blue"],
            highlightthickness=2,
        )
        card.pack(fill="both", expand=True)

        # Cabecera azul oscuro de la tarjeta del tutorial
        header = tk.Frame(card, bg=COLORES["dark_blue"], padx=28, pady=18)
        header.pack(fill="x")

        tk.Label(
            header,
            text=f"{info['icono']}  {info['titulo']}",
            font=("Segoe UI", 22, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["text_on_dark"],
            anchor="w",
        ).pack(fill="x")

        tk.Label(
            header,
            text=info["subtitulo"],
            font=("Segoe UI", 13),
            bg=COLORES["dark_blue"],
            fg=COLORES["subtext_on_dark"],
            anchor="w",
        ).pack(fill="x", pady=(4, 0))

        # Cuerpo blanco con texto grande negro
        cuerpo = tk.Frame(card, bg=COLORES["bg"], padx=32, pady=24)
        cuerpo.pack(fill="both", expand=True)

        tk.Label(
            cuerpo,
            text=info["cuerpo"],
            font=("Segoe UI", 14),
            bg=COLORES["bg"],
            fg=COLORES["text"],
            anchor="nw",
            justify="left",
            wraplength=1040,
        ).pack(fill="x", pady=(0, 22))

        # Cuadro destacado en azul claro
        callout = tk.Frame(
            cuerpo,
            bg=COLORES["light_blue"],
            highlightbackground=COLORES["light_blue_border"],
            highlightthickness=2,
            padx=22,
            pady=16,
        )
        callout.pack(fill="x")

        tk.Label(
            callout,
            text=info["destacado_titulo"],
            font=("Segoe UI", 13, "bold"),
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
            anchor="w",
        ).pack(fill="x", pady=(0, 6))

        tk.Label(
            callout,
            text=info["destacado_texto"],
            font=("Segoe UI", 13, "bold"),
            bg=COLORES["light_blue"],
            fg=COLORES["text"],
            anchor="w",
            justify="left",
            wraplength=1000,
        ).pack(fill="x")

        # Navegación inferior
        nav = tk.Frame(card, bg=COLORES["surface"], padx=28, pady=16)
        nav.pack(side="bottom", fill="x")

        self._crear_boton(
            nav,
            "⬅ Anterior",
            lambda: self.mostrar_tutorial(paso - 1),
            bg=COLORES["dark_blue"],
            fg=COLORES["text_on_dark"],
            font=("Segoe UI", 13, "bold"),
            padx=22,
            pady=10,
            state="normal" if paso > 0 else "disabled",
        ).pack(side="left")

        tk.Label(
            nav,
            text=f"Pantalla {paso + 1} de {total_pasos}",
            font=("Segoe UI", 13, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["dark_blue"],
        ).pack(side="left", expand=True)

        if paso < total_pasos - 1:
            self._crear_boton(
                nav,
                "Siguiente ➡",
                lambda: self.mostrar_tutorial(paso + 1),
                bg=COLORES["accent_blue"],
                fg=COLORES["text_on_dark"],
                font=("Segoe UI", 13, "bold"),
                padx=26,
                pady=10,
            ).pack(side="right")
        else:
            self._crear_boton(
                nav,
                "✅ Completar Tutorial y Empezar",
                self._finalizar_tutorial,
                bg=COLORES["green"],
                fg=COLORES["text_on_dark"],
                font=("Segoe UI", 14, "bold"),
                padx=26,
                pady=10,
            ).pack(side="right")

    def _finalizar_tutorial(self):
        self.gestor.completar_tutorial()
        self.mostrar_menu_temas()

    # =========================================================================
    # MODAL: CAMBIAR / CREAR / ELIMINAR JUGADOR
    # =========================================================================
    def abrir_selector_jugador(self):
        modal = tk.Toplevel(self.root)
        modal.title("Gestión de Jugadores")
        modal.configure(bg=COLORES["bg"])
        modal.resizable(False, False)
        modal.transient(self.root)
        modal.grab_set()
        self._centrar_modal(modal, 620, 560)

        header = tk.Frame(modal, bg=COLORES["dark_blue"], padx=20, pady=16)
        header.pack(fill="x")

        tk.Label(
            header,
            text="👤 Seleccionar o Crear Jugador",
            font=("Segoe UI", 18, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["text_on_dark"],
        ).pack()

        tk.Label(
            header,
            text="Cada jugador conserva su propio puesto, salario, capital, tutorial y récords.",
            font=("Segoe UI", 11),
            bg=COLORES["dark_blue"],
            fg=COLORES["subtext_on_dark"],
        ).pack(pady=(4, 0))

        frame_lista = tk.Frame(modal, bg=COLORES["bg"], padx=24, pady=14)
        frame_lista.pack(fill="both", expand=True)

        listbox = tk.Listbox(
            frame_lista,
            bg=COLORES["dark_blue"],
            fg=COLORES["text_on_dark"],
            selectbackground=COLORES["light_blue"],
            selectforeground=COLORES["dark_blue"],
            font=("Segoe UI", 12, "bold"),
            relief="flat",
            height=8,
            activestyle="none",
        )
        listbox.pack(fill="both", expand=True)

        def recargar_lista():
            listbox.delete(0, tk.END)
            actual = self.gestor.datos["jugador_actual"]
            for i, nombre in enumerate(self.gestor.listar_jugadores()):
                p = self.gestor.datos["jugadores"][nombre]
                puesto = self.gestor.obtener_puesto_actual(p)
                marca = "★ " if nombre == actual else "   "
                listbox.insert(
                    tk.END,
                    f"{marca}{nombre}  ({puesto})  —  ${p['capital_actual']:,.2f}  |  Aciertos: {p['aciertos_totales']}",
                )
                if nombre == actual:
                    listbox.selection_set(i)

        recargar_lista()

        def seleccionar():
            sel = listbox.curselection()
            if not sel:
                return
            nombre = self.gestor.listar_jugadores()[sel[0]]
            self.gestor.seleccionar_jugador(nombre)
            modal.destroy()
            self.mostrar_menu_principal()

        def eliminar():
            sel = listbox.curselection()
            if not sel:
                return
            nombre = self.gestor.listar_jugadores()[sel[0]]
            if not messagebox.askyesno(
                "Confirmar",
                f"¿Eliminar al jugador '{nombre}' y sus registros?",
                parent=modal,
            ):
                return
            ok, msg = self.gestor.eliminar_jugador(nombre)
            if not ok:
                messagebox.showwarning("Aviso", msg, parent=modal)
            else:
                recargar_lista()

        frame_acc = tk.Frame(modal, bg=COLORES["bg"], pady=6)
        frame_acc.pack()
        self._crear_boton(
            frame_acc,
            "✅ Usar Seleccionado",
            seleccionar,
            bg=COLORES["green"],
            fg=COLORES["text_on_dark"],
            font=("Segoe UI", 12, "bold"),
            padx=18,
            pady=8,
        ).pack(side="left", padx=8)
        self._crear_boton(
            frame_acc,
            "🗑 Eliminar",
            eliminar,
            bg=COLORES["red"],
            fg=COLORES["text_on_dark"],
            font=("Segoe UI", 12, "bold"),
            padx=16,
            pady=8,
        ).pack(side="left", padx=8)

        # Crear nuevo jugador
        frame_nuevo = tk.Frame(
            modal,
            bg=COLORES["light_blue"],
            highlightbackground=COLORES["light_blue_border"],
            highlightthickness=1,
            padx=24,
            pady=14,
        )
        frame_nuevo.pack(fill="x", padx=24, pady=(10, 18))

        tk.Label(
            frame_nuevo,
            text="Registrar nuevo empleado / jugador:",
            font=("Segoe UI", 12, "bold"),
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
        ).pack(anchor="w")

        fila_in = tk.Frame(frame_nuevo, bg=COLORES["light_blue"])
        fila_in.pack(fill="x", pady=(8, 0))

        entry_nuevo = tk.Entry(
            fila_in,
            font=("Segoe UI", 13),
            bg=COLORES["bg"],
            fg=COLORES["text"],
            insertbackground=COLORES["text"],
            relief="solid",
            bd=1,
        )
        entry_nuevo.pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 10))

        def crear():
            nombre = entry_nuevo.get().strip()
            ok, msg = self.gestor.crear_jugador(nombre)
            if not ok:
                messagebox.showwarning("Aviso", msg, parent=modal)
                return
            modal.destroy()
            self.mostrar_menu_principal()

        entry_nuevo.bind("<Return>", lambda _e: crear())
        self._crear_boton(
            fila_in,
            "➕ Crear y Usar",
            crear,
            bg=COLORES["dark_blue"],
            fg=COLORES["text_on_dark"],
            font=("Segoe UI", 12, "bold"),
            padx=16,
            pady=8,
        ).pack(side="left")

    # =========================================================================
    # PANTALLA 2: EDIFICIO DE LA FIRMA — PISOS Y TEMAS ENLAZADOS
    # =========================================================================
    def mostrar_menu_temas(self):
        perfil = self.gestor.obtener_jugador_actual()
        if not perfil.get("tutorial_completado", False):
            messagebox.showinfo(
                "Tutorial Obligatorio",
                "Debes completar primero el Tutorial de Inducción antes de ingresar a los pisos de la empresa.",
            )
            self.mostrar_tutorial(0)
            return

        self._limpiar_contenedor()
        puesto = self.gestor.obtener_puesto_actual(perfil)

        # Barra superior azul oscuro
        barra = tk.Frame(self.contenedor, bg=COLORES["dark_blue"], padx=28, pady=14)
        barra.pack(fill="x")

        self._crear_boton(
            barra,
            "⬅ Menú Principal",
            self.mostrar_menu_principal,
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
            font=("Segoe UI", 12, "bold"),
            padx=16,
            pady=8,
        ).pack(side="left")

        tk.Label(
            barra,
            text="🏢 EDIFICIO DE LA FIRMA — PISOS Y TEMAS",
            font=("Segoe UI", 17, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["text_on_dark"],
        ).pack(side="left", padx=22)

        frame_der = tk.Frame(barra, bg=COLORES["dark_blue"])
        frame_der.pack(side="right")

        cap_color = (
            COLORES["green_on_dark"]
            if perfil["capital_actual"] > 0
            else COLORES["red_on_dark"]
        )
        tk.Label(
            frame_der,
            text=f"👤 {perfil['nombre']} ({puesto})   |   💰 Capital: ${perfil['capital_actual']:,.2f}",
            font=("Segoe UI", 13, "bold"),
            bg=COLORES["dark_blue"],
            fg=cap_color,
        ).pack(side="left", padx=(0, 16))

        self._crear_boton(
            frame_der,
            "🔄 Reiniciar Campaña",
            self._confirmar_reiniciar_campana,
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
            font=("Segoe UI", 11, "bold"),
            padx=14,
            pady=7,
        ).pack(side="left")

        # Subtítulo explicativo sobre fondo blanco
        info_txt = (
            f"Puesto actual: {puesto}. Supera las 5 rondas de cada piso para ascender de cargo, "
            "aumentar tu salario por ronda y desbloquear el siguiente piso hasta llegar a ser Jefe de la Empresa."
        )
        if perfil["capital_actual"] <= 0:
            info_txt = (
                "⚠️ Tu capital actual es $0.00 (Bancarrota). Al iniciar un piso o pulsar 'Reiniciar Campaña' "
                "se restablecerá tu capital inicial a $50,000.00 manteniendo tus récords históricos."
            )

        tk.Label(
            self.contenedor,
            text=info_txt,
            font=("Segoe UI", 13, "bold" if perfil["capital_actual"] <= 0 else "normal"),
            bg=COLORES["bg"],
            fg=COLORES["red"] if perfil["capital_actual"] <= 0 else COLORES["text"],
            pady=12,
            wraplength=1180,
        ).pack()

        # Cuadrícula 2x3 de Pisos / Temas
        grid_frame = tk.Frame(self.contenedor, bg=COLORES["bg"], padx=32, pady=6)
        grid_frame.pack(fill="both", expand=True)
        for col in range(3):
            grid_frame.columnconfigure(col, weight=1)
        for row in range(2):
            grid_frame.rowconfigure(row, weight=1)

        nivel_desb = perfil["nivel_desbloqueado"]
        completados = set(perfil["niveles_completados"])

        for idx, cfg in enumerate(NIVELES_CONFIG):
            r, c = divmod(idx, 3)
            nid = cfg["id"]
            desbloqueado = nid <= nivel_desb
            completado = nid in completados

            card_bg = COLORES["dark_blue"] if desbloqueado else COLORES["disabled_bg"]
            borde_color = (
                COLORES["green"]
                if completado
                else (COLORES["accent_blue"] if desbloqueado else COLORES["border"])
            )

            card = tk.Frame(
                grid_frame,
                bg=card_bg,
                highlightbackground=borde_color,
                highlightthickness=3,
                padx=20,
                pady=16,
            )
            card.grid(row=r, column=c, sticky="nsew", padx=12, pady=10)

            # Cabecera de tarjeta
            top_c = tk.Frame(card, bg=card_bg)
            top_c.pack(fill="x")

            tk.Label(
                top_c,
                text=f"{cfg['icono']} PISO {cfg['piso']}  •  {cfg['tema']}",
                font=("Segoe UI", 12, "bold"),
                bg=card_bg,
                fg=COLORES["subtext_on_dark"] if desbloqueado else COLORES["disabled_fg"],
            ).pack(side="left")

            estado_txt = (
                "✅ SUPERADO"
                if completado
                else ("🔓 DISPONIBLE" if desbloqueado else "🔒 BLOQUEADO")
            )
            estado_fg = (
                COLORES["green_on_dark"]
                if completado
                else (
                    COLORES["gold_on_dark"]
                    if desbloqueado
                    else COLORES["disabled_fg"]
                )
            )
            tk.Label(
                top_c,
                text=estado_txt,
                font=("Segoe UI", 11, "bold"),
                bg=card_bg,
                fg=estado_fg,
            ).pack(side="right")

            tk.Label(
                card,
                text=cfg["titulo"],
                font=("Segoe UI", 15, "bold"),
                bg=card_bg,
                fg=COLORES["text_on_dark"] if desbloqueado else COLORES["text"],
                anchor="w",
                justify="left",
                wraplength=360,
            ).pack(fill="x", pady=(8, 6))

            tk.Label(
                card,
                text=cfg["subtitulo"],
                font=("Segoe UI", 11),
                bg=card_bg,
                fg=COLORES["subtext_on_dark"] if desbloqueado else COLORES["subtext"],
                anchor="w",
                justify="left",
                wraplength=360,
            ).pack(fill="x", pady=(0, 10))

            # Datos de salario y ascenso
            meta_bg = COLORES["dark_blue_hover"] if desbloqueado else COLORES["surface"]
            meta_box = tk.Frame(card, bg=meta_bg, padx=12, pady=8)
            meta_box.pack(fill="x", pady=(0, 12))

            tk.Label(
                meta_box,
                text=f"💵 Salario/ronda: +${cfg['salario_ronda']:,.0f}   |   TMAR base: {int(cfg['tmar_base']*100)}%",
                font=("Segoe UI", 11, "bold"),
                bg=meta_bg,
                fg=COLORES["gold_on_dark"] if desbloqueado else COLORES["subtext"],
                anchor="w",
            ).pack(fill="x")

            tk.Label(
                meta_box,
                text=f"🎖️ Ascenso al completar: {cfg['puesto_ascenso']}",
                font=("Segoe UI", 11, "bold"),
                bg=meta_bg,
                fg=COLORES["green_on_dark"] if desbloqueado else COLORES["subtext"],
                anchor="w",
            ).pack(fill="x", pady=(2, 0))

            btn_frame = tk.Frame(card, bg=card_bg)
            btn_frame.pack(side="bottom", fill="x")

            if desbloqueado:
                txt_btn = f"▶ Entrar al Piso {cfg['piso']}" if not completado else f"🔁 Repetir Piso {cfg['piso']}"
                self._crear_boton(
                    btn_frame,
                    txt_btn,
                    lambda n=nid: self.iniciar_nivel(n),
                    bg=COLORES["light_blue"],
                    fg=COLORES["dark_blue"],
                    font=("Segoe UI", 13, "bold"),
                    pady=10,
                ).pack(fill="x")
            else:
                self._crear_boton(
                    btn_frame,
                    f"🔒 Completa el Piso {nid - 1} para ascender",
                    lambda: None,
                    state="disabled",
                    font=("Segoe UI", 11, "bold"),
                    pady=10,
                ).pack(fill="x")

    def _confirmar_reiniciar_campana(self):
        if messagebox.askyesno(
            "Reiniciar Campaña",
            "¿Deseas reiniciar tu capital actual a $50,000.00 y volver al Piso 1 (Empleado Novato)?\n\n"
            "Tu tutorial completado y tus récords históricos NO se perderán.",
        ):
            self.gestor.reiniciar_campana_jugador()
            self.mostrar_menu_temas()

    # =========================================================================
    # PANTALLA 3: MENÚ DE TEORÍA Y FÓRMULAS EN CUADROS
    # =========================================================================
    def mostrar_menu_teoria(self, filtro_nivel=0):
        self._limpiar_contenedor()
        perfil = self.gestor.obtener_jugador_actual()
        tutorial_ok = bool(perfil.get("tutorial_completado", False))

        # Barra superior azul oscuro
        barra = tk.Frame(self.contenedor, bg=COLORES["dark_blue"], padx=28, pady=14)
        barra.pack(fill="x")

        self._crear_boton(
            barra,
            "⬅ Menú Principal",
            self.mostrar_menu_principal,
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
            font=("Segoe UI", 12, "bold"),
            padx=16,
            pady=8,
        ).pack(side="left")

        tk.Label(
            barra,
            text="📚 TEORÍA Y FÓRMULAS DE INGENIERÍA ECONÓMICA",
            font=("Segoe UI", 17, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["text_on_dark"],
        ).pack(side="left", padx=22)

        if tutorial_ok:
            self._crear_boton(
                barra,
                "▶ Ir a Jugar",
                self.mostrar_menu_temas,
                bg=COLORES["green"],
                fg=COLORES["text_on_dark"],
                font=("Segoe UI", 12, "bold"),
                padx=18,
                pady=8,
            ).pack(side="right")
        else:
            self._crear_boton(
                barra,
                "📖 Ir al Tutorial",
                lambda: self.mostrar_tutorial(0),
                bg=COLORES["accent_blue"],
                fg=COLORES["text_on_dark"],
                font=("Segoe UI", 12, "bold"),
                padx=18,
                pady=8,
            ).pack(side="right")

        # Filtros por piso / tema
        barra_filtros = tk.Frame(self.contenedor, bg=COLORES["surface"], padx=24, pady=12)
        barra_filtros.pack(fill="x")

        nombres_cortos = {
            1: "Piso 1: VDT e Interés",
            2: "Piso 2: Factores",
            3: "Piso 3: Tasas y Costos",
            4: "Piso 4: VPN / VF / VA",
            5: "Piso 5: TIR / TER / PRI",
            6: "Piso 6: Alternativas",
        }
        opciones_filtro = [(0, "📑 Todos los Pisos")] + [
            (cfg["id"], f"{cfg['icono']} {nombres_cortos.get(cfg['id'], cfg['tema'])}")
            for cfg in NIVELES_CONFIG
        ]

        for nid, etiqueta in opciones_filtro:
            activo = nid == filtro_nivel
            self._crear_boton(
                barra_filtros,
                etiqueta,
                lambda f=nid: self.mostrar_menu_teoria(f),
                bg=COLORES["dark_blue"] if activo else COLORES["bg"],
                fg=COLORES["text_on_dark"] if activo else COLORES["dark_blue"],
                font=("Segoe UI", 11, "bold"),
                padx=14,
                pady=7,
            ).pack(side="left", padx=4)

        # Área desplazable con cuadros de teoría sobre fondo blanco
        area = tk.Frame(self.contenedor, bg=COLORES["bg"])
        area.pack(fill="both", expand=True, padx=24, pady=(10, 14))

        canvas = tk.Canvas(area, bg=COLORES["bg"], highlightthickness=0)
        scrollbar = ttk.Scrollbar(area, orient="vertical", command=canvas.yview)
        inner = tk.Frame(canvas, bg=COLORES["bg"])

        inner_id = canvas.create_window((0, 0), window=inner, anchor="nw")

        def _on_inner_configure(_e):
            canvas.configure(scrollregion=canvas.bbox("all"))

        def _on_canvas_configure(e):
            canvas.itemconfig(inner_id, width=e.width)

        inner.bind("<Configure>", _on_inner_configure)
        canvas.bind("<Configure>", _on_canvas_configure)
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        def _on_mousewheel(e):
            canvas.yview_scroll(int(-1 * (e.delta / 120)), "units")

        self.root.bind_all("<MouseWheel>", _on_mousewheel)

        tarjetas = [
            t
            for t in TARJETAS_TEORIA
            if filtro_nivel == 0 or t["nivel_id"] == filtro_nivel
        ]

        inner.columnconfigure(0, weight=1)
        inner.columnconfigure(1, weight=1)

        for idx, t in enumerate(tarjetas):
            r, c = divmod(idx, 2)
            card = tk.Frame(
                inner,
                bg=COLORES["bg"],
                highlightbackground=COLORES["dark_blue"],
                highlightthickness=2,
            )
            card.grid(row=r, column=c, sticky="nsew", padx=12, pady=12)

            # Cabecera azul oscuro
            head = tk.Frame(card, bg=COLORES["dark_blue"], padx=18, pady=12)
            head.pack(fill="x")

            tk.Label(
                head,
                text=t["categoria"],
                font=("Segoe UI", 11, "bold"),
                bg=COLORES["dark_blue"],
                fg=COLORES["subtext_on_dark"],
                anchor="w",
            ).pack(fill="x")

            tk.Label(
                head,
                text=t["titulo"],
                font=("Segoe UI", 15, "bold"),
                bg=COLORES["dark_blue"],
                fg=COLORES["text_on_dark"],
                anchor="w",
                justify="left",
                wraplength=540,
            ).pack(fill="x", pady=(2, 0))

            body = tk.Frame(card, bg=COLORES["bg"], padx=20, pady=16)
            body.pack(fill="both", expand=True)

            tk.Label(
                body,
                text=t["concepto"],
                font=("Segoe UI", 13),
                bg=COLORES["bg"],
                fg=COLORES["text"],
                anchor="w",
                justify="left",
                wraplength=540,
            ).pack(fill="x", pady=(0, 12))

            # Cuadro de fórmula en azul claro
            formula_box = tk.Frame(
                body,
                bg=COLORES["light_blue"],
                highlightbackground=COLORES["light_blue_border"],
                highlightthickness=2,
                padx=16,
                pady=12,
            )
            formula_box.pack(fill="x", pady=(0, 12))

            tk.Label(
                formula_box,
                text="FÓRMULA CLAVE",
                font=("Segoe UI", 10, "bold"),
                bg=COLORES["light_blue"],
                fg=COLORES["accent_blue"],
                anchor="w",
            ).pack(fill="x")

            tk.Label(
                formula_box,
                text=t["formula"],
                font=("Consolas", 13, "bold"),
                bg=COLORES["light_blue"],
                fg=COLORES["dark_blue"],
                anchor="w",
                justify="left",
                wraplength=520,
            ).pack(fill="x", pady=(4, 0))

            # Regla de decisión
            tk.Label(
                body,
                text=f"✔ Criterio / Clave: {t['regla']}",
                font=("Segoe UI", 12, "italic"),
                bg=COLORES["bg"],
                fg=COLORES["green"],
                anchor="w",
                justify="left",
                wraplength=540,
            ).pack(fill="x")

    # =========================================================================
    # PANTALLA 4: JUEGO EN CURSO (HUD SUPERIOR + 5 RONDAS MEZCLADAS)
    # =========================================================================
    def iniciar_nivel(self, nivel_id):
        perfil = self.gestor.obtener_jugador_actual()
        if not perfil.get("tutorial_completado", False):
            messagebox.showinfo(
                "Tutorial Obligatorio",
                "Debes completar el tutorial antes de empezar a trabajar en los pisos.",
            )
            self.mostrar_tutorial(0)
            return

        if perfil["capital_actual"] <= 0:
            perfil["capital_actual"] = CAPITAL_INICIAL
            self.gestor.actualizar_capital(CAPITAL_INICIAL)

        cfg = next(n for n in NIVELES_CONFIG if n["id"] == nivel_id)
        self.nivel_actual = cfg
        self.capital_sesion = float(perfil["capital_actual"])
        self.capital_inicio_nivel = self.capital_sesion
        self.indice_ronda = 0
        self.intentos_restantes = self.max_intentos
        self.aciertos_nivel = 0
        self.respondidas_nivel = 0
        self.intento_finalizado = False
        self.ejercicios_nivel = generar_ronda_nivel(nivel_id, cfg["tasas_posibles"])
        self.tmar = self.ejercicios_nivel[0].get("tmar", cfg["tmar_base"])

        self._construir_pantalla_juego()
        self._mostrar_ejercicio_actual()

    def _construir_pantalla_juego(self):
        self._limpiar_contenedor()

        # ---------------------------------------------------------------------
        # BARRA SUPERIOR HUD EN AZUL OSCURO:
        # Izquierda: Capital, Salario y TMAR | Centro: Ronda y Piso | Derecha: Intentos
        # ---------------------------------------------------------------------
        hud = tk.Frame(
            self.contenedor,
            bg=COLORES["dark_blue"],
            padx=26,
            pady=14,
        )
        hud.pack(fill="x")
        hud.columnconfigure(0, weight=1)
        hud.columnconfigure(1, weight=1)
        hud.columnconfigure(2, weight=1)

        # IZQUIERDA: Capital, Salario del piso y TMAR
        hud_izq = tk.Frame(hud, bg=COLORES["dark_blue"])
        hud_izq.grid(row=0, column=0, sticky="w")

        self.lbl_hud_capital = tk.Label(
            hud_izq,
            text="",
            font=("Segoe UI", 16, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["green_on_dark"],
        )
        self.lbl_hud_capital.pack(anchor="w")

        self.lbl_hud_tmar = tk.Label(
            hud_izq,
            text="",
            font=("Segoe UI", 12, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["gold_on_dark"],
        )
        self.lbl_hud_tmar.pack(anchor="w")

        # CENTRO: Ronda, Piso y Puesto
        hud_cen = tk.Frame(hud, bg=COLORES["dark_blue"])
        hud_cen.grid(row=0, column=1)

        self.lbl_hud_ronda = tk.Label(
            hud_cen,
            text="",
            font=("Segoe UI", 18, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["text_on_dark"],
        )
        self.lbl_hud_ronda.pack()

        tk.Label(
            hud_cen,
            text=(
                f"{self.nivel_actual['icono']} Piso {self.nivel_actual['piso']}: "
                f"{self.nivel_actual['titulo']}  ({self.nivel_actual['puesto_requerido']})"
            ),
            font=("Segoe UI", 12, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["subtext_on_dark"],
        ).pack()

        # DERECHA: Intentos restantes + botones de apoyo
        hud_der = tk.Frame(hud, bg=COLORES["dark_blue"])
        hud_der.grid(row=0, column=2, sticky="e")

        self.lbl_hud_intentos = tk.Label(
            hud_der,
            text="",
            font=("Segoe UI", 16, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["red_on_dark"],
        )
        self.lbl_hud_intentos.pack(anchor="e")

        mini_btns = tk.Frame(hud_der, bg=COLORES["dark_blue"])
        mini_btns.pack(anchor="e", pady=(6, 0))

        self._crear_boton(
            mini_btns,
            "🧮 Calculadora",
            self.abrir_calculadora,
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
            font=("Segoe UI", 11, "bold"),
            padx=12,
            pady=5,
        ).pack(side="left", padx=(0, 8))

        self._crear_boton(
            mini_btns,
            "🏠 Menú",
            self._confirmar_salir_nivel,
            bg=COLORES["dark_blue_hover"],
            fg=COLORES["text_on_dark"],
            font=("Segoe UI", 11, "bold"),
            padx=12,
            pady=5,
        ).pack(side="left")

        # Zona central desplazable para evitar recortes con fuentes grandes
        area_scroll = tk.Frame(self.contenedor, bg=COLORES["bg"])
        area_scroll.pack(fill="both", expand=True)

        self.canvas_juego = tk.Canvas(
            area_scroll, bg=COLORES["bg"], highlightthickness=0
        )
        scrollbar = ttk.Scrollbar(
            area_scroll, orient="vertical", command=self.canvas_juego.yview
        )
        self.zona_pregunta = tk.Frame(
            self.canvas_juego, bg=COLORES["bg"], padx=50, pady=18
        )

        inner_id = self.canvas_juego.create_window(
            (0, 0), window=self.zona_pregunta, anchor="nw"
        )

        def _on_inner_conf(_e):
            self.canvas_juego.configure(scrollregion=self.canvas_juego.bbox("all"))

        def _on_canvas_conf(e):
            self.canvas_juego.itemconfig(inner_id, width=e.width)

        self.zona_pregunta.bind("<Configure>", _on_inner_conf)
        self.canvas_juego.bind("<Configure>", _on_canvas_conf)
        self.canvas_juego.configure(yscrollcommand=scrollbar.set)

        self.canvas_juego.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        def _on_mousewheel(e):
            if self.canvas_juego and self.canvas_juego.winfo_exists():
                self.canvas_juego.yview_scroll(int(-1 * (e.delta / 120)), "units")

        self.root.bind_all("<MouseWheel>", _on_mousewheel)

    def _actualizar_hud(self):
        cap_fg = (
            COLORES["green_on_dark"]
            if self.capital_sesion > 15000
            else COLORES["red_on_dark"]
        )
        self.lbl_hud_capital.config(
            text=f"💰 Capital: ${self.capital_sesion:,.2f}", fg=cap_fg
        )
        self.lbl_hud_tmar.config(
            text=(
                f"💵 Salario/ronda: +${self.nivel_actual['salario_ronda']:,.0f}   |   "
                f"📈 TMAR (i): {self.tmar * 100:.0f}%"
            )
        )
        self.lbl_hud_ronda.config(
            text=f"🎯 RONDA {self.indice_ronda + 1} / {self.max_rondas}"
        )
        corazones = "❤️" * self.intentos_restantes + "🖤" * (
            self.max_intentos - self.intentos_restantes
        )
        self.lbl_hud_intentos.config(
            text=f"Intentos: {corazones} ({self.intentos_restantes}/{self.max_intentos})"
        )

    def _confirmar_salir_nivel(self):
        if messagebox.askyesno(
            "Salir del Piso",
            f"¿Seguro que deseas salir de este piso y volver al menú?\n\n"
            f"Como no has terminado el intento, tu capital guardado permanecerá intacto (${self.capital_inicio_nivel:,.2f}).",
        ):
            self.mostrar_menu_temas()

    def _finalizar_intento_actual(self, completado):
        """Guarda los resultados del intento en el perfil una sola vez al finalizar el piso."""
        if self.intento_finalizado:
            return
        self.intento_finalizado = True
        self.gestor.finalizar_intento_nivel(
            self.nivel_actual["id"],
            self.capital_sesion,
            self.aciertos_nivel,
            self.respondidas_nivel,
            completado=completado,
        )

    def _mostrar_ejercicio_actual(self):
        self.respuesta_evaluada = False
        self.root.unbind("<Return>")
        for w in self.zona_pregunta.winfo_children():
            w.destroy()

        if self.canvas_juego:
            self.canvas_juego.yview_moveto(0)

        # Sincronizar TMAR del HUD con la TMAR del ejercicio actual
        ej = self.ejercicios_nivel[self.indice_ronda]
        self.tmar = ej.get("tmar", self.nivel_actual["tmar_base"])
        self._actualizar_hud()

        etiquetas_tipo = {
            "calculo": ("🧮 EJERCICIO PRÁCTICO (CÁLCULO)", COLORES["accent_blue"]),
            "seleccion_unica": ("🔘 SELECCIÓN ÚNICA", COLORES["dark_blue"]),
            "seleccion_multiple": ("☑️ SELECCIÓN MÚLTIPLE", COLORES["dark_blue_hover"]),
            "verdadero_falso": ("⚖️ VERDADERO O FALSO", COLORES["accent_blue"]),
        }
        badge_txt, badge_col = etiquetas_tipo[ej["tipo"]]

        # Tarjeta principal del ejercicio sobre fondo blanco
        card = tk.Frame(
            self.zona_pregunta,
            bg=COLORES["bg"],
            highlightbackground=COLORES["dark_blue"],
            highlightthickness=2,
            padx=32,
            pady=24,
        )
        card.pack(fill="both", expand=True)

        # Cabecera del ejercicio
        header_ej = tk.Frame(card, bg=COLORES["bg"])
        header_ej.pack(fill="x", pady=(0, 14))

        tk.Label(
            header_ej,
            text=badge_txt,
            font=("Segoe UI", 12, "bold"),
            bg=badge_col,
            fg=COLORES["text_on_dark"],
            padx=14,
            pady=6,
        ).pack(side="left")

        tk.Label(
            header_ej,
            text=f"  {ej['categoria']}",
            font=("Segoe UI", 14, "bold"),
            bg=COLORES["bg"],
            fg=COLORES["dark_blue"],
        ).pack(side="left", padx=10)

        n_comp = ej.get("periodos_comp", 1)
        rend_pot = self.capital_sesion * ((1 + self.tmar) ** n_comp - 1)
        salario_ronda = self.nivel_actual["salario_ronda"]
        tk.Label(
            header_ej,
            text=f"💵 Salario: +${salario_ronda:,.0f}  |  📈 Interés (n={n_comp}): +${rend_pot:,.2f}",
            font=("Segoe UI", 12, "bold"),
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
            padx=12,
            pady=5,
        ).pack(side="right")

        # Enunciado en texto negro grande
        tk.Label(
            card,
            text=ej["enunciado"],
            font=("Segoe UI", 15),
            bg=COLORES["bg"],
            fg=COLORES["text"],
            anchor="w",
            justify="left",
            wraplength=1080,
        ).pack(fill="x", pady=(4, 16))

        # Tabla de datos en azul claro si el ejercicio incluye parámetros estructurados
        if ej.get("datos"):
            box_datos = tk.Frame(
                card,
                bg=COLORES["light_blue"],
                highlightbackground=COLORES["light_blue_border"],
                highlightthickness=2,
                padx=20,
                pady=12,
            )
            box_datos.pack(fill="x", pady=(0, 16))
            for col in range(2):
                box_datos.columnconfigure(col, weight=1)
            for idx, (k, v) in enumerate(ej["datos"]):
                r, c = divmod(idx, 2)
                fila = tk.Frame(box_datos, bg=COLORES["light_blue"])
                fila.grid(row=r, column=c, sticky="w", padx=12, pady=4)
                tk.Label(
                    fila,
                    text=f"• {k}: ",
                    font=("Segoe UI", 12, "bold"),
                    bg=COLORES["light_blue"],
                    fg=COLORES["dark_blue"],
                ).pack(side="left")
                tk.Label(
                    fila,
                    text=v,
                    font=("Segoe UI", 13, "bold"),
                    bg=COLORES["light_blue"],
                    fg=COLORES["text"],
                ).pack(side="left")

        # Área interactiva según tipo de pregunta
        area_resp = tk.Frame(card, bg=COLORES["bg"])
        area_resp.pack(fill="x", pady=(4, 12))

        if ej["tipo"] == "calculo":
            self._render_calculo(area_resp, ej)
        elif ej["tipo"] == "seleccion_unica":
            self._render_seleccion_unica(area_resp, ej)
        elif ej["tipo"] == "seleccion_multiple":
            self._render_seleccion_multiple(area_resp, ej)
        elif ej["tipo"] == "verdadero_falso":
            self._render_verdadero_falso(area_resp)

        # Panel de feedback (se llena al verificar)
        self.frame_feedback = tk.Frame(card, bg=COLORES["bg"])
        self.frame_feedback.pack(fill="x", pady=(8, 8))

        # Botonera inferior de la tarjeta
        barra_acc = tk.Frame(card, bg=COLORES["bg"])
        barra_acc.pack(side="bottom", fill="x", pady=(12, 0))

        self.btn_verificar = self._crear_boton(
            barra_acc,
            "✅ Verificar Respuesta",
            self._verificar_respuesta,
            bg=COLORES["green"],
            fg=COLORES["text_on_dark"],
            font=("Segoe UI", 14, "bold"),
            padx=26,
            pady=11,
        )
        self.btn_verificar.pack(side="left")

        if ej.get("pista_formula"):
            self._crear_boton(
                barra_acc,
                "💡 Ver Fórmula",
                lambda f=ej["pista_formula"]: self._mostrar_pista(f),
                bg=COLORES["light_blue"],
                fg=COLORES["dark_blue"],
                font=("Segoe UI", 12, "bold"),
                padx=16,
                pady=11,
            ).pack(side="left", padx=12)

        self.btn_siguiente = self._crear_boton(
            barra_acc,
            "➡ Siguiente Ronda",
            self._avanzar_ronda,
            bg=COLORES["accent_blue"],
            fg=COLORES["text_on_dark"],
            font=("Segoe UI", 14, "bold"),
            padx=26,
            pady=11,
            state="disabled",
        )
        self.btn_siguiente.pack(side="right")

        self.lbl_pista_formula = tk.Label(
            barra_acc,
            text="",
            font=("Consolas", 13, "bold"),
            bg=COLORES["bg"],
            fg=COLORES["dark_blue"],
            padx=12,
            pady=6,
        )
        self.lbl_pista_formula.pack(side="left", padx=10)

    def _mostrar_pista(self, formula):
        if self.lbl_pista_formula:
            self.lbl_pista_formula.config(
                text=f"Fórmula: {formula}",
                bg=COLORES["light_blue"],
                fg=COLORES["dark_blue"],
            )

    def _render_calculo(self, parent, ej):
        fila = tk.Frame(
            parent,
            bg=COLORES["light_blue"],
            highlightbackground=COLORES["light_blue_border"],
            highlightthickness=2,
            padx=22,
            pady=18,
        )
        fila.pack(fill="x")

        unidad = ej.get("unidad", "$")
        tk.Label(
            fila,
            text=f"Ingresa tu resultado ({unidad}):",
            font=("Segoe UI", 14, "bold"),
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
        ).pack(side="left", padx=(0, 14))

        self.entry_calculo = tk.Entry(
            fila,
            font=("Consolas", 18, "bold"),
            bg=COLORES["bg"],
            fg=COLORES["text"],
            insertbackground=COLORES["dark_blue"],
            relief="solid",
            bd=2,
            width=18,
        )
        self.entry_calculo.pack(side="left", ipady=7, padx=(0, 10))
        self.entry_calculo.focus_set()

        tk.Label(
            fila,
            text=unidad,
            font=("Segoe UI", 15, "bold"),
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
        ).pack(side="left")

        tk.Label(
            fila,
            text="   (Usa punto decimal, ej: 14886.40 o -580.80)",
            font=("Segoe UI", 11, "italic"),
            bg=COLORES["light_blue"],
            fg=COLORES["subtext"],
        ).pack(side="left", padx=12)

        self.root.bind("<Return>", lambda _e: self._on_enter_key())

    def _render_seleccion_unica(self, parent, ej):
        self.var_opcion_unica = tk.StringVar(value="")
        letras = ["A", "B", "C", "D", "E"]
        for idx, opt in enumerate(ej["opciones"]):
            rb = tk.Radiobutton(
                parent,
                text=f"  {letras[idx]})  {opt}",
                variable=self.var_opcion_unica,
                value=opt,
                font=("Segoe UI", 13, "bold"),
                bg=COLORES["dark_blue"],
                fg=COLORES["text_on_dark"],
                selectcolor=COLORES["accent_blue"],
                activebackground=COLORES["dark_blue_hover"],
                activeforeground=COLORES["text_on_dark"],
                anchor="w",
                justify="left",
                padx=18,
                pady=12,
                indicatoron=True,
                wraplength=1020,
                cursor="hand2",
            )
            rb.pack(fill="x", pady=5)

    def _render_seleccion_multiple(self, parent, ej):
        tk.Label(
            parent,
            text="Marca TODAS las casillas que consideres correctas:",
            font=("Segoe UI", 12, "bold"),
            bg=COLORES["bg"],
            fg=COLORES["dark_blue"],
            anchor="w",
        ).pack(fill="x", pady=(0, 8))

        self.vars_opciones_multiples = []
        for opt in ej["opciones"]:
            var = tk.BooleanVar(value=False)
            self.vars_opciones_multiples.append((opt, var))
            cb = tk.Checkbutton(
                parent,
                text=f"  {opt}",
                variable=var,
                font=("Segoe UI", 13, "bold"),
                bg=COLORES["dark_blue"],
                fg=COLORES["text_on_dark"],
                selectcolor=COLORES["accent_blue"],
                activebackground=COLORES["dark_blue_hover"],
                activeforeground=COLORES["text_on_dark"],
                anchor="w",
                justify="left",
                padx=18,
                pady=11,
                wraplength=1020,
                cursor="hand2",
            )
            cb.pack(fill="x", pady=5)

    def _render_verdadero_falso(self, parent):
        self.var_vf = tk.StringVar(value="")
        fila = tk.Frame(parent, bg=COLORES["bg"])
        fila.pack(fill="x", pady=14)
        fila.columnconfigure(0, weight=1)
        fila.columnconfigure(1, weight=1)

        rb_v = tk.Radiobutton(
            fila,
            text="✅  VERDADERO",
            variable=self.var_vf,
            value="VERDADERO",
            font=("Segoe UI", 17, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["green_on_dark"],
            selectcolor=COLORES["accent_blue"],
            activebackground=COLORES["dark_blue_hover"],
            activeforeground=COLORES["green_on_dark"],
            indicatoron=False,
            padx=22,
            pady=24,
            relief="flat",
            bd=2,
            cursor="hand2",
        )
        rb_v.grid(row=0, column=0, sticky="ew", padx=(0, 14))

        rb_f = tk.Radiobutton(
            fila,
            text="❌  FALSO",
            variable=self.var_vf,
            value="FALSO",
            font=("Segoe UI", 17, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["red_on_dark"],
            selectcolor=COLORES["accent_blue"],
            activebackground=COLORES["dark_blue_hover"],
            activeforeground=COLORES["red_on_dark"],
            indicatoron=False,
            padx=22,
            pady=24,
            relief="flat",
            bd=2,
            cursor="hand2",
        )
        rb_f.grid(row=0, column=1, sticky="ew", padx=(14, 0))

    def _on_enter_key(self):
        if not self.respuesta_evaluada:
            self._verificar_respuesta()
        elif self.btn_siguiente and self.btn_siguiente["state"] == "normal":
            self._avanzar_ronda()

    # =========================================================================
    # EVALUACIÓN DE RESPUESTA + SALARIO + INTERÉS COMPUESTO + 3 INTENTOS
    # IMPORTANTE: El capital guardado NO cambia hasta finalizar el intento del piso.
    # =========================================================================
    def _verificar_respuesta(self):
        if self.respuesta_evaluada:
            return

        ej = self.ejercicios_nivel[self.indice_ronda]
        tipo = ej["tipo"]
        es_correcta = False
        detalle_usuario = ""

        if tipo == "calculo":
            raw = (
                self.entry_calculo.get()
                .strip()
                .replace(",", "")
                .replace("$", "")
                .replace("%", "")
            )
            try:
                val = float(raw)
            except ValueError:
                messagebox.showwarning(
                    "Valor inválido",
                    "Por favor ingresa un número válido (ej: 14886.40 o -580.80).",
                )
                return
            esperado = ej["respuesta_correcta"]
            tol = ej.get("tolerancia", 5.0)
            es_correcta = abs(val - esperado) <= tol
            detalle_usuario = f"Tu respuesta: {val:,.2f} {ej['unidad']}  |  Valor exacto: {esperado:,.2f} {ej['unidad']}"
            self.entry_calculo.config(state="disabled")

        elif tipo == "seleccion_unica":
            sel = self.var_opcion_unica.get()
            if not sel:
                messagebox.showwarning(
                    "Selecciona una opción",
                    "Debes elegir una de las opciones antes de verificar.",
                )
                return
            es_correcta = sel == ej["respuesta_correcta"]
            detalle_usuario = f"Respuesta correcta: {ej['respuesta_correcta']}"

        elif tipo == "seleccion_multiple":
            seleccionadas = {
                opt for opt, var in self.vars_opciones_multiples if var.get()
            }
            if not seleccionadas:
                messagebox.showwarning(
                    "Selecciona opciones",
                    "Debes marcar al menos una opción antes de verificar.",
                )
                return
            correctas = set(ej["respuesta_correcta"])
            es_correcta = seleccionadas == correctas
            detalle_usuario = (
                f"Marcaste {len(seleccionadas & correctas)}/{len(correctas)} correctas"
                + (
                    f" y {len(seleccionadas - correctas)} incorrecta(s)."
                    if (seleccionadas - correctas)
                    else "."
                )
            )

        elif tipo == "verdadero_falso":
            sel = self.var_vf.get()
            if not sel:
                messagebox.showwarning(
                    "Selecciona una respuesta",
                    "Elige VERDADERO o FALSO antes de verificar.",
                )
                return
            val_bool = sel == "VERDADERO"
            es_correcta = val_bool == ej["respuesta_correcta"]
            detalle_usuario = (
                f"Respuesta correcta: {'VERDADERO' if ej['respuesta_correcta'] else 'FALSO'}"
            )

        self.respuesta_evaluada = True
        self.respondidas_nivel += 1
        self.btn_verificar.config(
            state="disabled",
            bg=COLORES["disabled_bg"],
            fg=COLORES["disabled_fg"],
        )

        # --- APLICAR SALARIO DEL PISO + INTERÉS COMPUESTO EN SESIÓN ---
        capital_antes = self.capital_sesion
        n_comp = ej.get("periodos_comp", 1)
        salario_ronda = self.nivel_actual["salario_ronda"]

        if es_correcta:
            self.aciertos_nivel += 1
            rendimiento = round(
                capital_antes * (((1.0 + self.tmar) ** n_comp) - 1.0), 2
            )
            nuevo_capital = round(capital_antes + rendimiento + salario_ronda, 2)
            self.capital_sesion = nuevo_capital
            formula_cap = (
                f"Acierto: Salario Piso {self.nivel_actual['piso']} (+${salario_ronda:,.2f}) + "
                f"Interés Compuesto (${capital_antes:,.2f}×[(1+{self.tmar:.2f})^{n_comp}−1] = +${rendimiento:,.2f}) "
                f"→ Capital sesión: ${nuevo_capital:,.2f}"
            )
        else:
            self.intentos_restantes -= 1
            n_penal = 2.0 if tipo != "calculo" else 2.5
            base_riesgo = max(capital_antes, 15000.0)
            perdida = round(
                base_riesgo * (((1.0 + self.tmar) ** n_penal) - 1.0), 2
            )
            nuevo_capital = round(max(0.0, capital_antes - perdida), 2)
            self.capital_sesion = nuevo_capital
            formula_cap = (
                f"Pérdida Compuesta (Error): ΔC = −${base_riesgo:,.2f}×[(1+{self.tmar:.2f})^{n_penal}−1] "
                f"= −${perdida:,.2f}  →  Capital sesión: ${nuevo_capital:,.2f}"
            )

        self._actualizar_hud()
        self._mostrar_feedback(
            es_correcta, detalle_usuario, ej["explicacion"], formula_cap
        )

        # Si el intento terminó por derrota (bancarrota o 3 errores), ahora sí se guarda el resultado del intento
        if self.capital_sesion <= 0:
            self._finalizar_intento_actual(completado=False)
            self.root.after(450, lambda: self._mostrar_modal_derrota("bancarrota"))
            return
        if self.intentos_restantes <= 0:
            self._finalizar_intento_actual(completado=False)
            self.root.after(450, lambda: self._mostrar_modal_derrota("intentos"))
            return

        # Habilitar siguiente ronda
        texto_sig = (
            "🏁 Ver Resultados del Piso"
            if self.indice_ronda == self.max_rondas - 1
            else "➡ Siguiente Ronda"
        )
        self.btn_siguiente.config(
            text=texto_sig,
            state="normal",
            bg=COLORES["accent_blue"],
            fg=COLORES["text_on_dark"],
            cursor="hand2",
        )
        self.root.bind("<Return>", lambda _e: self._avanzar_ronda())

    def _mostrar_feedback(self, es_correcta, detalle, explicacion, formula_cap):
        for w in self.frame_feedback.winfo_children():
            w.destroy()

        bg_box = COLORES["green_bg"] if es_correcta else COLORES["red_bg"]
        borde = COLORES["green"] if es_correcta else COLORES["red"]
        titulo = "✅ ¡RESPUESTA CORRECTA!" if es_correcta else "❌ RESPUESTA INCORRECTA"

        box = tk.Frame(
            self.frame_feedback,
            bg=bg_box,
            highlightbackground=borde,
            highlightthickness=2,
            padx=20,
            pady=14,
        )
        box.pack(fill="x")

        tk.Label(
            box,
            text=f"{titulo}   —   {detalle}",
            font=("Segoe UI", 13, "bold"),
            bg=bg_box,
            fg=borde,
            anchor="w",
            justify="left",
            wraplength=1040,
        ).pack(fill="x")

        tk.Label(
            box,
            text=explicacion,
            font=("Segoe UI", 12),
            bg=bg_box,
            fg=COLORES["text"],
            anchor="w",
            justify="left",
            wraplength=1040,
        ).pack(fill="x", pady=(6, 8))

        tk.Label(
            box,
            text=formula_cap,
            font=("Consolas", 12, "bold"),
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
            anchor="w",
            justify="left",
            padx=12,
            pady=6,
            wraplength=1020,
        ).pack(fill="x")

    def _avanzar_ronda(self):
        self.indice_ronda += 1
        if self.indice_ronda >= self.max_rondas:
            self._completar_nivel_actual()
        else:
            self._mostrar_ejercicio_actual()

    # =========================================================================
    # MODALES DE RESULTADO: DERROTA (3 ERRORES / $0) Y ASCENSO DE PISO
    # =========================================================================
    def _mostrar_modal_derrota(self, motivo):
        self._finalizar_intento_actual(completado=False)

        modal = tk.Toplevel(self.root)
        modal.title("Piso Fallido")
        modal.configure(bg=COLORES["bg"])
        modal.resizable(False, False)
        modal.transient(self.root)
        modal.grab_set()
        modal.protocol("WM_DELETE_WINDOW", lambda: None)
        self._centrar_modal(modal, 640, 440)

        if motivo == "bancarrota":
            titulo = "💸 ¡BANCARROTA! CAPITAL EN $0.00"
            desc = (
                "Las pérdidas por interés compuesto han llevado tu capital a $0.00.\n"
                "Has terminado este intento sin fondos."
            )
        else:
            titulo = "💔 PISO FALLIDO (3 ERRORES)"
            desc = (
                f"Cometiste 3 errores en el Piso {self.nivel_actual['piso']} ({self.nivel_actual['titulo']}).\n"
                "Debes superar las 5 rondas para ascender al siguiente puesto."
            )

        header = tk.Frame(modal, bg=COLORES["red"], padx=20, pady=16)
        header.pack(fill="x")
        tk.Label(
            header,
            text=titulo,
            font=("Segoe UI", 18, "bold"),
            bg=COLORES["red"],
            fg=COLORES["text_on_dark"],
        ).pack()

        tk.Label(
            modal,
            text=desc,
            font=("Segoe UI", 13),
            bg=COLORES["bg"],
            fg=COLORES["text"],
            justify="center",
            wraplength=580,
        ).pack(pady=(20, 16))

        resumen = tk.Frame(
            modal,
            bg=COLORES["light_blue"],
            highlightbackground=COLORES["light_blue_border"],
            highlightthickness=2,
            padx=22,
            pady=14,
        )
        resumen.pack(fill="x", padx=34, pady=(0, 22))
        tk.Label(
            resumen,
            text=(
                f"Ronda alcanzada: {self.indice_ronda + 1} / {self.max_rondas}   |   "
                f"Aciertos: {self.aciertos_nivel}\n"
                f"Capital inicial del piso: ${self.capital_inicio_nivel:,.2f}   →   "
                f"Capital final del intento: ${self.capital_sesion:,.2f}"
            ),
            font=("Segoe UI", 12, "bold"),
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
            justify="center",
        ).pack()

        btns = tk.Frame(modal, bg=COLORES["bg"])
        btns.pack(pady=4)

        def reintentar():
            if self.capital_sesion <= 0:
                self.gestor.actualizar_capital(CAPITAL_INICIAL)
            modal.destroy()
            self.iniciar_nivel(self.nivel_actual["id"])

        def volver_menu():
            modal.destroy()
            self.mostrar_menu_principal()

        self._crear_boton(
            btns,
            "🔄 Reintentar desde el inicio del piso",
            reintentar,
            bg=COLORES["dark_blue"],
            fg=COLORES["text_on_dark"],
            font=("Segoe UI", 13, "bold"),
            padx=22,
            pady=11,
        ).pack(pady=(0, 10), fill="x")

        self._crear_boton(
            btns,
            "🏠 Volver al Menú Principal",
            volver_menu,
            bg=COLORES["surface"],
            fg=COLORES["dark_blue"],
            font=("Segoe UI", 13, "bold"),
            padx=22,
            pady=11,
        ).pack(fill="x")

    def _completar_nivel_actual(self):
        nid = self.nivel_actual["id"]
        self._finalizar_intento_actual(completado=True)

        modal = tk.Toplevel(self.root)
        modal.title("¡Ascenso Corporativo!")
        modal.configure(bg=COLORES["bg"])
        modal.resizable(False, False)
        modal.transient(self.root)
        modal.grab_set()
        self._centrar_modal(modal, 680, 500)

        es_ultimo = nid == TOTAL_NIVELES
        titulo = (
            "👑 ¡FELICIDADES! ERES EL JEFE DE LA EMPRESA (CEO)"
            if es_ultimo
            else f"🎉 ¡PISO {nid} SUPERADO — HAS ASCENDIDO!"
        )

        header = tk.Frame(modal, bg=COLORES["dark_blue"], padx=20, pady=18)
        header.pack(fill="x")

        tk.Label(
            header,
            text=titulo,
            font=("Segoe UI", 17, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["green_on_dark"],
        ).pack()

        tk.Label(
            header,
            text=f"{self.nivel_actual['tema']}: {self.nivel_actual['titulo']}",
            font=("Segoe UI", 12, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["subtext_on_dark"],
        ).pack(pady=(4, 0))

        delta_nivel = self.capital_sesion - self.capital_inicio_nivel
        signo = "+" if delta_nivel >= 0 else ""

        resumen = tk.Frame(
            modal,
            bg=COLORES["light_blue"],
            highlightbackground=COLORES["light_blue_border"],
            highlightthickness=2,
            padx=24,
            pady=16,
        )
        resumen.pack(fill="x", padx=32, pady=(20, 16))

        tk.Label(
            resumen,
            text=(
                f"🎖️ Nuevo Puesto:          {self.nivel_actual['puesto_ascenso']}\n"
                f"🎯 Aciertos en el piso:    {self.aciertos_nivel} / {self.max_rondas}\n"
                f"❤️ Intentos restantes:     {self.intentos_restantes} / {self.max_intentos}\n"
                f"💰 Capital al iniciar:     ${self.capital_inicio_nivel:,.2f}\n"
                f"💎 Capital acumulado:      ${self.capital_sesion:,.2f}  ({signo}${delta_nivel:,.2f})"
            ),
            font=("Consolas", 13, "bold"),
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
            justify="left",
        ).pack(anchor="w")

        if not es_ultimo:
            siguiente_cfg = next(n for n in NIVELES_CONFIG if n["id"] == nid + 1)
            tk.Label(
                modal,
                text=(
                    f"🔓 ¡Desbloqueaste el Piso {nid + 1}!\n"
                    f"💵 Aumento salarial: ahora ganarás +${siguiente_cfg['salario_ronda']:,.0f} por ronda acertada."
                ),
                font=("Segoe UI", 12, "bold"),
                bg=COLORES["bg"],
                fg=COLORES["green"],
                justify="center",
            ).pack(pady=(0, 18))
        else:
            tk.Label(
                modal,
                text="🏆 Completaste los 6 pisos de TechCorp Empire y alcanzaste la cima de la firma.",
                font=("Segoe UI", 13, "bold"),
                bg=COLORES["bg"],
                fg=COLORES["green"],
                justify="center",
                wraplength=600,
            ).pack(pady=(0, 18))

        btns = tk.Frame(modal, bg=COLORES["bg"])
        btns.pack()

        if not es_ultimo:
            self._crear_boton(
                btns,
                f"➡ Subir al Piso {nid + 1}",
                lambda: (modal.destroy(), self.iniciar_nivel(nid + 1)),
                bg=COLORES["green"],
                fg=COLORES["text_on_dark"],
                font=("Segoe UI", 13, "bold"),
                padx=20,
                pady=10,
            ).pack(side="left", padx=6)

        self._crear_boton(
            btns,
            "🏢 Edificio (Pisos)",
            lambda: (modal.destroy(), self.mostrar_menu_temas()),
            bg=COLORES["accent_blue"],
            fg=COLORES["text_on_dark"],
            font=("Segoe UI", 13, "bold"),
            padx=18,
            pady=10,
        ).pack(side="left", padx=6)

        self._crear_boton(
            btns,
            "🏠 Menú",
            lambda: (modal.destroy(), self.mostrar_menu_principal()),
            bg=COLORES["dark_blue"],
            fg=COLORES["text_on_dark"],
            font=("Segoe UI", 13, "bold"),
            padx=18,
            pady=10,
        ).pack(side="left", padx=6)

    # =========================================================================
    # HERRAMIENTA AUXILIAR: CALCULADORA FINANCIERA Y DE FACTORES IE
    # =========================================================================
    def abrir_calculadora(self):
        calc = tk.Toplevel(self.root)
        calc.title("Calculadora Financiera IE")
        calc.configure(bg=COLORES["bg"])
        calc.geometry("520x540")
        calc.resizable(False, False)
        calc.transient(self.root)

        header = tk.Frame(calc, bg=COLORES["dark_blue"], padx=18, pady=14)
        header.pack(fill="x")

        tk.Label(
            header,
            text="🧮 Calculadora Rápida & Factores IE",
            font=("Segoe UI", 15, "bold"),
            bg=COLORES["dark_blue"],
            fg=COLORES["text_on_dark"],
        ).pack()

        # Evaluador de expresiones matemáticas
        box_expr = tk.Frame(
            calc,
            bg=COLORES["surface"],
            highlightbackground=COLORES["border"],
            highlightthickness=1,
            padx=16,
            pady=14,
        )
        box_expr.pack(fill="x", padx=20, pady=(14, 8))

        tk.Label(
            box_expr,
            text="Expresión (ej: 50000*(1.12**5), log(2)/log(1.12), exp(0.12)-1):",
            font=("Segoe UI", 11),
            bg=COLORES["surface"],
            fg=COLORES["subtext"],
            anchor="w",
        ).pack(fill="x")

        entry_expr = tk.Entry(
            box_expr,
            font=("Consolas", 14, "bold"),
            bg=COLORES["bg"],
            fg=COLORES["text"],
            insertbackground=COLORES["dark_blue"],
            relief="solid",
            bd=1,
        )
        entry_expr.pack(fill="x", ipady=7, pady=8)

        lbl_res_expr = tk.Label(
            box_expr,
            text="Resultado: —",
            font=("Consolas", 14, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["green"],
            anchor="w",
        )
        lbl_res_expr.pack(fill="x")

        entorno_seguro = {
            "__builtins__": {},
            "log": math.log,
            "ln": math.log,
            "log10": math.log10,
            "exp": math.exp,
            "sqrt": math.sqrt,
            "pow": pow,
            "e": math.e,
            "abs": abs,
        }

        def evaluar_expr(_e=None):
            txt = entry_expr.get().strip().replace("^", "**")
            if not txt:
                return
            try:
                val = eval(txt, entorno_seguro, {})
                lbl_res_expr.config(text=f"Resultado: {val:,.6f}", fg=COLORES["green"])
            except Exception:
                lbl_res_expr.config(text="Error en expresión", fg=COLORES["red"])

        entry_expr.bind("<Return>", evaluar_expr)
        self._crear_boton(
            box_expr,
            "Calcular Expresión",
            evaluar_expr,
            bg=COLORES["dark_blue"],
            fg=COLORES["text_on_dark"],
            font=("Segoe UI", 12, "bold"),
            pady=8,
        ).pack(fill="x", pady=(8, 0))

        # Tabla rápida de factores (i%, N) en azul claro
        box_fac = tk.Frame(
            calc,
            bg=COLORES["light_blue"],
            highlightbackground=COLORES["light_blue_border"],
            highlightthickness=2,
            padx=16,
            pady=14,
        )
        box_fac.pack(fill="both", expand=True, padx=20, pady=(8, 18))

        tk.Label(
            box_fac,
            text="Consulta de Factores de Interés Compuesto",
            font=("Segoe UI", 12, "bold"),
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
        ).pack(anchor="w", pady=(0, 8))

        fila_in = tk.Frame(box_fac, bg=COLORES["light_blue"])
        fila_in.pack(fill="x")

        tk.Label(
            fila_in,
            text="i (%):",
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
            font=("Segoe UI", 12, "bold"),
        ).pack(side="left")
        e_i = tk.Entry(
            fila_in,
            width=8,
            font=("Consolas", 13, "bold"),
            bg=COLORES["bg"],
            fg=COLORES["text"],
            relief="solid",
            bd=1,
        )
        e_i.insert(0, str(int(self.tmar * 100)))
        e_i.pack(side="left", padx=(6, 14), ipady=4)

        tk.Label(
            fila_in,
            text="N:",
            bg=COLORES["light_blue"],
            fg=COLORES["dark_blue"],
            font=("Segoe UI", 12, "bold"),
        ).pack(side="left")
        e_n = tk.Entry(
            fila_in,
            width=8,
            font=("Consolas", 13, "bold"),
            bg=COLORES["bg"],
            fg=COLORES["text"],
            relief="solid",
            bd=1,
        )
        e_n.insert(0, "5")
        e_n.pack(side="left", padx=(6, 14), ipady=4)

        lbl_factores = tk.Label(
            box_fac,
            text="",
            font=("Consolas", 12, "bold"),
            bg=COLORES["bg"],
            fg=COLORES["dark_blue"],
            justify="left",
            anchor="nw",
            padx=14,
            pady=12,
        )

        def calcular_factores():
            try:
                i_val = float(e_i.get()) / 100.0
                n_val = float(e_n.get())
                if n_val <= 0:
                    raise ValueError
                txt = (
                    f"(F/P, {i_val*100:.2f}%, {n_val:g}) = {factor_fp(i_val, n_val):.5f}\n"
                    f"(P/F, {i_val*100:.2f}%, {n_val:g}) = {factor_pf(i_val, n_val):.5f}\n"
                    f"(F/A, {i_val*100:.2f}%, {n_val:g}) = {factor_fa(i_val, n_val):.5f}\n"
                    f"(P/A, {i_val*100:.2f}%, {n_val:g}) = {factor_pa(i_val, n_val):.5f}\n"
                    f"(A/F, {i_val*100:.2f}%, {n_val:g}) = {factor_af(i_val, n_val):.5f}\n"
                    f"(A/P, {i_val*100:.2f}%, {n_val:g}) = {factor_ap(i_val, n_val):.5f}"
                )
                lbl_factores.config(text=txt, fg=COLORES["dark_blue"])
            except Exception:
                lbl_factores.config(
                    text="Ingresa valores válidos para i(%) y N > 0.",
                    fg=COLORES["red"],
                )

        self._crear_boton(
            fila_in,
            "Obtener",
            calcular_factores,
            bg=COLORES["dark_blue"],
            fg=COLORES["text_on_dark"],
            font=("Segoe UI", 11, "bold"),
            padx=14,
            pady=5,
        ).pack(side="left")

        lbl_factores.pack(fill="both", expand=True, pady=(10, 0))
        calcular_factores()

    def salir_juego(self):
        self.gestor.guardar()
        self.root.destroy()


def main():
    root = tk.Tk()
    JuegoIngenieriaEconomica(root)
    root.mainloop()


if __name__ == "__main__":
    main()
