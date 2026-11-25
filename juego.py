import math
import random
import tkinter as tk
from tkinter import messagebox, ttk

from datos_teoria import NIVELES_CONFIG, TARJETAS_TEORIA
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


# Paleta moderna oscura inspirada en finanzas & academia (Catppuccin Mocha)
COLORES = {
    "bg": "#11111B",
    "surface": "#1E1E2E",
    "card": "#26263A",
    "card_hover": "#313244",
    "border": "#45475A",
    "text": "#CDD6F4",
    "subtext": "#A6ADC8",
    "blue": "#89B4FA",
    "teal": "#94E2D5",
    "green": "#A6E3A1",
    "yellow": "#F9E2AF",
    "peach": "#FAB387",
    "red": "#F38BA8",
    "mauve": "#CBA6F7",
    "dark_text": "#11111B",
}


class JuegoIngenieriaEconomica:
    def __init__(self, root):
        self.root = root
        self.root.title("TechCorp Empire — Simulador de Ingeniería Económica (UNIMAR)")
        self.root.configure(bg=COLORES["bg"])

        # Pantalla completa con bordes (ventana maximizada)
        self._activar_pantalla_completa_con_bordes()

        # Gestor de jugadores y récords
        self.gestor = GestorDatos()

        # Estado de la sesión actual de un nivel
        self.nivel_actual = None
        self.ejercicios_nivel = []
        self.indice_ronda = 0
        self.max_rondas = 5
        self.max_intentos = 3
        self.intentos_restantes = 3
        self.aciertos_nivel = 0
        self.tmar = 0.12
        self.capital_sesion = CAPITAL_INICIAL
        self.capital_inicio_nivel = CAPITAL_INICIAL
        self.respuesta_evaluada = False

        # Controles de respuesta dinámicos
        self.entry_calculo = None
        self.var_opcion_unica = None
        self.vars_opciones_multiples = []
        self.var_vf = None
        self.lbl_pista_formula = None
        self.frame_feedback = None
        self.btn_verificar = None
        self.btn_siguiente = None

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
        self.root.minsize(1024, 680)

    def _configurar_estilos(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Records.Treeview",
            background=COLORES["card"],
            foreground=COLORES["text"],
            fieldbackground=COLORES["card"],
            rowheight=30,
            font=("Segoe UI", 10),
            borderwidth=0,
        )
        style.configure(
            "Records.Treeview.Heading",
            background=COLORES["card_hover"],
            foreground=COLORES["blue"],
            font=("Segoe UI", 10, "bold"),
            relief="flat",
        )
        style.map(
            "Records.Treeview",
            background=[("selected", "#3B3E5B")],
            foreground=[("selected", "#FFFFFF")],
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
        bg=COLORES["blue"],
        fg=COLORES["dark_text"],
        font=("Segoe UI", 12, "bold"),
        padx=22,
        pady=10,
        width=None,
        state="normal",
    ):
        btn = tk.Button(
            parent,
            text=texto,
            command=comando,
            bg=bg if state == "normal" else COLORES["border"],
            fg=fg if state == "normal" else COLORES["subtext"],
            activebackground=bg,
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

    # =========================================================================
    # PANTALLA 1: MENÚ PRINCIPAL (TÍTULO, JUGADOR, BOTONES Y 2 TABLAS RÉCORDS)
    # =========================================================================
    def mostrar_menu_principal(self):
        self._limpiar_contenedor()
        perfil = self.gestor.obtener_jugador_actual()

        # Barra superior de identidad y cambio de jugador
        barra_top = tk.Frame(
            self.contenedor, bg=COLORES["surface"], padx=28, pady=14
        )
        barra_top.pack(fill="x")

        tk.Label(
            barra_top,
            text="🎓 UNIVERSIDAD DE MARGARITA • INGENIERÍA ECONÓMICA (INE0904341)",
            font=("Segoe UI", 10, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["subtext"],
        ).pack(side="left")

        frame_jugador = tk.Frame(barra_top, bg=COLORES["surface"])
        frame_jugador.pack(side="right")

        tk.Label(
            frame_jugador,
            text=f"👤 Jugador activo: {perfil['nombre']}   |   💰 Capital: ${perfil['capital_actual']:,.2f}   |   🔓 Nivel: {perfil['nivel_desbloqueado']}/{TOTAL_NIVELES}",
            font=("Segoe UI", 10, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["teal"],
        ).pack(side="left", padx=(0, 14))

        self._crear_boton(
            frame_jugador,
            "🔄 Cambiar de Jugador",
            self.abrir_selector_jugador,
            bg=COLORES["mauve"],
            fg=COLORES["dark_text"],
            font=("Segoe UI", 10, "bold"),
            padx=14,
            pady=6,
        ).pack(side="left")

        # Cuerpo principal
        cuerpo = tk.Frame(self.contenedor, bg=COLORES["bg"], padx=40, pady=20)
        cuerpo.pack(fill="both", expand=True)

        # Cabecera / Título central
        hero = tk.Frame(cuerpo, bg=COLORES["bg"])
        hero.pack(fill="x", pady=(10, 18))

        tk.Label(
            hero,
            text="🏛️ TECHCORP EMPIRE",
            font=("Segoe UI", 34, "bold"),
            bg=COLORES["bg"],
            fg=COLORES["blue"],
        ).pack()

        tk.Label(
            hero,
            text="Simulador Interactivo de Ingeniería Económica — Evaluación de Proyectos y Capital Compuesto",
            font=("Segoe UI", 13),
            bg=COLORES["bg"],
            fg=COLORES["subtext"],
        ).pack(pady=(4, 16))

        # Botones principales: Jugar, Teoría, Salir
        frame_btns = tk.Frame(hero, bg=COLORES["bg"])
        frame_btns.pack(pady=6)

        self._crear_boton(
            frame_btns,
            "▶  JUGAR",
            self.mostrar_menu_temas,
            bg=COLORES["green"],
            fg=COLORES["dark_text"],
            font=("Segoe UI", 14, "bold"),
            padx=34,
            pady=13,
            width=14,
        ).grid(row=0, column=0, padx=14)

        self._crear_boton(
            frame_btns,
            "📚  TEORÍA",
            self.mostrar_menu_teoria,
            bg=COLORES["blue"],
            fg=COLORES["dark_text"],
            font=("Segoe UI", 14, "bold"),
            padx=34,
            pady=13,
            width=14,
        ).grid(row=0, column=1, padx=14)

        self._crear_boton(
            frame_btns,
            "🚪  SALIR",
            self.salir_juego,
            bg=COLORES["red"],
            fg=COLORES["dark_text"],
            font=("Segoe UI", 14, "bold"),
            padx=34,
            pady=13,
            width=14,
        ).grid(row=0, column=2, padx=14)

        # Panel con las DOS tablas de mejores resultados
        frame_tablas = tk.Frame(cuerpo, bg=COLORES["bg"])
        frame_tablas.pack(fill="both", expand=True, pady=(20, 10))
        frame_tablas.columnconfigure(0, weight=1)
        frame_tablas.columnconfigure(1, weight=1)
        frame_tablas.rowconfigure(0, weight=1)

        # Tabla 1: Mejores resultados en aciertos
        card_aciertos = tk.Frame(
            frame_tablas,
            bg=COLORES["surface"],
            highlightbackground=COLORES["border"],
            highlightthickness=1,
            padx=18,
            pady=16,
        )
        card_aciertos.grid(row=0, column=0, sticky="nsew", padx=(0, 14))

        tk.Label(
            card_aciertos,
            text="🏆 Mejores Resultados en Aciertos",
            font=("Segoe UI", 14, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["yellow"],
        ).pack(anchor="w", pady=(0, 10))

        cols_a = ("pos", "jugador", "aciertos", "racha", "precision")
        tree_a = ttk.Treeview(
            card_aciertos,
            columns=cols_a,
            show="headings",
            style="Records.Treeview",
            height=8,
        )
        tree_a.heading("pos", text="#")
        tree_a.heading("jugador", text="Jugador")
        tree_a.heading("aciertos", text="Aciertos Totales")
        tree_a.heading("racha", text="Mejor Nivel (/5)")
        tree_a.heading("precision", text="Precisión")

        tree_a.column("pos", width=45, anchor="center")
        tree_a.column("jugador", width=180, anchor="w")
        tree_a.column("aciertos", width=120, anchor="center")
        tree_a.column("racha", width=115, anchor="center")
        tree_a.column("precision", width=95, anchor="center")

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
            highlightbackground=COLORES["border"],
            highlightthickness=1,
            padx=18,
            pady=16,
        )
        card_capital.grid(row=0, column=1, sticky="nsew", padx=(14, 0))

        tk.Label(
            card_capital,
            text="💎 Máximo Capital Adquirido",
            font=("Segoe UI", 14, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["green"],
        ).pack(anchor="w", pady=(0, 10))

        cols_c = ("pos", "jugador", "max_cap", "cap_actual", "niveles")
        tree_c = ttk.Treeview(
            card_capital,
            columns=cols_c,
            show="headings",
            style="Records.Treeview",
            height=8,
        )
        tree_c.heading("pos", text="#")
        tree_c.heading("jugador", text="Jugador")
        tree_c.heading("max_cap", text="Máx. Capital")
        tree_c.heading("cap_actual", text="Capital Actual")
        tree_c.heading("niveles", text="Completados")

        tree_c.column("pos", width=45, anchor="center")
        tree_c.column("jugador", width=165, anchor="w")
        tree_c.column("max_cap", width=135, anchor="e")
        tree_c.column("cap_actual", width=135, anchor="e")
        tree_c.column("niveles", width=100, anchor="center")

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
            text="💡 Reglas: Niveles enlazados por capital compuesto • 5 rondas mezcladas por nivel • Máximo 3 errores por nivel • Si tu capital llega a $0 pierdes.",
            font=("Segoe UI", 10),
            bg=COLORES["bg"],
            fg=COLORES["subtext"],
            pady=10,
        ).pack(side="bottom")

    # =========================================================================
    # MODAL: CAMBIAR / CREAR / ELIMINAR JUGADOR
    # =========================================================================
    def abrir_selector_jugador(self):
        modal = tk.Toplevel(self.root)
        modal.title("Gestión de Jugadores")
        modal.configure(bg=COLORES["surface"])
        modal.geometry("520x480")
        modal.resizable(False, False)
        modal.transient(self.root)
        modal.grab_set()

        # Centrar modal
        self.root.update_idletasks()
        x = self.root.winfo_rootx() + (self.root.winfo_width() - 520) // 2
        y = self.root.winfo_rooty() + (self.root.winfo_height() - 480) // 2
        modal.geometry(f"+{max(0, x)}+{max(0, y)}")

        tk.Label(
            modal,
            text="👤 Seleccionar o Crear Jugador",
            font=("Segoe UI", 15, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["blue"],
        ).pack(pady=(18, 6))

        tk.Label(
            modal,
            text="Cada jugador mantiene su propio capital, progreso de niveles y récords.",
            font=("Segoe UI", 10),
            bg=COLORES["surface"],
            fg=COLORES["subtext"],
        ).pack(pady=(0, 12))

        frame_lista = tk.Frame(modal, bg=COLORES["surface"], padx=24)
        frame_lista.pack(fill="both", expand=True)

        listbox = tk.Listbox(
            frame_lista,
            bg=COLORES["card"],
            fg=COLORES["text"],
            selectbackground=COLORES["blue"],
            selectforeground=COLORES["dark_text"],
            font=("Segoe UI", 11),
            relief="flat",
            height=9,
            activestyle="none",
        )
        listbox.pack(fill="both", expand=True)

        def recargar_lista():
            listbox.delete(0, tk.END)
            actual = self.gestor.datos["jugador_actual"]
            for i, nombre in enumerate(self.gestor.listar_jugadores()):
                p = self.gestor.datos["jugadores"][nombre]
                marca = "★ " if nombre == actual else "   "
                listbox.insert(
                    tk.END,
                    f"{marca}{nombre}  —  Capital: ${p['capital_actual']:,.2f}  |  Aciertos: {p['aciertos_totales']}",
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

        frame_acc = tk.Frame(modal, bg=COLORES["surface"], pady=10)
        frame_acc.pack()
        self._crear_boton(
            frame_acc,
            "✅ Usar Seleccionado",
            seleccionar,
            bg=COLORES["green"],
            font=("Segoe UI", 10, "bold"),
            padx=16,
            pady=7,
        ).pack(side="left", padx=6)
        self._crear_boton(
            frame_acc,
            "🗑 Eliminar",
            eliminar,
            bg=COLORES["red"],
            font=("Segoe UI", 10, "bold"),
            padx=14,
            pady=7,
        ).pack(side="left", padx=6)

        # Crear nuevo jugador
        sep = tk.Frame(modal, bg=COLORES["border"], height=1)
        sep.pack(fill="x", padx=24, pady=8)

        frame_nuevo = tk.Frame(modal, bg=COLORES["surface"], padx=24, pady=8)
        frame_nuevo.pack(fill="x")

        tk.Label(
            frame_nuevo,
            text="Nuevo jugador:",
            font=("Segoe UI", 10, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["text"],
        ).pack(anchor="w")

        fila_in = tk.Frame(frame_nuevo, bg=COLORES["surface"])
        fila_in.pack(fill="x", pady=(6, 12))

        entry_nuevo = tk.Entry(
            fila_in,
            font=("Segoe UI", 11),
            bg=COLORES["card"],
            fg=COLORES["text"],
            insertbackground=COLORES["text"],
            relief="flat",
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
            bg=COLORES["blue"],
            font=("Segoe UI", 10, "bold"),
            padx=14,
            pady=7,
        ).pack(side="left")

    # =========================================================================
    # PANTALLA 2: MENÚ DE SELECCIÓN DE TEMAS / NIVELES ENLAZADOS
    # =========================================================================
    def mostrar_menu_temas(self):
        self._limpiar_contenedor()
        perfil = self.gestor.obtener_jugador_actual()

        # Barra superior
        barra = tk.Frame(self.contenedor, bg=COLORES["surface"], padx=28, pady=14)
        barra.pack(fill="x")

        self._crear_boton(
            barra,
            "⬅ Menú Principal",
            self.mostrar_menu_principal,
            bg=COLORES["card_hover"],
            fg=COLORES["text"],
            font=("Segoe UI", 10, "bold"),
            padx=14,
            pady=7,
        ).pack(side="left")

        tk.Label(
            barra,
            text="🎯 SELECCIÓN DE TEMAS Y NIVELES",
            font=("Segoe UI", 16, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["blue"],
        ).pack(side="left", padx=22)

        frame_der = tk.Frame(barra, bg=COLORES["surface"])
        frame_der.pack(side="right")

        cap_color = COLORES["green"] if perfil["capital_actual"] > 0 else COLORES["red"]
        tk.Label(
            frame_der,
            text=f"👤 {perfil['nombre']}   |   💰 Capital Total: ${perfil['capital_actual']:,.2f}",
            font=("Segoe UI", 12, "bold"),
            bg=COLORES["surface"],
            fg=cap_color,
        ).pack(side="left", padx=(0, 16))

        self._crear_boton(
            frame_der,
            "🔄 Reiniciar Campaña",
            self._confirmar_reiniciar_campana,
            bg=COLORES["peach"],
            fg=COLORES["dark_text"],
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=6,
        ).pack(side="left")

        # Subtítulo explicativo
        info_txt = (
            "Los niveles están enlazados: tu capital acumulado pasa de un nivel al siguiente mediante interés compuesto. "
            "Supera las 5 rondas mezcladas de cada tema para desbloquear el siguiente nivel."
        )
        if perfil["capital_actual"] <= 0:
            info_txt = (
                "⚠️ Tu capital actual es $0.00 (Bancarrota). Al iniciar un nivel o pulsar 'Reiniciar Campaña' "
                "se restablecerá tu capital inicial a $50,000.00 manteniendo tus récords."
            )

        tk.Label(
            self.contenedor,
            text=info_txt,
            font=("Segoe UI", 11),
            bg=COLORES["bg"],
            fg=COLORES["yellow"] if perfil["capital_actual"] <= 0 else COLORES["subtext"],
            pady=14,
            wraplength=1100,
        ).pack()

        # Cuadrícula 2x3 de Temas / Niveles
        grid_frame = tk.Frame(self.contenedor, bg=COLORES["bg"], padx=36, pady=8)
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

            borde_color = (
                COLORES["green"]
                if completado
                else (cfg["color"] if desbloqueado else COLORES["border"])
            )

            card = tk.Frame(
                grid_frame,
                bg=COLORES["surface"] if desbloqueado else "#181825",
                highlightbackground=borde_color,
                highlightthickness=2,
                padx=20,
                pady=18,
            )
            card.grid(row=r, column=c, sticky="nsew", padx=12, pady=12)

            # Cabecera de tarjeta
            top_c = tk.Frame(card, bg=card["bg"])
            top_c.pack(fill="x")

            tk.Label(
                top_c,
                text=f"{cfg['icono']} NIVEL {nid}  •  {cfg['tema']}",
                font=("Segoe UI", 11, "bold"),
                bg=card["bg"],
                fg=cfg["color"] if desbloqueado else COLORES["subtext"],
            ).pack(side="left")

            estado_txt = (
                "✅ COMPLETADO"
                if completado
                else ("🔓 DISPONIBLE" if desbloqueado else "🔒 BLOQUEADO")
            )
            estado_fg = (
                COLORES["green"]
                if completado
                else (COLORES["yellow"] if desbloqueado else COLORES["red"])
            )
            tk.Label(
                top_c,
                text=estado_txt,
                font=("Segoe UI", 9, "bold"),
                bg=card["bg"],
                fg=estado_fg,
            ).pack(side="right")

            tk.Label(
                card,
                text=cfg["titulo"],
                font=("Segoe UI", 14, "bold"),
                bg=card["bg"],
                fg=COLORES["text"] if desbloqueado else COLORES["subtext"],
                anchor="w",
                justify="left",
                wraplength=340,
            ).pack(fill="x", pady=(10, 6))

            tk.Label(
                card,
                text=cfg["subtitulo"],
                font=("Segoe UI", 10),
                bg=card["bg"],
                fg=COLORES["subtext"],
                anchor="w",
                justify="left",
                wraplength=340,
            ).pack(fill="x", pady=(0, 12))

            tk.Label(
                card,
                text=f"📌 5 Rondas mezcladas  |  TMAR base: {int(cfg['tmar_base']*100)}%  |  3 Intentos",
                font=("Segoe UI", 9, "italic"),
                bg=card["bg"],
                fg=COLORES["teal"] if desbloqueado else COLORES["border"],
                anchor="w",
            ).pack(fill="x", pady=(0, 14))

            btn_frame = tk.Frame(card, bg=card["bg"])
            btn_frame.pack(side="bottom", fill="x")

            if desbloqueado:
                txt_btn = "▶ Jugar Nivel" if not completado else "🔁 Practicar Nivel"
                self._crear_boton(
                    btn_frame,
                    txt_btn,
                    lambda n=nid: self.iniciar_nivel(n),
                    bg=cfg["color"],
                    fg=COLORES["dark_text"],
                    font=("Segoe UI", 11, "bold"),
                    pady=9,
                ).pack(fill="x")
            else:
                self._crear_boton(
                    btn_frame,
                    f"🔒 Completa el Nivel {nid - 1}",
                    lambda: None,
                    state="disabled",
                    font=("Segoe UI", 10, "bold"),
                    pady=9,
                ).pack(fill="x")

    def _confirmar_reiniciar_campana(self):
        if messagebox.askyesno(
            "Reiniciar Campaña",
            "¿Deseas reiniciar tu capital actual a $50,000.00 y volver al Nivel 1?\n\n"
            "Tus récords históricos en las tablas de aciertos y máximo capital NO se perderán.",
        ):
            self.gestor.reiniciar_campana_jugador()
            self.mostrar_menu_temas()

    # =========================================================================
    # PANTALLA 3: MENÚ DE TEORÍA Y FÓRMULAS EN CUADROS
    # =========================================================================
    def mostrar_menu_teoria(self, filtro_nivel=0):
        self._limpiar_contenedor()

        # Barra superior
        barra = tk.Frame(self.contenedor, bg=COLORES["surface"], padx=28, pady=14)
        barra.pack(fill="x")

        self._crear_boton(
            barra,
            "⬅ Menú Principal",
            self.mostrar_menu_principal,
            bg=COLORES["card_hover"],
            fg=COLORES["text"],
            font=("Segoe UI", 10, "bold"),
            padx=14,
            pady=7,
        ).pack(side="left")

        tk.Label(
            barra,
            text="📚 TEORÍA Y FÓRMULAS DE INGENIERÍA ECONÓMICA",
            font=("Segoe UI", 16, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["blue"],
        ).pack(side="left", padx=22)

        self._crear_boton(
            barra,
            "▶ Ir a Jugar",
            self.mostrar_menu_temas,
            bg=COLORES["green"],
            fg=COLORES["dark_text"],
            font=("Segoe UI", 10, "bold"),
            padx=16,
            pady=7,
        ).pack(side="right")

        # Filtros por tema
        barra_filtros = tk.Frame(self.contenedor, bg=COLORES["bg"], padx=28, pady=12)
        barra_filtros.pack(fill="x")

        opciones_filtro = [(0, "📑 Todos los Temas")] + [
            (cfg["id"], f"{cfg['icono']} N{cfg['id']}: {cfg['tema']}")
            for cfg in NIVELES_CONFIG
        ]

        for nid, etiqueta in opciones_filtro:
            activo = nid == filtro_nivel
            self._crear_boton(
                barra_filtros,
                etiqueta,
                lambda f=nid: self.mostrar_menu_teoria(f),
                bg=COLORES["blue"] if activo else COLORES["card"],
                fg=COLORES["dark_text"] if activo else COLORES["text"],
                font=("Segoe UI", 9, "bold"),
                padx=12,
                pady=6,
            ).pack(side="left", padx=4)

        # Área desplazable con cuadros de teoría
        area = tk.Frame(self.contenedor, bg=COLORES["bg"])
        area.pack(fill="both", expand=True, padx=24, pady=(0, 14))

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

        # Filtrar tarjetas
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
                bg=COLORES["surface"],
                highlightbackground=t["color"],
                highlightthickness=2,
                padx=20,
                pady=16,
            )
            card.grid(row=r, column=c, sticky="nsew", padx=10, pady=10)

            tk.Label(
                card,
                text=f"Nivel {t['nivel_id']}  •  {t['categoria']}",
                font=("Segoe UI", 9, "bold"),
                bg=COLORES["surface"],
                fg=t["color"],
                anchor="w",
            ).pack(fill="x")

            tk.Label(
                card,
                text=t["titulo"],
                font=("Segoe UI", 13, "bold"),
                bg=COLORES["surface"],
                fg=COLORES["text"],
                anchor="w",
                justify="left",
            ).pack(fill="x", pady=(4, 8))

            tk.Label(
                card,
                text=t["concepto"],
                font=("Segoe UI", 10),
                bg=COLORES["surface"],
                fg=COLORES["subtext"],
                anchor="w",
                justify="left",
                wraplength=540,
            ).pack(fill="x", pady=(0, 10))

            # Cuadro de fórmula destacada
            formula_box = tk.Frame(
                card,
                bg="#181825",
                highlightbackground=COLORES["border"],
                highlightthickness=1,
                padx=14,
                pady=10,
            )
            formula_box.pack(fill="x", pady=(0, 10))

            tk.Label(
                formula_box,
                text="FÓRMULA CLAVE",
                font=("Segoe UI", 8, "bold"),
                bg="#181825",
                fg=COLORES["yellow"],
                anchor="w",
            ).pack(fill="x")

            tk.Label(
                formula_box,
                text=t["formula"],
                font=("Consolas", 11, "bold"),
                bg="#181825",
                fg=COLORES["green"],
                anchor="w",
                justify="left",
                wraplength=520,
            ).pack(fill="x", pady=(4, 0))

            # Regla de decisión
            tk.Label(
                card,
                text=f"✔ Criterio / Clave: {t['regla']}",
                font=("Segoe UI", 9, "italic"),
                bg=COLORES["surface"],
                fg=COLORES["teal"],
                anchor="w",
                justify="left",
                wraplength=540,
            ).pack(fill="x")

    # =========================================================================
    # PANTALLA 4: JUEGO EN CURSO (HUD SUPERIOR + 5 RONDAS MEZCLADAS)
    # =========================================================================
    def iniciar_nivel(self, nivel_id):
        perfil = self.gestor.obtener_jugador_actual()
        if perfil["capital_actual"] <= 0:
            perfil["capital_actual"] = CAPITAL_INICIAL
            self.gestor.actualizar_capital(CAPITAL_INICIAL)

        cfg = next(n for n in NIVELES_CONFIG if n["id"] == nivel_id)
        self.nivel_actual = cfg
        self.capital_sesion = float(perfil["capital_actual"])
        self.capital_inicio_nivel = self.capital_sesion
        self.tmar = cfg["tmar_base"]
        self.indice_ronda = 0
        self.intentos_restantes = self.max_intentos
        self.aciertos_nivel = 0
        self.ejercicios_nivel = generar_ronda_nivel(nivel_id, cfg["tasas_posibles"])
        self.tmar = self.ejercicios_nivel[0].get("tmar", cfg["tmar_base"])

        self._construir_pantalla_juego()
        self._mostrar_ejercicio_actual()

    def _construir_pantalla_juego(self):
        self._limpiar_contenedor()

        # ---------------------------------------------------------------------
        # BARRA SUPERIOR HUD (EXACTAMENTE COMO SE SOLICITÓ):
        # Izquierda: Capital y TMAR | Centro: Ronda | Derecha: Intentos restantes
        # ---------------------------------------------------------------------
        hud = tk.Frame(
            self.contenedor,
            bg=COLORES["surface"],
            highlightbackground=COLORES["border"],
            highlightthickness=1,
            padx=26,
            pady=14,
        )
        hud.pack(fill="x")
        hud.columnconfigure(0, weight=1)
        hud.columnconfigure(1, weight=1)
        hud.columnconfigure(2, weight=1)

        # IZQUIERDA: Capital y TMAR
        hud_izq = tk.Frame(hud, bg=COLORES["surface"])
        hud_izq.grid(row=0, column=0, sticky="w")

        self.lbl_hud_capital = tk.Label(
            hud_izq,
            text="",
            font=("Segoe UI", 14, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["green"],
        )
        self.lbl_hud_capital.pack(anchor="w")

        self.lbl_hud_tmar = tk.Label(
            hud_izq,
            text="",
            font=("Segoe UI", 11, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["yellow"],
        )
        self.lbl_hud_tmar.pack(anchor="w")

        # CENTRO: Ronda y Título del Nivel
        hud_cen = tk.Frame(hud, bg=COLORES["surface"])
        hud_cen.grid(row=0, column=1)

        self.lbl_hud_ronda = tk.Label(
            hud_cen,
            text="",
            font=("Segoe UI", 16, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["blue"],
        )
        self.lbl_hud_ronda.pack()

        tk.Label(
            hud_cen,
            text=f"{self.nivel_actual['icono']} Nivel {self.nivel_actual['id']}: {self.nivel_actual['titulo']}",
            font=("Segoe UI", 10, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["subtext"],
        ).pack()

        # DERECHA: Intentos restantes + botones de apoyo
        hud_der = tk.Frame(hud, bg=COLORES["surface"])
        hud_der.grid(row=0, column=2, sticky="e")

        self.lbl_hud_intentos = tk.Label(
            hud_der,
            text="",
            font=("Segoe UI", 14, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["red"],
        )
        self.lbl_hud_intentos.pack(anchor="e")

        mini_btns = tk.Frame(hud_der, bg=COLORES["surface"])
        mini_btns.pack(anchor="e", pady=(4, 0))

        self._crear_boton(
            mini_btns,
            "🧮 Calculadora",
            self.abrir_calculadora,
            bg=COLORES["card_hover"],
            fg=COLORES["teal"],
            font=("Segoe UI", 9, "bold"),
            padx=10,
            pady=4,
        ).pack(side="left", padx=(0, 6))

        self._crear_boton(
            mini_btns,
            "🏠 Menú",
            self._confirmar_salir_nivel,
            bg=COLORES["card_hover"],
            fg=COLORES["text"],
            font=("Segoe UI", 9, "bold"),
            padx=10,
            pady=4,
        ).pack(side="left")

        # Contenedor central de la pregunta (centrado y limpio)
        self.zona_pregunta = tk.Frame(self.contenedor, bg=COLORES["bg"], padx=60, pady=18)
        self.zona_pregunta.pack(fill="both", expand=True)

    def _actualizar_hud(self):
        cap_fg = COLORES["green"] if self.capital_sesion > 15000 else COLORES["red"]
        self.lbl_hud_capital.config(
            text=f"💰 Capital: ${self.capital_sesion:,.2f}", fg=cap_fg
        )
        self.lbl_hud_tmar.config(
            text=f"📈 TMAR (i): {self.tmar * 100:.0f}%  (Interés Compuesto)"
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
            "Salir del Nivel",
            "¿Seguro que deseas volver al menú de temas? El progreso de esta ronda se perderá.",
        ):
            self.mostrar_menu_temas()

    def _mostrar_ejercicio_actual(self):
        self.respuesta_evaluada = False
        self.root.unbind("<Return>")
        for w in self.zona_pregunta.winfo_children():
            w.destroy()

        # Sincronizar TMAR del HUD con la TMAR del ejercicio actual
        ej = self.ejercicios_nivel[self.indice_ronda]
        self.tmar = ej.get("tmar", self.nivel_actual["tmar_base"])
        self._actualizar_hud()

        etiquetas_tipo = {
            "calculo": ("🧮 EJERCICIO PRÁCTICO (CÁLCULO)", COLORES["peach"]),
            "seleccion_unica": ("🔘 SELECCIÓN ÚNICA", COLORES["blue"]),
            "seleccion_multiple": ("☑️ SELECCIÓN MÚLTIPLE (Varias correctas)", COLORES["mauve"]),
            "verdadero_falso": ("⚖️ VERDADERO O FALSO", COLORES["teal"]),
        }
        badge_txt, badge_col = etiquetas_tipo[ej["tipo"]]

        # Tarjeta principal del ejercicio
        card = tk.Frame(
            self.zona_pregunta,
            bg=COLORES["surface"],
            highlightbackground=badge_col,
            highlightthickness=2,
            padx=30,
            pady=22,
        )
        card.pack(fill="both", expand=True)

        # Cabecera del ejercicio
        header_ej = tk.Frame(card, bg=COLORES["surface"])
        header_ej.pack(fill="x", pady=(0, 12))

        tk.Label(
            header_ej,
            text=badge_txt,
            font=("Segoe UI", 10, "bold"),
            bg=badge_col,
            fg=COLORES["dark_text"],
            padx=12,
            pady=4,
        ).pack(side="left")

        tk.Label(
            header_ej,
            text=f"  {ej['categoria']}",
            font=("Segoe UI", 12, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["yellow"],
        ).pack(side="left", padx=10)

        n_comp = ej.get("periodos_comp", 1)
        ganancia_potencial = self.capital_sesion * ((1 + self.tmar) ** n_comp - 1)
        tk.Label(
            header_ej,
            text=f"Premio compuesto (n={n_comp}): +${ganancia_potencial:,.2f}",
            font=("Segoe UI", 10, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["green"],
        ).pack(side="right")

        # Enunciado
        tk.Label(
            card,
            text=ej["enunciado"],
            font=("Segoe UI", 13),
            bg=COLORES["surface"],
            fg=COLORES["text"],
            anchor="w",
            justify="left",
            wraplength=1060,
        ).pack(fill="x", pady=(4, 14))

        # Tabla de datos si el ejercicio incluye parámetros estructurados
        if ej.get("datos"):
            box_datos = tk.Frame(
                card,
                bg=COLORES["card"],
                highlightbackground=COLORES["border"],
                highlightthickness=1,
                padx=18,
                pady=10,
            )
            box_datos.pack(fill="x", pady=(0, 14))
            for col in range(2):
                box_datos.columnconfigure(col, weight=1)
            for idx, (k, v) in enumerate(ej["datos"]):
                r, c = divmod(idx, 2)
                fila = tk.Frame(box_datos, bg=COLORES["card"])
                fila.grid(row=r, column=c, sticky="w", padx=10, pady=3)
                tk.Label(
                    fila,
                    text=f"• {k}: ",
                    font=("Segoe UI", 10, "bold"),
                    bg=COLORES["card"],
                    fg=COLORES["subtext"],
                ).pack(side="left")
                tk.Label(
                    fila,
                    text=v,
                    font=("Segoe UI", 11, "bold"),
                    bg=COLORES["card"],
                    fg=COLORES["teal"],
                ).pack(side="left")

        # Área interactiva según tipo de pregunta
        area_resp = tk.Frame(card, bg=COLORES["surface"])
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
        self.frame_feedback = tk.Frame(card, bg=COLORES["surface"])
        self.frame_feedback.pack(fill="x", pady=(8, 8))

        # Botonera inferior de la tarjeta
        barra_acc = tk.Frame(card, bg=COLORES["surface"])
        barra_acc.pack(side="bottom", fill="x", pady=(10, 0))

        self.btn_verificar = self._crear_boton(
            barra_acc,
            "✅ Verificar Respuesta",
            self._verificar_respuesta,
            bg=COLORES["green"],
            fg=COLORES["dark_text"],
            font=("Segoe UI", 12, "bold"),
            padx=26,
            pady=10,
        )
        self.btn_verificar.pack(side="left")

        if ej.get("pista_formula"):
            self._crear_boton(
                barra_acc,
                "💡 Ver Fórmula",
                lambda f=ej["pista_formula"]: self._mostrar_pista(f),
                bg=COLORES["card_hover"],
                fg=COLORES["yellow"],
                font=("Segoe UI", 10, "bold"),
                padx=14,
                pady=10,
            ).pack(side="left", padx=12)

        self.btn_siguiente = self._crear_boton(
            barra_acc,
            "➡ Siguiente Ronda",
            self._avanzar_ronda,
            bg=COLORES["blue"],
            fg=COLORES["dark_text"],
            font=("Segoe UI", 12, "bold"),
            padx=26,
            pady=10,
            state="disabled",
        )
        self.btn_siguiente.pack(side="right")

        self.lbl_pista_formula = tk.Label(
            barra_acc,
            text="",
            font=("Consolas", 11, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["yellow"],
        )
        self.lbl_pista_formula.pack(side="left", padx=10)

    def _mostrar_pista(self, formula):
        if self.lbl_pista_formula:
            self.lbl_pista_formula.config(text=f"Fórmula: {formula}")

    def _render_calculo(self, parent, ej):
        fila = tk.Frame(parent, bg=COLORES["card"], padx=20, pady=16)
        fila.pack(fill="x")

        unidad = ej.get("unidad", "$")
        tk.Label(
            fila,
            text=f"Ingresa tu resultado ({unidad}):",
            font=("Segoe UI", 12, "bold"),
            bg=COLORES["card"],
            fg=COLORES["text"],
        ).pack(side="left", padx=(0, 14))

        self.entry_calculo = tk.Entry(
            fila,
            font=("Consolas", 15, "bold"),
            bg="#181825",
            fg=COLORES["green"],
            insertbackground=COLORES["green"],
            relief="flat",
            width=20,
        )
        self.entry_calculo.pack(side="left", ipady=6, padx=(0, 10))
        self.entry_calculo.focus_set()

        tk.Label(
            fila,
            text=unidad,
            font=("Segoe UI", 13, "bold"),
            bg=COLORES["card"],
            fg=COLORES["yellow"],
        ).pack(side="left")

        tk.Label(
            fila,
            text="   (Usa punto decimal, ej: 14886.40 o -580.80)",
            font=("Segoe UI", 9, "italic"),
            bg=COLORES["card"],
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
                font=("Segoe UI", 11),
                bg=COLORES["card"],
                fg=COLORES["text"],
                selectcolor=COLORES["bg"],
                activebackground=COLORES["card_hover"],
                activeforeground=COLORES["blue"],
                anchor="w",
                justify="left",
                padx=16,
                pady=10,
                indicatoron=True,
                wraplength=1000,
                cursor="hand2",
            )
            rb.pack(fill="x", pady=4)

    def _render_seleccion_multiple(self, parent, ej):
        tk.Label(
            parent,
            text="Marca TODAS las casillas que consideres correctas:",
            font=("Segoe UI", 10, "italic"),
            bg=COLORES["surface"],
            fg=COLORES["mauve"],
            anchor="w",
        ).pack(fill="x", pady=(0, 6))

        self.vars_opciones_multiples = []
        for opt in ej["opciones"]:
            var = tk.BooleanVar(value=False)
            self.vars_opciones_multiples.append((opt, var))
            cb = tk.Checkbutton(
                parent,
                text=f"  {opt}",
                variable=var,
                font=("Segoe UI", 11),
                bg=COLORES["card"],
                fg=COLORES["text"],
                selectcolor=COLORES["bg"],
                activebackground=COLORES["card_hover"],
                activeforeground=COLORES["mauve"],
                anchor="w",
                justify="left",
                padx=16,
                pady=9,
                wraplength=1000,
                cursor="hand2",
            )
            cb.pack(fill="x", pady=4)

    def _render_verdadero_falso(self, parent):
        self.var_vf = tk.StringVar(value="")
        fila = tk.Frame(parent, bg=COLORES["surface"])
        fila.pack(fill="x", pady=12)
        fila.columnconfigure(0, weight=1)
        fila.columnconfigure(1, weight=1)

        rb_v = tk.Radiobutton(
            fila,
            text="✅  VERDADERO",
            variable=self.var_vf,
            value="VERDADERO",
            font=("Segoe UI", 15, "bold"),
            bg=COLORES["card"],
            fg=COLORES["green"],
            selectcolor=COLORES["bg"],
            activebackground=COLORES["card_hover"],
            activeforeground=COLORES["green"],
            indicatoron=False,
            padx=20,
            pady=22,
            relief="flat",
            bd=2,
            cursor="hand2",
        )
        rb_v.grid(row=0, column=0, sticky="ew", padx=(0, 12))

        rb_f = tk.Radiobutton(
            fila,
            text="❌  FALSO",
            variable=self.var_vf,
            value="FALSO",
            font=("Segoe UI", 15, "bold"),
            bg=COLORES["card"],
            fg=COLORES["red"],
            selectcolor=COLORES["bg"],
            activebackground=COLORES["card_hover"],
            activeforeground=COLORES["red"],
            indicatoron=False,
            padx=20,
            pady=22,
            relief="flat",
            bd=2,
            cursor="hand2",
        )
        rb_f.grid(row=0, column=1, sticky="ew", padx=(12, 0))

    def _on_enter_key(self):
        if not self.respuesta_evaluada:
            self._verificar_respuesta()
        elif self.btn_siguiente and self.btn_siguiente["state"] == "normal":
            self._avanzar_ronda()

    # =========================================================================
    # EVALUACIÓN DE RESPUESTA + INTERÉS COMPUESTO EN CAPITAL + 3 INTENTOS
    # =========================================================================
    def _verificar_respuesta(self):
        if self.respuesta_evaluada:
            return

        ej = self.ejercicios_nivel[self.indice_ronda]
        tipo = ej["tipo"]
        es_correcta = False
        detalle_usuario = ""

        if tipo == "calculo":
            raw = self.entry_calculo.get().strip().replace(",", "").replace("$", "").replace("%", "")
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
            seleccionadas = {opt for opt, var in self.vars_opciones_multiples if var.get()}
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
            detalle_usuario = f"Respuesta correcta: {'VERDADERO' if ej['respuesta_correcta'] else 'FALSO'}"

        self.respuesta_evaluada = True
        self.btn_verificar.config(state="disabled", bg=COLORES["border"], fg=COLORES["subtext"])

        # --- APLICAR INTERÉS COMPUESTO AL CAPITAL ---
        capital_antes = self.capital_sesion
        n_comp = ej.get("periodos_comp", 1)

        if es_correcta:
            self.aciertos_nivel += 1
            factor = (1.0 + self.tmar) ** n_comp
            nuevo_capital = round(capital_antes * factor, 2)
            delta = round(nuevo_capital - capital_antes, 2)
            self.capital_sesion = nuevo_capital
            formula_cap = (
                f"Interés Compuesto (Acierto):  C_nuevo = ${capital_antes:,.2f} × (1 + {self.tmar:.2f})^{n_comp} "
                f"= ${nuevo_capital:,.2f}  (+${delta:,.2f})"
            )
        else:
            self.intentos_restantes -= 1
            # Pérdida compuesta basada en TMAR; base mínima para que la bancarrota ($0) sea alcanzable
            n_penal = 2.0 if tipo != "calculo" else 2.5
            base_riesgo = max(capital_antes, 15000.0)
            perdida = round(base_riesgo * (((1.0 + self.tmar) ** n_penal) - 1.0), 2)
            nuevo_capital = round(max(0.0, capital_antes - perdida), 2)
            self.capital_sesion = nuevo_capital
            formula_cap = (
                f"Pérdida Compuesta (Error):  ΔC = −${base_riesgo:,.2f} × [(1 + {self.tmar:.2f})^{n_penal} − 1] "
                f"= −${perdida:,.2f}  →  Capital: ${nuevo_capital:,.2f}"
            )

        # Guardar estadística y capital actual en perfil
        self.gestor.registrar_respuesta(
            es_correcta, self.capital_sesion, self.aciertos_nivel
        )
        self._actualizar_hud()

        # Mostrar cuadro de retroalimentación detallado
        self._mostrar_feedback(es_correcta, detalle_usuario, ej["explicacion"], formula_cap)

        # Verificar derrota inmediata: 3 errores (0 intentos) O capital == $0
        if self.capital_sesion <= 0:
            self.root.after(450, lambda: self._mostrar_modal_derrota("bancarrota"))
            return
        if self.intentos_restantes <= 0:
            self.root.after(450, lambda: self._mostrar_modal_derrota("intentos"))
            return

        # Habilitar siguiente ronda
        texto_sig = (
            "🏁 Ver Resultados del Nivel"
            if self.indice_ronda == self.max_rondas - 1
            else "➡ Siguiente Ronda"
        )
        self.btn_siguiente.config(
            text=texto_sig,
            state="normal",
            bg=COLORES["blue"],
            fg=COLORES["dark_text"],
            cursor="hand2",
        )
        self.root.bind("<Return>", lambda _e: self._avanzar_ronda())

    def _mostrar_feedback(self, es_correcta, detalle, explicacion, formula_cap):
        for w in self.frame_feedback.winfo_children():
            w.destroy()

        color = COLORES["green"] if es_correcta else COLORES["red"]
        titulo = "✅ ¡RESPUESTA CORRECTA!" if es_correcta else "❌ RESPUESTA INCORRECTA"

        box = tk.Frame(
            self.frame_feedback,
            bg="#181825",
            highlightbackground=color,
            highlightthickness=2,
            padx=18,
            pady=12,
        )
        box.pack(fill="x")

        tk.Label(
            box,
            text=f"{titulo}   —   {detalle}",
            font=("Segoe UI", 11, "bold"),
            bg="#181825",
            fg=color,
            anchor="w",
            justify="left",
            wraplength=1020,
        ).pack(fill="x")

        tk.Label(
            box,
            text=explicacion,
            font=("Segoe UI", 10),
            bg="#181825",
            fg=COLORES["text"],
            anchor="w",
            justify="left",
            wraplength=1020,
        ).pack(fill="x", pady=(4, 6))

        tk.Label(
            box,
            text=formula_cap,
            font=("Consolas", 10, "bold"),
            bg="#181825",
            fg=COLORES["yellow"],
            anchor="w",
            justify="left",
            wraplength=1020,
        ).pack(fill="x")

    def _avanzar_ronda(self):
        self.indice_ronda += 1
        if self.indice_ronda >= self.max_rondas:
            self._completar_nivel_actual()
        else:
            self._mostrar_ejercicio_actual()

    # =========================================================================
    # MODALES DE RESULTADO: DERROTA (3 ERRORES / $0) Y VICTORIA DEL NIVEL
    # =========================================================================
    def _mostrar_modal_derrota(self, motivo):
        modal = tk.Toplevel(self.root)
        modal.title("Nivel Fallido")
        modal.configure(bg=COLORES["surface"])
        modal.geometry("540x360")
        modal.resizable(False, False)
        modal.transient(self.root)
        modal.grab_set()
        modal.protocol("WM_DELETE_WINDOW", lambda: None)

        self.root.update_idletasks()
        x = self.root.winfo_rootx() + (self.root.winfo_width() - 540) // 2
        y = self.root.winfo_rooty() + (self.root.winfo_height() - 360) // 2
        modal.geometry(f"+{max(0, x)}+{max(0, y)}")

        if motivo == "bancarrota":
            titulo = "💸 ¡BANCARROTA! CAPITAL EN $0.00"
            desc = (
                "Las pérdidas por interés compuesto han llevado tu capital a $0.00.\n"
                "Has perdido la partida en este nivel."
            )
        else:
            titulo = "💔 HAS PERDIDO EL NIVEL (3 ERRORES)"
            desc = (
                f"Fallaste 3 veces en el Nivel {self.nivel_actual['id']} ({self.nivel_actual['titulo']}).\n"
                "Debes dominar este tema antes de avanzar al siguiente nivel."
            )

        tk.Label(
            modal,
            text=titulo,
            font=("Segoe UI", 16, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["red"],
        ).pack(pady=(26, 10))

        tk.Label(
            modal,
            text=desc,
            font=("Segoe UI", 11),
            bg=COLORES["surface"],
            fg=COLORES["text"],
            justify="center",
            wraplength=480,
        ).pack(pady=(0, 16))

        resumen = tk.Frame(modal, bg=COLORES["card"], padx=20, pady=12)
        resumen.pack(fill="x", padx=30, pady=(0, 22))
        tk.Label(
            resumen,
            text=(
                f"Ronda alcanzada: {self.indice_ronda + 1} / {self.max_rondas}   |   "
                f"Aciertos: {self.aciertos_nivel}\n"
                f"Capital al iniciar el nivel: ${self.capital_inicio_nivel:,.2f}   →   "
                f"Capital actual: ${self.capital_sesion:,.2f}"
            ),
            font=("Segoe UI", 10, "bold"),
            bg=COLORES["card"],
            fg=COLORES["yellow"],
            justify="center",
        ).pack()

        btns = tk.Frame(modal, bg=COLORES["surface"])
        btns.pack(pady=6)

        def reintentar():
            # Restaurar capital al que tenía al iniciar el nivel (o inicial si fue bancarrota)
            cap_restaurado = (
                self.capital_inicio_nivel
                if self.capital_inicio_nivel > 0
                else CAPITAL_INICIAL
            )
            self.gestor.actualizar_capital(cap_restaurado)
            modal.destroy()
            self.iniciar_nivel(self.nivel_actual["id"])

        def volver_menu():
            modal.destroy()
            self.mostrar_menu_principal()

        self._crear_boton(
            btns,
            "🔄 Reintentar desde el inicio del nivel",
            reintentar,
            bg=COLORES["yellow"],
            fg=COLORES["dark_text"],
            font=("Segoe UI", 11, "bold"),
            padx=18,
            pady=10,
        ).pack(pady=(0, 10), fill="x")

        self._crear_boton(
            btns,
            "🏠 Volver al Menú Principal",
            volver_menu,
            bg=COLORES["card_hover"],
            fg=COLORES["text"],
            font=("Segoe UI", 11, "bold"),
            padx=18,
            pady=10,
        ).pack(fill="x")

    def _completar_nivel_actual(self):
        nid = self.nivel_actual["id"]
        self.gestor.completar_nivel(nid, self.capital_sesion, self.aciertos_nivel)

        modal = tk.Toplevel(self.root)
        modal.title("¡Nivel Completado!")
        modal.configure(bg=COLORES["surface"])
        modal.geometry("560x400")
        modal.resizable(False, False)
        modal.transient(self.root)
        modal.grab_set()

        self.root.update_idletasks()
        x = self.root.winfo_rootx() + (self.root.winfo_width() - 560) // 2
        y = self.root.winfo_rooty() + (self.root.winfo_height() - 400) // 2
        modal.geometry(f"+{max(0, x)}+{max(0, y)}")

        es_ultimo = nid == TOTAL_NIVELES
        titulo = (
            "👑 ¡CAMPAÑA COMPLETADA — MAESTRO EN IE!"
            if es_ultimo
            else f"🎉 ¡NIVEL {nid} SUPERADO!"
        )
        tk.Label(
            modal,
            text=titulo,
            font=("Segoe UI", 16, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["green"],
        ).pack(pady=(24, 6))

        tk.Label(
            modal,
            text=f"{self.nivel_actual['tema']}: {self.nivel_actual['titulo']}",
            font=("Segoe UI", 11, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["blue"],
        ).pack(pady=(0, 14))

        delta_nivel = self.capital_sesion - self.capital_inicio_nivel
        signo = "+" if delta_nivel >= 0 else ""

        resumen = tk.Frame(modal, bg=COLORES["card"], padx=22, pady=16)
        resumen.pack(fill="x", padx=30, pady=(0, 20))

        tk.Label(
            resumen,
            text=(
                f"🎯 Aciertos en el nivel:  {self.aciertos_nivel} / {self.max_rondas}\n"
                f"❤️ Intentos restantes:   {self.intentos_restantes} / {self.max_intentos}\n\n"
                f"💰 Capital inicial nivel: ${self.capital_inicio_nivel:,.2f}\n"
                f"💎 Capital acumulado:    ${self.capital_sesion:,.2f}  ({signo}${delta_nivel:,.2f})"
            ),
            font=("Consolas", 11, "bold"),
            bg=COLORES["card"],
            fg=COLORES["text"],
            justify="left",
        ).pack(anchor="w")

        if not es_ultimo:
            tk.Label(
                modal,
                text=f"🔓 ¡Has desbloqueado el Nivel {nid + 1}! Tu capital continuará enlazado.",
                font=("Segoe UI", 10, "bold"),
                bg=COLORES["surface"],
                fg=COLORES["yellow"],
            ).pack(pady=(0, 14))

        btns = tk.Frame(modal, bg=COLORES["surface"])
        btns.pack()

        if not es_ultimo:
            self._crear_boton(
                btns,
                f"➡ Siguiente Nivel (Nivel {nid + 1})",
                lambda: (modal.destroy(), self.iniciar_nivel(nid + 1)),
                bg=COLORES["green"],
                fg=COLORES["dark_text"],
                font=("Segoe UI", 11, "bold"),
                padx=18,
                pady=9,
            ).pack(side="left", padx=6)

        self._crear_boton(
            btns,
            "📋 Temas",
            lambda: (modal.destroy(), self.mostrar_menu_temas()),
            bg=COLORES["blue"],
            fg=COLORES["dark_text"],
            font=("Segoe UI", 11, "bold"),
            padx=16,
            pady=9,
        ).pack(side="left", padx=6)

        self._crear_boton(
            btns,
            "🏠 Menú",
            lambda: (modal.destroy(), self.mostrar_menu_principal()),
            bg=COLORES["card_hover"],
            fg=COLORES["text"],
            font=("Segoe UI", 11, "bold"),
            padx=16,
            pady=9,
        ).pack(side="left", padx=6)

    # =========================================================================
    # HERRAMIENTA AUXILIAR: CALCULADORA FINANCIERA Y DE FACTORES IE
    # =========================================================================
    def abrir_calculadora(self):
        calc = tk.Toplevel(self.root)
        calc.title("Calculadora Financiera IE")
        calc.configure(bg=COLORES["surface"])
        calc.geometry("430x460")
        calc.resizable(False, False)
        calc.transient(self.root)

        tk.Label(
            calc,
            text="🧮 Calculadora Rápida & Factores IE",
            font=("Segoe UI", 13, "bold"),
            bg=COLORES["surface"],
            fg=COLORES["teal"],
        ).pack(pady=(14, 8))

        # Evaluador de expresiones matemáticas
        box_expr = tk.Frame(calc, bg=COLORES["card"], padx=14, pady=12)
        box_expr.pack(fill="x", padx=18, pady=6)

        tk.Label(
            box_expr,
            text="Expresión (ej: 50000*(1.12**5), log(2)/log(1.12), exp(0.12)-1):",
            font=("Segoe UI", 9),
            bg=COLORES["card"],
            fg=COLORES["subtext"],
            anchor="w",
        ).pack(fill="x")

        entry_expr = tk.Entry(
            box_expr,
            font=("Consolas", 12),
            bg="#181825",
            fg=COLORES["text"],
            insertbackground=COLORES["text"],
            relief="flat",
        )
        entry_expr.pack(fill="x", ipady=6, pady=6)

        lbl_res_expr = tk.Label(
            box_expr,
            text="Resultado: —",
            font=("Consolas", 12, "bold"),
            bg=COLORES["card"],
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
            bg=COLORES["blue"],
            font=("Segoe UI", 10, "bold"),
            pady=6,
        ).pack(fill="x", pady=(6, 0))

        # Tabla rápida de factores (i%, N)
        box_fac = tk.Frame(calc, bg=COLORES["card"], padx=14, pady=12)
        box_fac.pack(fill="both", expand=True, padx=18, pady=(8, 16))

        tk.Label(
            box_fac,
            text="Consulta de Factores de Interés Compuesto",
            font=("Segoe UI", 10, "bold"),
            bg=COLORES["card"],
            fg=COLORES["yellow"],
        ).pack(anchor="w", pady=(0, 8))

        fila_in = tk.Frame(box_fac, bg=COLORES["card"])
        fila_in.pack(fill="x")

        tk.Label(
            fila_in, text="i (%):", bg=COLORES["card"], fg=COLORES["text"], font=("Segoe UI", 10)
        ).pack(side="left")
        e_i = tk.Entry(fila_in, width=8, font=("Consolas", 11), bg="#181825", fg=COLORES["text"], relief="flat")
        e_i.insert(0, str(int(self.tmar * 100)))
        e_i.pack(side="left", padx=(4, 14), ipady=4)

        tk.Label(
            fila_in, text="N:", bg=COLORES["card"], fg=COLORES["text"], font=("Segoe UI", 10)
        ).pack(side="left")
        e_n = tk.Entry(fila_in, width=8, font=("Consolas", 11), bg="#181825", fg=COLORES["text"], relief="flat")
        e_n.insert(0, "5")
        e_n.pack(side="left", padx=(4, 14), ipady=4)

        lbl_factores = tk.Label(
            box_fac,
            text="",
            font=("Consolas", 10),
            bg="#181825",
            fg=COLORES["teal"],
            justify="left",
            anchor="nw",
            padx=12,
            pady=10,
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
                lbl_factores.config(text=txt, fg=COLORES["teal"])
            except Exception:
                lbl_factores.config(text="Ingresa valores válidos para i(%) y N > 0.", fg=COLORES["red"])

        self._crear_boton(
            fila_in,
            "Obtener",
            calcular_factores,
            bg=COLORES["teal"],
            font=("Segoe UI", 9, "bold"),
            padx=10,
            pady=4,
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
