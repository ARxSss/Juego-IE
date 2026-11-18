import math
import random
import tkinter as tk
from tkinter import messagebox, ttk


class juegoIngenieriaEconomica:

    def __init__(self, root):
        self.root = root
        self.root.title(
            "TechCorp Empire - Simulador de Ingeniería Económica"
        )
        self.root.geometry("680x620")
        self.root.resizable(False, False)

        # Variables de juego
        self.capital = 50000.0
        self.ronda_actual = 1
        self.max_rondas = 5
        self.proyecto_actual = {}
        self.tasa_tmar = 0.10  # 10%

        # Estilo visual
        self.root.configure(bg="#1E1E2E")
        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.crear_interfaz()
        self.generar_nuevo_proyecto()

    def crear_interfaz(self):
        # Encabezado / Titulo
        lbl_titulo = tk.Label(
            self.root,
            text="🎮 TechCorp Empire: Desafío de VPN",
            font=("Helvetica", 18, "bold"),
            bg="#1E1E2E",
            fg="#89B4FA",
        )
        lbl_titulo.pack(pady=10)

        # Panel de Estado (Capital, Ronda, TMAR)
        frame_estado = tk.Frame(
            self.root, bg="#313244", bd=2, relief="groove", padx=15, pady=10
        )
        frame_estado.pack(fill="x", padx=20, pady=5)

        self.lbl_capital = tk.Label(
            frame_estado,
            text="",
            font=("Helvetica", 12, "bold"),
            bg="#313244",
            fg="#A6E3A1",
        )
        self.lbl_capital.grid(row=0, column=0, padx=10)

        self.lbl_ronda = tk.Label(
            frame_estado,
            text="",
            font=("Helvetica", 12),
            bg="#313244",
            fg="#CDD6F4",
        )
        self.lbl_ronda.grid(row=0, column=1, padx=10)

        self.lbl_tmar = tk.Label(
            frame_estado,
            text="",
            font=("Helvetica", 12),
            bg="#313244",
            fg="#F9E2AF",
        )
        self.lbl_tmar.grid(row=0, column=2, padx=10)

        # Detalles del Proyecto
        frame_proyecto = tk.LabelFrame(
            self.root,
            text=" 📋 Proyecto Propuesto ",
            font=("Helvetica", 12, "bold"),
            bg="#1E1E2E",
            fg="#89B4FA",
            padx=15,
            pady=10,
        )
        frame_proyecto.pack(fill="both", expand=True, padx=20, pady=10)

        self.lbl_nombre_p = tk.Label(
            frame_proyecto,
            text="",
            font=("Helvetica", 13, "bold"),
            bg="#1E1E2E",
            fg="#F5E0DC",
        )
        self.lbl_nombre_p.pack(anchor="w", pady=2)

        self.lbl_inv_p = tk.Label(
            frame_proyecto,
            text="",
            font=("Helvetica", 11),
            bg="#1E1E2E",
            fg="#CDD6F4",
        )
        self.lbl_inv_p.pack(anchor="w", pady=2)

        self.lbl_flujos_p = tk.Label(
            frame_proyecto,
            text="",
            font=("Helvetica", 11),
            bg="#1E1E2E",
            fg="#CDD6F4",
            justify="left",
        )
        self.lbl_flujos_p.pack(anchor="w", pady=5)

        # Sección de Interacción (Cálculo del Estudiante)
        frame_calculo = tk.Frame(self.root, bg="#181825", pady=15, padx=15)
        frame_calculo.pack(fill="x", padx=20, pady=10)

        lbl_instruccion = tk.Label(
            frame_calculo,
            text="Calcula el VPN exacto a la TMAR actual para verificar la viabilidad:",
            font=("Helvetica", 10, "italic"),
            bg="#181825",
            fg="#BAC2DE",
        )
        lbl_instruccion.pack(pady=5)

        frame_input = tk.Frame(frame_calculo, bg="#181825")
        frame_input.pack()

        tk.Label(
            frame_input,
            text="Tu cálculo de VPN ($):",
            font=("Helvetica", 11, "bold"),
            bg="#181825",
            fg="#CDD6F4",
        ).pack(side="left", padx=5)

        self.entry_vpn = tk.Entry(
            frame_input, font=("Helvetica", 11), width=15
        )
        self.entry_vpn.pack(side="left", padx=5)

        # Botones de Acción
        frame_botones = tk.Frame(self.root, bg="#1E1E2E")
        frame_botones.pack(pady=10)

        btn_invertir = tk.Button(
            frame_botones,
            text="✅ Validar y Aceptar Proyecto",
            font=("Helvetica", 11, "bold"),
            bg="#A6E3A1",
            fg="#11111B",
            padx=10,
            pady=5,
            command=self.procesar_inversion,
        )
        btn_invertir.grid(row=0, column=0, padx=10)

        btn_rechazar = tk.Button(
            frame_botones,
            text="❌ Rechazar Proyecto",
            font=("Helvetica", 11, "bold"),
            bg="#F38BA8",
            fg="#11111B",
            padx=10,
            pady=5,
            command=self.rechazar_proyecto,
        )
        btn_rechazar.grid(row=0, column=1, padx=10)

    def actualizar_panel_estado(self):
        self.lbl_capital.config(text=f"Capital: ${self.capital:,.2f}")
        self.lbl_ronda.config(
            text=f"Ronda: {self.ronda_actual}/{self.max_rondas}"
        )
        self.lbl_tmar.config(text=f"TMAR (i): {int(self.tasa_tmar * 100)}%")

    def generar_nuevo_proyecto(self):
        self.actualizar_panel_estado()
        self.entry_vpn.delete(0, tk.END)

        nombres_proyectos = [
            "Planta Fotovoltaica Solar",
            "Automatización con Brazo Robótico",
            "Actualización del Servidor de Datos",
            "Línea de Ensamblaje Conectada IoT",
            "Sistema de Reciclaje Industrial",
        ]

        inv_inicial = random.randint(15, 35) * 1000
        duracion = random.choice([3, 4, 5])
        flujo_anual = random.randint(5, 12) * 1000

        self.proyecto_actual = {
            "nombre": random.choice(nombres_proyectos),
            "inversion": inv_inicial,
            "duracion": duracion,
            "flujo_anual": flujo_anual,
        }

        # Calcular VPN Real: -I0 + sum(F_t / (1+i)^t)
        vpn_exacto = -inv_inicial
        for t in range(1, duracion + 1):
            vpn_exacto += flujo_anual / math.pow(1 + self.tasa_tmar, t)

        self.proyecto_actual["vpn_real"] = round(vpn_exacto, 2)

        # Mostrar en pantalla
        self.lbl_nombre_p.config(
            text=f"Proyecto: {self.proyecto_actual['nombre']}"
        )
        self.lbl_inv_p.config(
            text=f"• Inversión Inicial (I₀): ${inv_inicial:,.2f}"
        )

        flujos_texto = f"• Vida Útil: {duracion} años\n• Flujo Neto Anual Esperado: ${flujo_anual:,.2f} / año"
        self.lbl_flujos_p.config(text=flujos_texto)

    def procesar_inversion(self):
        try:
            vpn_ingresado = float(self.entry_vpn.get().replace(",", ""))
        except ValueError:
            messagebox.showwarning(
                "Entrada Inválida",
                "Por favor, ingresa un número válido para el VPN.",
            )
            return

        vpn_real = self.proyecto_actual["vpn_real"]
        margen_error = 50.0  # Tolerancia de $50 por redondeos

        if abs(vpn_ingresado - vpn_real) > margen_error:
            messagebox.showerror(
                "Cálculo Incorrecto",
                f"❌ El VPN ingresado no es correcto.\n\nVPN Real: ${vpn_real:,.2f}\nTu VPN: ${vpn_ingresado:,.2f}\n\nRevisa la fórmula: VPN = -I₀ + Σ [ Fₜ / (1+i)ᵗ ]",
            )
            return

        # Si el cálculo fue correcto:
        if vpn_real < 0:
            messagebox.showwarning(
                "Mala Decisión Financiera",
                f"¡Ojo! Tu cálculo (${vpn_real:,.2f}) fue correcto, pero el VPN es NEGATIVO.\nAceptar este proyecto destruyó valor en la empresa.",
            )

        inversion = self.proyecto_actual["inversion"]
        if self.capital < inversion:
            messagebox.showerror(
                "Fondos Insuficientes",
                "No tienes suficiente capital para financiar esta inversión.",
            )
            return

        # Actualizar Capital con el VPN ganado/perdido
        self.capital += vpn_real
        messagebox.showinfo(
            "¡Inversión Aprobada!",
            f"✅ ¡Excelente cálculo!\nEl proyecto generó un valor neto de ${vpn_real:,.2f}.\nTu capital actualizado es de ${self.capital:,.2f}.",
        )
        self.siguiente_ronda()

    def rechazar_proyecto(self):
        vpn_real = self.proyecto_actual["vpn_real"]
        if vpn_real > 0:
            messagebox.showinfo(
                "Oportunidad Perdida",
                f"Has rechazado el proyecto. Ten en cuenta que su VPN era POSITIVO (${vpn_real:,.2f}), por lo que era rentable.",
            )
        else:
            messagebox.showinfo(
                "Decisión Acertada",
                f"¡Bien hecho! Rechazaste un proyecto con VPN NEGATIVO (${vpn_real:,.2f}). Evitaste pérdidas.",
            )
        self.siguiente_ronda()

    def siguiente_ronda(self):
        self.ronda_actual += 1
        # Evento aleatorio: La TMAR sube o baja ligeramente según el mercado
        self.tasa_tmar = random.choice([0.08, 0.10, 0.12, 0.15])

        if self.ronda_actual > self.max_rondas:
            self.finalizar_juego()
        else:
            self.generar_nuevo_proyecto()

    def finalizar_juego(self):
        resultado_final = (
            f"🎉 ¡Juego Terminado!\n\nCapital Final: ${self.capital:,.2f}\n"
        )
        if self.capital >= 60000:
            resultado_final += (
                "Desempeño: ⭐⭐⭐ Excelente Director Financiero."
            )
        elif self.capital >= 50000:
            resultado_final += "Desempeño: ⭐⭐ Bueno. Mantuviste la estabilidad de la empresa."
        else:
            resultado_final += "Desempeño: ⭐ Requiere práctica en la evaluación de proyectos."

        messagebox.showinfo("Resultados Finales", resultado_final)
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = juegoIngenieriaEconomica(root)
    root.mainloop()