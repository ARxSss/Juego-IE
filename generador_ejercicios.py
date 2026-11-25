"""
Motor matemático y generador de ejercicios mezclados para cada uno de los 6 niveles
de Ingeniería Económica (Cálculo numérico, Selección única, Selección múltiple, Verdadero/Falso).
"""

import math
import random


# =============================================================================
# FUNCIONES FINANCIERAS Y FACTORES DE INGENIERÍA ECONÓMICA
# =============================================================================

def factor_fp(i, n):
    """(F/P, i, N) = (1 + i)^N"""
    return (1.0 + i) ** n


def factor_pf(i, n):
    """(P/F, i, N) = (1 + i)^(-N)"""
    return (1.0 + i) ** (-n)


def factor_fa(i, n):
    """(F/A, i, N) = ((1 + i)^N - 1) / i"""
    if i == 0:
        return float(n)
    return ((1.0 + i) ** n - 1.0) / i


def factor_pa(i, n):
    """(P/A, i, N) = (1 - (1 + i)^(-N)) / i"""
    if i == 0:
        return float(n)
    return (1.0 - (1.0 + i) ** (-n)) / i


def factor_af(i, n):
    """(A/F, i, N) = i / ((1 + i)^N - 1)"""
    return 1.0 / factor_fa(i, n)


def factor_ap(i, n):
    """(A/P, i, N) = i(1+i)^N / ((1+i)^N - 1)"""
    return 1.0 / factor_pa(i, n)


def calcular_vpn(flujos, tasa):
    """VPN = sum_{t=0}^N A_t * (1 + i)^(-t)"""
    return sum(f / ((1.0 + tasa) ** t) for t, f in enumerate(flujos))


def calcular_tir(flujos, low=-0.5, high=5.0, tol=1e-7):
    """Calcula la TIR mediante bisección robusta para proyectos convencionales."""
    f_low = calcular_vpn(flujos, low)
    f_high = calcular_vpn(flujos, high)
    if f_low * f_high > 0:
        return 0.0
    for _ in range(120):
        mid = (low + high) / 2.0
        f_mid = calcular_vpn(flujos, mid)
        if abs(f_mid) < tol:
            return mid
        if f_low * f_mid <= 0:
            high = mid
            f_high = f_mid
        else:
            low = mid
            f_low = f_mid
    return (low + high) / 2.0


def mcm_lista(valores):
    return math.lcm(*valores)


# =============================================================================
# NIVEL 1 — TEMA II (PARTE 1): VALOR DEL DINERO EN EL TIEMPO E INTERÉS
# =============================================================================

def _n1_calculos(tmar):
    def ej_interes_simple_vs_compuesto():
        p = random.choice([1000, 2000, 5000, 10000, 25000])
        n = random.choice([3, 4, 5, 6])
        i = random.choice([0.05, 0.06, 0.08, 0.10])
        es_compuesto = random.choice([True, False])
        if es_compuesto:
            f_val = p * ((1 + i) ** n)
            return {
                "tipo": "calculo",
                "categoria": "Interés Compuesto (F = P(1+i)ᴺ)",
                "enunciado": (
                    f"Una cooperativa otorga un préstamo de ${p:,.0f} con una tasa de interés "
                    f"COMPUESTO de {int(i*100)}% anual durante {n} años. "
                    f"Si no se realizan pagos intermedios, ¿cuál es el monto total F a pagar al final del año {n}?"
                ),
                "datos": [
                    ("Capital Inicial (P)", f"${p:,.2f}"),
                    ("Tasa compuesta (i)", f"{int(i*100)}% anual"),
                    ("Plazo (N)", f"{n} años"),
                ],
                "pista_formula": "F = P × (1 + i)ᴺ",
                "unidad": "$",
                "respuesta_correcta": round(f_val, 2),
                "tolerancia": max(5.0, f_val * 0.015),
                "explicacion": (
                    f"Con interés compuesto los intereses se capitalizan cada periodo:\n"
                    f"F = ${p:,.0f} × (1 + {i:.2f})^{n} = ${p:,.0f} × {(1+i)**n:.4f} = ${f_val:,.2f}."
                ),
                "periodos_comp": 2,
            }
        else:
            f_val = p * (1 + i * n)
            return {
                "tipo": "calculo",
                "categoria": "Interés Simple (F = P(1+iN))",
                "enunciado": (
                    f"Una empresa invierte ${p:,.0f} en certificados de depósito que pagan "
                    f"un interés SIMPLE de {int(i*100)}% anual durante {n} años. "
                    f"¿Cuánto tendrá acumulado al final de los {n} años?"
                ),
                "datos": [
                    ("Capital Inicial (P)", f"${p:,.2f}"),
                    ("Tasa simple (i)", f"{int(i*100)}% anual"),
                    ("Plazo (N)", f"{n} años"),
                ],
                "pista_formula": "I = (P × i) × N   |   F = P × (1 + i × N)",
                "unidad": "$",
                "respuesta_correcta": round(f_val, 2),
                "tolerancia": max(2.0, f_val * 0.01),
                "explicacion": (
                    f"En interés simple el interés se calcula solo sobre el principal:\n"
                    f"I = ${p:,.0f} × {i:.2f} × {n} = ${p*i*n:,.2f}\n"
                    f"F = ${p:,.0f} + ${p*i*n:,.2f} = ${f_val:,.2f}."
                ),
                "periodos_comp": 2,
            }

    def ej_tasa_rendimiento():
        ci = random.choice([1000, 4000, 5000, 8000, 20000])
        tasa_real = random.choice([7, 10, 12, 15, 18, 25])
        interes = ci * tasa_real / 100.0
        cf = ci + interes
        return {
            "tipo": "calculo",
            "categoria": "Tasa de Interés / Rendimiento",
            "enunciado": (
                f"Una compañía invirtió ${ci:,.0f} en un proyecto de ingeniería y al cabo de un año "
                f"obtuvo un monto final total de ${cf:,.0f}. "
                f"¿Cuál fue la tasa de rendimiento anual i(%) obtenida?"
            ),
            "datos": [
                ("Inversión Inicial (Cᵢ)", f"${ci:,.2f}"),
                ("Cantidad Final (C_f)", f"${cf:,.2f}"),
                ("Interés Ganado (I = C_f − Cᵢ)", f"${interes:,.2f}"),
            ],
            "pista_formula": "i(%) = (I / Cᵢ) × 100%  donde  I = C_f − Cᵢ",
            "unidad": "%",
            "respuesta_correcta": float(tasa_real),
            "tolerancia": 0.25,
            "explicacion": (
                f"I = ${cf:,.0f} − ${ci:,.0f} = ${interes:,.0f}.\n"
                f"i(%) = (${interes:,.0f} / ${ci:,.0f}) × 100% = {tasa_real:.2f}%."
            ),
            "periodos_comp": 2,
        }

    def ej_despeje_deposito_inicial():
        cf = random.choice([1000, 2500, 5000, 12000])
        i = random.choice([0.05, 0.08, 0.10, 0.12])
        ci = cf / (1 + i)
        return {
            "tipo": "calculo",
            "categoria": "Capital Inicial a 1 Periodo",
            "enunciado": (
                f"Hoy dispone de ${cf:,.0f} en una cuenta de ahorros que rindió {int(i*100)}% anual "
                f"durante exactamente un año. ¿Cuál fue la cantidad depositada inicialmente (Cᵢ)?"
            ),
            "datos": [
                ("Cantidad Final (C_f)", f"${cf:,.2f}"),
                ("Tasa anual (i)", f"{int(i*100)}%"),
                ("Periodo (N)", "1 año"),
            ],
            "pista_formula": "C_f = Cᵢ(1 + i)  →  Cᵢ = C_f / (1 + i)",
            "unidad": "$",
            "respuesta_correcta": round(ci, 2),
            "tolerancia": max(2.0, ci * 0.015),
            "explicacion": (
                f"Despejando el depósito inicial:\n"
                f"Cᵢ = ${cf:,.0f} / (1 + {i:.2f}) = ${ci:,.2f}."
            ),
            "periodos_comp": 2,
        }

    def ej_flujo_efectivo_neto():
        ingresos = random.choice([5310, 8500, 12000, 15400])
        gastos = random.choice([2100, 3000, 4200, 5000])
        rescate = random.choice([1500, 2000, 3500, 4000])
        fen = ingresos + rescate - gastos
        return {
            "tipo": "calculo",
            "categoria": "Flujo de Efectivo Neto (FEN)",
            "enunciado": (
                f"En el último año de vida útil de una maquinaria se esperan ingresos operativos de "
                f"${ingresos:,.0f}, gastos de mantenimiento de ${gastos:,.0f} y un valor de mercado "
                f"(rescate) de ${rescate:,.0f}. Calcule el Flujo de Efectivo Neto (FEN) del último año."
            ),
            "datos": [
                ("Ingresos anuales (+)", f"${ingresos:,.2f}"),
                ("Valor de rescate (+)", f"${rescate:,.2f}"),
                ("Gastos anuales (−)", f"${gastos:,.2f}"),
            ],
            "pista_formula": "FEN = Entradas de efectivo − Salidas de efectivo",
            "unidad": "$",
            "respuesta_correcta": float(fen),
            "tolerancia": 1.0,
            "explicacion": (
                f"Las entradas son ingresos + rescate = ${ingresos + rescate:,.0f}.\n"
                f"Restando los gastos de ${gastos:,.0f}: FEN = ${fen:,.2f}."
            ),
            "periodos_comp": 2,
        }

    return [ej_interes_simple_vs_compuesto, ej_tasa_rendimiento, ej_despeje_deposito_inicial, ej_flujo_efectivo_neto]


def _n1_banco_estatico():
    seleccion_unica = [
        {
            "tipo": "seleccion_unica",
            "categoria": "Transformación en Capital",
            "enunciado": "¿Cuándo el dinero se transforma verdaderamente en capital según la visión económica moderna?",
            "opciones": [
                "Cuando se invierte en actividades productivas o financieras con expectativa de generar rendimiento.",
                "Cuando se guarda físicamente en una caja fuerte sin riesgo de pérdida.",
                "Cuando se utiliza únicamente como medio de cambio para comprar bienes de consumo inmediato.",
                "Cuando la tasa de inflación supera el rendimiento de los depósitos bancarios.",
            ],
            "respuesta_correcta": "Cuando se invierte en actividades productivas o financieras con expectativa de generar rendimiento.",
            "explicacion": "El dinero por sí solo no es capital; se convierte en capital al invertirse para producir bienes, servicios o rendimientos futuros.",
            "periodos_comp": 1,
        },
        {
            "tipo": "seleccion_unica",
            "categoria": "Valor del Dinero e Inflación",
            "enunciado": (
                "Tiene $100 y desea un equipo que hoy cuesta $100. Si ahorra al 6% anual, "
                "pero el precio del equipo sube 8% por inflación en un año, ¿qué ocurre con su poder adquisitivo?"
            ),
            "opciones": [
                "Pierde poder adquisitivo (le faltarán $2) porque la inflación supera la tasa ganada.",
                "Gana $2 en poder adquisitivo real por haber ahorrado durante un año.",
                "Mantiene exactamente su poder adquisitivo sin ganar ni perder.",
                "Gana $6 reales sobre el precio final del equipo.",
            ],
            "respuesta_correcta": "Pierde poder adquisitivo (le faltarán $2) porque la inflación supera la tasa ganada.",
            "explicacion": "Al cabo de un año tendrá $106, pero el equipo costará $108: déficit de $2 porque la inflación (8%) excede el interés ganado (6%).",
            "periodos_comp": 1,
        },
        {
            "tipo": "seleccion_unica",
            "categoria": "Funciones del Dinero",
            "enunciado": "¿Qué función del dinero permite comparar precios de distintos bienes y cuantificar la riqueza como un estándar de medida?",
            "opciones": [
                "Unidad de cuenta",
                "Medio de cambio",
                "Depósito de valor",
                "Costo de oportunidad",
            ],
            "respuesta_correcta": "Unidad de cuenta",
            "explicacion": "La unidad de cuenta actúa como estándar de medida de valor para comparar precios y simplificar el cálculo económico.",
            "periodos_comp": 1,
        },
        {
            "tipo": "seleccion_unica",
            "categoria": "Diagrama de Flujo de Efectivo",
            "enunciado": "En un diagrama de flujo de efectivo estándar, ¿cómo se representan los egresos y qué significa n = 0?",
            "opciones": [
                "Flechas hacia abajo para egresos; n = 0 representa el presente.",
                "Flechas hacia arriba para egresos; n = 0 representa el final del año 1.",
                "Flechas hacia abajo para ingresos; n = 0 representa el futuro.",
                "Flechas horizontales para egresos; n = 0 representa el periodo anterior.",
            ],
            "respuesta_correcta": "Flechas hacia abajo para egresos; n = 0 representa el presente.",
            "explicacion": "Por convención, las flechas hacia abajo son egresos (−), hacia arriba son ingresos (+), y n = 0 es el momento presente.",
            "periodos_comp": 1,
        },
    ]

    seleccion_multiple = [
        {
            "tipo": "seleccion_multiple",
            "categoria": "Entradas de Efectivo",
            "enunciado": "Seleccione TODAS las opciones que corresponden a ENTRADAS de efectivo (ingresos) desde el punto de vista de una empresa:",
            "opciones": [
                "Valor de salvamento (rescate) de un activo",
                "Reducciones en los costos de operación atribuibles a una alternativa",
                "Ahorros en impuesto sobre la renta",
                "Costo de adquisición de maquinaria nueva",
                "Pagos de intereses y principal de un préstamo",
            ],
            "respuesta_correcta": [
                "Valor de salvamento (rescate) de un activo",
                "Reducciones en los costos de operación atribuibles a una alternativa",
                "Ahorros en impuesto sobre la renta",
            ],
            "explicacion": "El rescate, las reducciones de costos y los ahorros fiscales son entradas (+). Comprar maquinaria y pagar préstamos son salidas (−).",
            "periodos_comp": 1.5,
        },
        {
            "tipo": "seleccion_multiple",
            "categoria": "Elementos de Equivalencia",
            "enunciado": "Según la teoría de equivalencia económica, ¿de qué factores depende comparar alternativas en el tiempo? (Seleccione TODAS las correctas)",
            "opciones": [
                "La tasa de interés (i)",
                "Las cantidades de dinero implicadas",
                "El momento (tiempo) en que ocurren los ingresos y egresos",
                "La forma en que se paga el interés y se recupera el capital",
                "El color del diagrama de flujo utilizado",
            ],
            "respuesta_correcta": [
                "La tasa de interés (i)",
                "Las cantidades de dinero implicadas",
                "El momento (tiempo) en que ocurren los ingresos y egresos",
                "La forma en que se paga el interés y se recupera el capital",
            ],
            "explicacion": "La equivalencia económica depende de la tasa de interés, los montos, el tiempo de los flujos y la forma de pago/recuperación del capital.",
            "periodos_comp": 1.5,
        },
    ]

    verdadero_falso = [
        {
            "tipo": "verdadero_falso",
            "categoria": "Interés Compuesto en IE",
            "enunciado": "En Ingeniería Económica se asume por defecto que toda tasa de interés 'i' es de interés compuesto, salvo que se especifique expresamente que es interés simple.",
            "respuesta_correcta": True,
            "explicacion": "Verdadero. El análisis de IE utiliza el esquema de interés compuesto por ser el estándar en el mundo financiero real.",
            "periodos_comp": 1,
        },
        {
            "tipo": "verdadero_falso",
            "categoria": "Convención Fin de Periodo",
            "enunciado": "La convención de fin de periodo establece que todos los ingresos y egresos ocurridos dentro de un periodo se suponen sucediendo al inicio de dicho periodo.",
            "respuesta_correcta": False,
            "explicacion": "Falso. La convención de fin de periodo supone que el flujo de efectivo neto ocurre al FINAL del periodo de interés.",
            "periodos_comp": 1,
        },
        {
            "tipo": "verdadero_falso",
            "categoria": "Inflación y Crecimiento Real",
            "enunciado": "Si una inversión genera exactamente un rendimiento igual a la tasa de inflación, el dinero del inversionista crece en términos reales.",
            "respuesta_correcta": False,
            "explicacion": "Falso. Ganar igual a la inflación solo mantiene el poder adquisitivo; crecer en términos reales requiere ganar un rendimiento SUPERIOR a la inflación.",
            "periodos_comp": 1,
        },
    ]

    return seleccion_unica, seleccion_multiple, verdadero_falso


# =============================================================================
# NIVEL 2 — TEMA II (PARTE 2): FACTORES DE EQUIVALENCIA Y ANUALIDADES
# =============================================================================

def _n2_calculos(tmar):
    def ej_pago_unico_pf():
        f_val = random.choice([1000, 5000, 10000, 25000, 50000])
        i = random.choice([0.06, 0.08, 0.10, 0.12])
        n = random.choice([4, 5, 6, 8])
        p_val = f_val * factor_pf(i, n)
        return {
            "tipo": "calculo",
            "categoria": "Factor de Descuento (P/F, i, N)",
            "enunciado": (
                f"Un bono cupón cero pagará un valor nominal de ${f_val:,.0f} dentro de {n} años. "
                f"Si la tasa de interés de mercado es {int(i*100)}% anual compuesto, "
                f"¿cuál es su valor presente P hoy?"
            ),
            "datos": [
                ("Valor Futuro (F)", f"${f_val:,.2f}"),
                ("Tasa (i)", f"{int(i*100)}% anual"),
                ("Periodos (N)", f"{n} años"),
            ],
            "pista_formula": "P = F × (P/F, i, N) = F / (1 + i)ᴺ",
            "unidad": "$",
            "respuesta_correcta": round(p_val, 2),
            "tolerancia": max(5.0, p_val * 0.015),
            "explicacion": (
                f"Aplicamos el factor de descuento (P/F, {int(i*100)}%, {n}) = {factor_pf(i, n):.4f}:\n"
                f"P = ${f_val:,.0f} × {factor_pf(i, n):.4f} = ${p_val:,.2f}."
            ),
            "periodos_comp": 2,
        }

    def ej_anualidad_ordinaria_pa_o_ap():
        i = random.choice([0.06, 0.08, 0.10, 0.12, 0.15])
        n = random.choice([4, 5, 6])
        if random.choice([True, False]):
            a_val = random.choice([5000, 8000, 12000, 20000])
            p_val = a_val * factor_pa(i, n)
            return {
                "tipo": "calculo",
                "categoria": "Anualidad Vencida (P/A, i, N)",
                "enunciado": (
                    f"Una mejora en planta generará ahorros uniformes de ${a_val:,.0f} al FINAL de cada año "
                    f"durante {n} años. Con una tasa de interés del {int(i*100)}% anual, "
                    f"¿cuál es el valor presente equivalente P de estos ahorros?"
                ),
                "datos": [
                    ("Anualidad vencida (A)", f"${a_val:,.2f} / año"),
                    ("Tasa (i)", f"{int(i*100)}% anual"),
                    ("Periodos (N)", f"{n} años"),
                ],
                "pista_formula": "P = A × [(1 − (1 + i)⁻ᴺ) / i]",
                "unidad": "$",
                "respuesta_correcta": round(p_val, 2),
                "tolerancia": max(15.0, p_val * 0.015),
                "explicacion": (
                    f"(P/A, {int(i*100)}%, {n}) = {factor_pa(i, n):.4f}.\n"
                    f"P = ${a_val:,.0f} × {factor_pa(i, n):.4f} = ${p_val:,.2f}."
                ),
                "periodos_comp": 2,
            }
        else:
            p_val = random.choice([15000, 20000, 30000, 50000])
            a_val = p_val * factor_ap(i, n)
            return {
                "tipo": "calculo",
                "categoria": "Recuperación de Capital (A/P, i, N)",
                "enunciado": (
                    f"Se solicita un préstamo de ${p_val:,.0f} a pagar en {n} cuotas anuales iguales "
                    f"(vencidas) con una tasa de interés del {int(i*100)}% anual. "
                    f"Calcule el monto de cada cuota anual A."
                ),
                "datos": [
                    ("Préstamo (P)", f"${p_val:,.2f}"),
                    ("Tasa (i)", f"{int(i*100)}% anual"),
                    ("Cuotas (N)", f"{n} años"),
                ],
                "pista_formula": "A = P × [ i(1 + i)ᴺ / ((1 + i)ᴺ − 1) ]",
                "unidad": "$",
                "respuesta_correcta": round(a_val, 2),
                "tolerancia": max(10.0, a_val * 0.015),
                "explicacion": (
                    f"(A/P, {int(i*100)}%, {n}) = {factor_ap(i, n):.5f}.\n"
                    f"A = ${p_val:,.0f} × {factor_ap(i, n):.5f} = ${a_val:,.2f}."
                ),
                "periodos_comp": 2,
            }

    def ej_anualidad_anticipada():
        a_val = random.choice([6000, 10000, 12000, 15000])
        i = random.choice([0.06, 0.08, 0.10])
        n = random.choice([4, 5, 6])
        p_ord = a_val * factor_pa(i, n)
        p_ant = p_ord * (1 + i)
        return {
            "tipo": "calculo",
            "categoria": "Anualidad Anticipada",
            "enunciado": (
                f"Un seguro corporativo exige pagos de ${a_val:,.0f} al INICIO de cada año durante {n} años. "
                f"Si la tasa de interés es del {int(i*100)}% anual, ¿cuál es el valor presente (P) "
                f"de todas las primas?"
            ),
            "datos": [
                ("Pago al inicio (A)", f"${a_val:,.2f} / año"),
                ("Tasa (i)", f"{int(i*100)}% anual"),
                ("Plazo (N)", f"{n} años (anticipada)"),
            ],
            "pista_formula": "P_ant = A × (P/A, i, N) × (1 + i)",
            "unidad": "$",
            "respuesta_correcta": round(p_ant, 2),
            "tolerancia": max(15.0, p_ant * 0.015),
            "explicacion": (
                f"Primero hallamos P ordinaria = ${a_val:,.0f} × {factor_pa(i, n):.4f} = ${p_ord:,.2f}.\n"
                f"Al ser anticipada, multiplicamos por (1 + {i:.2f}):\n"
                f"P_ant = ${p_ord:,.2f} × {1+i:.2f} = ${p_ant:,.2f}."
            ),
            "periodos_comp": 2,
        }

    def ej_anualidad_diferida():
        a_val = random.choice([20000, 40000, 50000, 80000])
        i = random.choice([0.10, 0.12])
        n = random.choice([4, 5])
        k = random.choice([2, 3])
        p_k = a_val * factor_pa(i, n)
        p_0 = p_k * factor_pf(i, k)
        return {
            "tipo": "calculo",
            "categoria": "Anualidad Diferida",
            "enunciado": (
                f"Un proyecto generará ingresos de ${a_val:,.0f} al final de cada año durante {n} años, "
                f"pero el primer ingreso ocurre al final del año {k + 1} (tras {k} años de gracia/construcción). "
                f"Con una tasa de descuento del {int(i*100)}% anual, calcule el valor presente en t = 0 (P₀)."
            ),
            "datos": [
                ("Ingreso anual (A)", f"${a_val:,.2f}"),
                ("Duración ingresos (N)", f"{n} años"),
                ("Periodo de gracia (k)", f"{k} años"),
                ("Tasa (i)", f"{int(i*100)}% anual"),
            ],
            "pista_formula": "P₀ = A × (P/A, i, N) × (1 + i)⁻ᵏ",
            "unidad": "$",
            "respuesta_correcta": round(p_0, 2),
            "tolerancia": max(25.0, p_0 * 0.015),
            "explicacion": (
                f"1) Valor en t = {k}: P_{k} = ${a_val:,.0f} × {factor_pa(i, n):.4f} = ${p_k:,.2f}.\n"
                f"2) Descuento al año 0: P₀ = ${p_k:,.2f} × (1 + {i:.2f})^(-{k}) = ${p_0:,.2f}."
            ),
            "periodos_comp": 2,
        }

    def ej_despeje_n_o_i():
        p = random.choice([1000, 3000, 5000])
        f_val = p * 2
        i = random.choice([0.08, 0.10, 0.12, 0.15])
        n_res = math.log(f_val / p) / math.log(1 + i)
        return {
            "tipo": "calculo",
            "categoria": "Despeje de Tiempo (N)",
            "enunciado": (
                f"Invierte ${p:,.0f} en acciones esperando venderlas cuando su valor se duplique "
                f"(${f_val:,.0f}). Si crecen a una tasa compuesta del {int(i*100)}% anual, "
                f"¿cuántos años (N) deberá esperar?"
            ),
            "datos": [
                ("Inversión Inicial (P)", f"${p:,.2f}"),
                ("Meta Futura (F)", f"${f_val:,.2f}"),
                ("Tasa (i)", f"{int(i*100)}% anual"),
            ],
            "pista_formula": "F = P(1 + i)ᴺ  →  N = ln(F / P) / ln(1 + i)",
            "unidad": "años",
            "respuesta_correcta": round(n_res, 2),
            "tolerancia": 0.15,
            "explicacion": (
                f"N = ln(2) / ln(1 + {i:.2f}) = {math.log(2):.4f} / {math.log(1+i):.4f} = {n_res:.2f} años."
            ),
            "periodos_comp": 2,
        }

    return [ej_pago_unico_pf, ej_anualidad_ordinaria_pa_o_ap, ej_anualidad_anticipada, ej_anualidad_diferida, ej_despeje_n_o_i]


def _n2_banco_estatico():
    seleccion_unica = [
        {
            "tipo": "seleccion_unica",
            "categoria": "Notación de Factores",
            "enunciado": "Si desea saber cuánto ahorrar al final de cada año durante 8 años para reunir $100,000 en el futuro, ¿qué factor debe emplear?",
            "opciones": [
                "Factor de fondo de amortización: (A/F, i, N)",
                "Factor de recuperación de capital: (A/P, i, N)",
                "Factor de cantidad compuesta serie uniforme: (F/A, i, N)",
                "Factor de valor presente de pago único: (P/F, i, N)",
            ],
            "respuesta_correcta": "Factor de fondo de amortización: (A/F, i, N)",
            "explicacion": "Conocemos F = $100,000 y buscamos la serie uniforme A; por ello se lee 'encontrar A dado F': (A/F, i, N).",
            "periodos_comp": 1,
        },
        {
            "tipo": "seleccion_unica",
            "categoria": "Anualidad Anticipada vs. Vencida",
            "enunciado": "Si una empresa debe PAGAR un servicio durante 12 meses a la misma tasa i, ¿entre pagar $25,000 al final de cada mes o $25,000 al inicio de cada mes cuál tiene menor costo presente?",
            "opciones": [
                "Pagar al final de cada mes (anualidad vencida), pues su valor presente es menor.",
                "Pagar al inicio de cada mes (anualidad anticipada), pues su valor presente es menor.",
                "Ambas tienen exactamente el mismo valor presente.",
                "Depende únicamente del número de años y no de la tasa de interés.",
            ],
            "respuesta_correcta": "Pagar al final de cada mes (anualidad vencida), pues su valor presente es menor.",
            "explicacion": "P_anticipada = P_vencida × (1+i) > P_vencida. Para quien PAGA, postergar cada pago un periodo reduce el valor presente del desembolso.",
            "periodos_comp": 1,
        },
        {
            "tipo": "seleccion_unica",
            "categoria": "Aplicación de Anualidades",
            "enunciado": "¿Cuál de las siguientes situaciones es un ejemplo clásico de anualidad ANTICIPADA?",
            "opciones": [
                "Un contrato de arrendamiento cuya renta se paga al inicio de cada mes.",
                "Un préstamo bancario con cuotas al final de cada mes.",
                "Un bono que paga cupones al vencimiento de cada semestre.",
                "Un proyecto que comienza a recibir ingresos 3 años después de construirse.",
            ],
            "respuesta_correcta": "Un contrato de arrendamiento cuya renta se paga al inicio de cada mes.",
            "explicacion": "Arriendos, seguros y suscripciones pagadas por adelantado ocurren al inicio del periodo (t=0 hasta n−1), definiendo una anualidad anticipada.",
            "periodos_comp": 1,
        },
    ]

    seleccion_multiple = [
        {
            "tipo": "seleccion_multiple",
            "categoria": "Características de una Anualidad",
            "enunciado": "Seleccione TODAS las características esenciales que definen una renta o anualidad uniforme:",
            "opciones": [
                "Uniformidad: todos los pagos tienen la misma magnitud (A).",
                "Periodicidad: los intervalos de tiempo entre pagos son constantes.",
                "Finitud: existe un número determinado de pagos.",
                "Tasa de interés constante (i) por periodo.",
                "Los pagos deben crecer aritméticamente cada periodo.",
            ],
            "respuesta_correcta": [
                "Uniformidad: todos los pagos tienen la misma magnitud (A).",
                "Periodicidad: los intervalos de tiempo entre pagos son constantes.",
                "Finitud: existe un número determinado de pagos.",
                "Tasa de interés constante (i) por periodo.",
            ],
            "explicacion": "Una anualidad uniforme se define por uniformidad, periodicidad, finitud y tasa constante; si crece linealmente es un gradiente, no serie uniforme.",
            "periodos_comp": 1.5,
        },
        {
            "tipo": "seleccion_multiple",
            "categoria": "Anualidades Diferidas",
            "enunciado": "¿En cuáles de los siguientes escenarios se recomienda modelar una anualidad DIFERIDA? (Seleccione TODAS las correctas)",
            "opciones": [
                "Préstamos estudiantiles o industriales con periodo de gracia.",
                "Proyectos de inversión cuyos ingresos inician tras una fase de construcción.",
                "Pensiones que comenzarán a cobrarse dentro de varios años.",
                "Un alquiler comercial que se paga hoy mismo al firmar el contrato.",
            ],
            "respuesta_correcta": [
                "Préstamos estudiantiles o industriales con periodo de gracia.",
                "Proyectos de inversión cuyos ingresos inician tras una fase de construcción.",
                "Pensiones que comenzarán a cobrarse dentro de varios años.",
            ],
            "explicacion": "Las anualidades diferidas modelan flujos con un periodo de espera o gracia (k > 0) antes del inicio de los pagos.",
            "periodos_comp": 1.5,
        },
    ]

    verdadero_falso = [
        {
            "tipo": "verdadero_falso",
            "categoria": "Valor Futuro de Anualidad Diferida",
            "enunciado": "En una anualidad diferida, el periodo de gracia (k) altera la fórmula del Valor Futuro (F) calculado al final de los N pagos.",
            "respuesta_correcta": False,
            "explicacion": "Falso. Como indica la teoría, el diferimiento afecta el Valor Presente P₀ (multiplica por (1+i)⁻ᵏ), pero NO afecta el Valor Futuro F al final de los N pagos.",
            "periodos_comp": 1,
        },
        {
            "tipo": "verdadero_falso",
            "categoria": "Último Pago en Anualidad Anticipada",
            "enunciado": "En una anualidad anticipada de N periodos, el primer pago ocurre en t = 0 y el último pago ocurre en el periodo (N − 1).",
            "respuesta_correcta": True,
            "explicacion": "Verdadero. Como hay N pagos y se inicia en t = 0, los pagos caen en 0, 1, 2, ..., N − 1.",
            "periodos_comp": 1,
        },
        {
            "tipo": "verdadero_falso",
            "categoria": "Proceso de Descuento",
            "enunciado": "Encontrar el valor presente P de una cantidad futura F utilizando (P/F, i, N) se conoce como proceso de descuento.",
            "respuesta_correcta": True,
            "explicacion": "Verdadero. Capitalizar lleva P hacia F (F/P), mientras que descontar trae F hacia P (P/F).",
            "periodos_comp": 1,
        },
    ]

    return seleccion_unica, seleccion_multiple, verdadero_falso


# =============================================================================
# NIVEL 3 — TEMAS III Y IV: CAPITAL, TASAS EFECTIVAS, COSTOS Y UTILIDAD
# =============================================================================

def _n3_calculos(tmar):
    def ej_tasa_efectiva_discreta():
        r = random.choice([0.08, 0.12, 0.16, 0.18, 0.24])
        m, nombre_m = random.choice([(2, "semestralmente"), (4, "trimestralmente"), (12, "mensualmente")])
        ie = ((1 + r / m) ** m - 1) * 100
        return {
            "tipo": "calculo",
            "categoria": "Tasa Efectiva Anual",
            "enunciado": (
                f"Una entidad financiera ofrece un crédito con una tasa nominal del {int(r*100)}% anual "
                f"capitalizable {nombre_m} (m = {m}). Calcule la tasa de interés EFECTIVA anual (%)."
            ),
            "datos": [
                ("Tasa nominal anual (r)", f"{int(r*100)}%"),
                ("Frecuencia de capitalización (m)", f"{m} periodos/año"),
                ("Tasa por periodo (r/m)", f"{(r/m)*100:.2f}%"),
            ],
            "pista_formula": "i_e = (1 + r / m)ᵐ − 1",
            "unidad": "%",
            "respuesta_correcta": round(ie, 2),
            "tolerancia": 0.15,
            "explicacion": (
                f"i_e = (1 + {r:.2f}/{m})^{m} − 1 = {(1 + r/m)**m - 1:.4f} = {ie:.2f}% anual efectivo."
            ),
            "periodos_comp": 2,
        }

    def ej_tasa_efectiva_continua():
        r = random.choice([0.08, 0.10, 0.12, 0.15, 0.18])
        ie = (math.exp(r) - 1) * 100
        return {
            "tipo": "calculo",
            "categoria": "Capitalización Continua",
            "enunciado": (
                f"Un instrumento financiero paga una tasa nominal del {int(r*100)}% anual con "
                f"capitalización CONTINUA. Determine la tasa efectiva anual (%)."
            ),
            "datos": [
                ("Tasa nominal (r)", f"{int(r*100)}%"),
                ("Capitalización", "Continua (m → ∞)"),
            ],
            "pista_formula": "i_e = eʳ − 1",
            "unidad": "%",
            "respuesta_correcta": round(ie, 2),
            "tolerancia": 0.15,
            "explicacion": (
                f"Para capitalización continua: i_e = e^({r:.2f}) − 1 = {math.exp(r) - 1:.4f} = {ie:.2f}%."
            ),
            "periodos_comp": 2,
        }

    def ej_punto_equilibrio():
        cf = random.choice([12000, 18000, 24000, 30000, 45000])
        cv = random.choice([15, 20, 25, 30])
        margen = random.choice([10, 15, 20, 25, 30])
        pv = cv + margen
        q_pe = cf / (pv - cv)
        return {
            "tipo": "calculo",
            "categoria": "Punto de Equilibrio (Q_PE)",
            "enunciado": (
                f"Una planta industrial tiene costos fijos mensuales de ${cf:,.0f}, un costo variable "
                f"unitario de ${cv} y vende cada producto a ${pv}. "
                f"¿Cuántas unidades debe vender al mes para alcanzar el Punto de Equilibrio?"
            ),
            "datos": [
                ("Costos Fijos (CF)", f"${cf:,.2f}"),
                ("Costo Variable Unitario (CV_u)", f"${cv:,.2f}"),
                ("Precio de Venta Unitario (P_v)", f"${pv:,.2f}"),
            ],
            "pista_formula": "Q_PE = CF / (P_v − CV_u)",
            "unidad": "unidades",
            "respuesta_correcta": round(q_pe, 2),
            "tolerancia": 1.0,
            "explicacion": (
                f"Margen de contribución unitario = ${pv} − ${cv} = ${pv-cv}.\n"
                f"Q_PE = ${cf:,.0f} / ${pv-cv} = {q_pe:,.0f} unidades."
            ),
            "periodos_comp": 2,
        }

    def ej_costo_total_y_utilidad():
        cf = random.choice([10000, 15000, 20000])
        cv = random.choice([12, 18, 25])
        pv = cv + random.choice([15, 20, 25])
        q = random.choice([1000, 1200, 1500, 2000])
        it = pv * q
        ct = cf + cv * q
        utilidad = it - ct
        return {
            "tipo": "calculo",
            "categoria": "Utilidad Operativa (IT − CT)",
            "enunciado": (
                f"Una línea de ensamblaje produce y vende {q:,} unidades a ${pv} cada una. "
                f"Sus costos fijos son ${cf:,.0f} y el costo variable unitario es ${cv}. "
                f"Calcule la utilidad total generada."
            ),
            "datos": [
                ("Cantidad (Q)", f"{q:,} unidades"),
                ("Precio de venta (P_v)", f"${pv}"),
                ("Costos Fijos (CF)", f"${cf:,.2f}"),
                ("Costo Variable Unitario (CV_u)", f"${cv}"),
            ],
            "pista_formula": "CT = CF + CV_u·Q   |   IT = P_v·Q   |   Utilidad = IT − CT",
            "unidad": "$",
            "respuesta_correcta": round(utilidad, 2),
            "tolerancia": 2.0,
            "explicacion": (
                f"IT = ${pv} × {q:,} = ${it:,.2f}.\n"
                f"CT = ${cf:,.0f} + ${cv} × {q:,} = ${ct:,.2f}.\n"
                f"Utilidad = ${it:,.2f} − ${ct:,.2f} = ${utilidad:,.2f}."
            ),
            "periodos_comp": 2,
        }

    return [ej_tasa_efectiva_discreta, ej_tasa_efectiva_continua, ej_punto_equilibrio, ej_costo_total_y_utilidad]


def _n3_banco_estatico():
    seleccion_unica = [
        {
            "tipo": "seleccion_unica",
            "categoria": "Costo de Oportunidad",
            "enunciado": "¿Cómo se define el Costo de Oportunidad en la composición del capital?",
            "opciones": [
                "El beneficio económico que se deja de percibir al elegir una alternativa y renunciar a la mejor siguiente.",
                "El gasto fijo mensual de alquiler y servicios de una planta industrial.",
                "La suma de los costos variables multiplicados por la capacidad instalada.",
                "El valor nominal de una tasa de interés antes de capitalizar.",
            ],
            "respuesta_correcta": "El beneficio económico que se deja de percibir al elegir una alternativa y renunciar a la mejor siguiente.",
            "explicacion": "El costo de oportunidad mide el valor de la mejor alternativa sacrificada al asignar recursos limitados de capital.",
            "periodos_comp": 1,
        },
        {
            "tipo": "seleccion_unica",
            "categoria": "Frecuencia de Capitalización",
            "enunciado": "Para una misma tasa nominal anual del 12%, ¿qué frecuencia de capitalización produce la MAYOR tasa efectiva anual?",
            "opciones": [
                "Capitalización continua",
                "Capitalización trimestral",
                "Capitalización semestral",
                "Capitalización anual",
            ],
            "respuesta_correcta": "Capitalización continua",
            "explicacion": "A mayor frecuencia de capitalización (m), mayor es la tasa efectiva anual; el límite máximo ocurre con capitalización continua (e^r − 1).",
            "periodos_comp": 1,
        },
        {
            "tipo": "seleccion_unica",
            "categoria": "TMAR / TREMA",
            "enunciado": "¿Qué representa la Tasa Mínima Aceptable de Rendimiento (TMAR) en una empresa?",
            "opciones": [
                "La tasa mínima de retorno exigida por la dirección para considerar atractivo un proyecto de inversión.",
                "La tasa de inflación promedio del país menos el costo de mano de obra.",
                "El porcentaje de depreciación anual de los activos fijos.",
                "El punto donde los ingresos totales igualan a los costos totales.",
            ],
            "respuesta_correcta": "La tasa mínima de retorno exigida por la dirección para considerar atractivo un proyecto de inversión.",
            "explicacion": "La TMAR (o TREMA) es la tasa de referencia que debe igualar o superar un proyecto para ser aceptado financieramente.",
            "periodos_comp": 1,
        },
    ]

    seleccion_multiple = [
        {
            "tipo": "seleccion_multiple",
            "categoria": "Costos Fijos vs. Variables",
            "enunciado": "Seleccione TODAS las afirmaciones correctas sobre la estructura de costos y punto de equilibrio:",
            "opciones": [
                "Los costos fijos permanecen constantes ante cambios en el volumen dentro de la capacidad instalada.",
                "El costo total es la suma del costo fijo más el costo variable total.",
                "En el punto de equilibrio la utilidad operativa es exactamente cero.",
                "Si el precio de venta es menor que el costo variable unitario, siempre habrá utilidades altas.",
            ],
            "respuesta_correcta": [
                "Los costos fijos permanecen constantes ante cambios en el volumen dentro de la capacidad instalada.",
                "El costo total es la suma del costo fijo más el costo variable total.",
                "En el punto de equilibrio la utilidad operativa es exactamente cero.",
            ],
            "explicacion": "CT = CF + CV_u·Q, en el punto de equilibrio IT = CT (Utilidad = 0). Si P_v < CV_u cada unidad vendida incrementa las pérdidas.",
            "periodos_comp": 1.5,
        },
        {
            "tipo": "seleccion_multiple",
            "categoria": "Periodos de Interés vs. Pago",
            "enunciado": "Al trabajar con tasas nominales y efectivas, ¿cuáles de las siguientes relaciones son correctas? (Seleccione TODAS las correctas)",
            "opciones": [
                "Cuando m = 1 (capitalización anual), la tasa nominal coincide con la tasa efectiva anual.",
                "Cuando m > 1, la tasa efectiva anual siempre es mayor que la tasa nominal anual.",
                "Si los periodos de capitalización son más frecuentes que los de pago, debe hallarse la tasa efectiva por periodo de pago.",
                "La tasa nominal ignora completamente el valor del tiempo en el dinero compuesto.",
            ],
            "respuesta_correcta": [
                "Cuando m = 1 (capitalización anual), la tasa nominal coincide con la tasa efectiva anual.",
                "Cuando m > 1, la tasa efectiva anual siempre es mayor que la tasa nominal anual.",
                "Si los periodos de capitalización son más frecuentes que los de pago, debe hallarse la tasa efectiva por periodo de pago.",
            ],
            "explicacion": "La tasa nominal es una referencia anual r; si m > 1 la capitalización compuesta hace i_e > r, y siempre debe alinearse la tasa efectiva al periodo de pago.",
            "periodos_comp": 1.5,
        },
    ]

    verdadero_falso = [
        {
            "tipo": "verdadero_falso",
            "categoria": "Margen Real vs. Nominal",
            "enunciado": "El margen de beneficio real considera el efecto de la inflación sobre el poder adquisitivo de las ganancias, a diferencia del margen nominal.",
            "respuesta_correcta": True,
            "explicacion": "Verdadero. El beneficio real descuenta la pérdida de poder adquisitivo causada por la inflación.",
            "periodos_comp": 1,
        },
        {
            "tipo": "verdadero_falso",
            "categoria": "Tasa Nominal vs. Efectiva",
            "enunciado": "Una tasa del 12% anual capitalizable mensualmente equivale a una tasa efectiva anual exacta del 12.00%.",
            "respuesta_correcta": False,
            "explicacion": "Falso. Con m = 12, i_e = (1 + 0.12/12)^12 − 1 = 12.68% > 12%.",
            "periodos_comp": 1,
        },
    ]

    return seleccion_unica, seleccion_multiple, verdadero_falso


# =============================================================================
# NIVEL 4 — TEMA V (PARTE 1): EVALUACIÓN DE PROYECTOS (VPN, VFN Y VA)
# =============================================================================

def _n4_calculos(tmar):
    def ej_vpn_con_rescate():
        p = random.choice([10000, 20000, 25000, 40000])
        ing = int(p * random.choice([0.45, 0.50, 0.55]))
        gast = int(p * random.choice([0.15, 0.20]))
        fen = ing - gast
        s = int(p * random.choice([0.15, 0.20]))
        n = random.choice([4, 5])
        i = tmar
        vpn = -p + fen * factor_pa(i, n) + s * factor_pf(i, n)
        return {
            "tipo": "calculo",
            "categoria": "Valor Presente Neto (VPN)",
            "enunciado": (
                f"Un proyecto requiere una inversión inicial de ${p:,.0f}, genera ingresos anuales de "
                f"${ing:,.0f} con gastos anuales de ${gast:,.0f} durante {n} años y tiene un valor "
                f"de rescate de ${s:,.0f} al final del año {n}. Con TMAR = {int(i*100)}%, calcule el VPN."
            ),
            "datos": [
                ("Inversión Inicial (P)", f"${p:,.2f}"),
                ("Ingresos / Gastos anuales", f"${ing:,.0f} / ${gast:,.0f}  (FEN = ${fen:,.0f})"),
                ("Valor de rescate (S)", f"${s:,.2f}"),
                ("Vida útil (N) / TMAR (i)", f"{n} años  /  {int(i*100)}%"),
            ],
            "pista_formula": "VPN = −P + FEN(P/A, i, N) + S(P/F, i, N)",
            "unidad": "$",
            "respuesta_correcta": round(vpn, 2),
            "tolerancia": max(20.0, abs(vpn) * 0.025 + 15.0),
            "explicacion": (
                f"FEN = ${ing:,.0f} − ${gast:,.0f} = ${fen:,.0f}.\n"
                f"(P/A, {int(i*100)}%, {n}) = {factor_pa(i, n):.4f}  |  (P/F, {int(i*100)}%, {n}) = {factor_pf(i, n):.4f}.\n"
                f"VPN = −${p:,.0f} + ${fen:,.0f}({factor_pa(i, n):.4f}) + ${s:,.0f}({factor_pf(i, n):.4f}) = ${vpn:,.2f}.\n"
                f"Decisión: {'ACEPTAR (VPN > 0)' if vpn > 0 else 'RECHAZAR (VPN < 0)'}."
            ),
            "periodos_comp": 2,
        }

    def ej_vfn_desde_flujos():
        p = random.choice([15000, 25000, 30000])
        fen = int(p * random.choice([0.32, 0.35, 0.40]))
        s = random.choice([3000, 5000, 6000])
        n = random.choice([4, 5])
        i = tmar
        vfn = -p * factor_fp(i, n) + fen * factor_fa(i, n) + s
        return {
            "tipo": "calculo",
            "categoria": "Valor Futuro Neto (VFN)",
            "enunciado": (
                f"Un equipo industrial cuesta ${p:,.0f}, genera un flujo neto anual de ${fen:,.0f} "
                f"durante {n} años y tendrá un valor de mercado de ${s:,.0f} al final del año {n}. "
                f"Con TMAR = {int(i*100)}%, calcule el Valor Futuro Neto (VFN) al año {n}."
            ),
            "datos": [
                ("Inversión Inicial (P)", f"${p:,.2f}"),
                ("Flujo Neto Anual (FEN)", f"${fen:,.2f} / año"),
                ("Valor de mercado en año N (S)", f"${s:,.2f}"),
                ("Vida útil (N) / TMAR (i)", f"{n} años  /  {int(i*100)}%"),
            ],
            "pista_formula": "VFN = −P(F/P, i, N) + FEN(F/A, i, N) + S",
            "unidad": "$",
            "respuesta_correcta": round(vfn, 2),
            "tolerancia": max(25.0, abs(vfn) * 0.025 + 20.0),
            "explicacion": (
                f"(F/P, {int(i*100)}%, {n}) = {factor_fp(i, n):.4f}  |  (F/A, {int(i*100)}%, {n}) = {factor_fa(i, n):.4f}.\n"
                f"VFN = −${p:,.0f}({factor_fp(i, n):.4f}) + ${fen:,.0f}({factor_fa(i, n):.4f}) + ${s:,.0f} = ${vfn:,.2f}."
            ),
            "periodos_comp": 2,
        }

    def ej_valor_anual_rc():
        p = random.choice([25000, 35000, 50000])
        fen = int(p * random.choice([0.32, 0.36, 0.40]))
        s = random.choice([4000, 5000, 8000])
        n = random.choice([5, 6])
        i = tmar
        rc = p * factor_ap(i, n) - s * factor_af(i, n)
        va = fen - rc
        return {
            "tipo": "calculo",
            "categoria": "Valor Anual (VA) y RC",
            "enunciado": (
                f"Evalúe una maquinaria de ${p:,.0f} con vida útil de {n} años, flujo neto anual de "
                f"${fen:,.0f} y valor de rescate de ${s:,.0f}. Si la TMAR es {int(i*100)}%, "
                f"calcule el Valor Anual (VA) del proyecto."
            ),
            "datos": [
                ("Inversión (P)", f"${p:,.2f}"),
                ("Flujo Neto Anual (FEN)", f"${fen:,.2f}"),
                ("Valor de Rescate (S)", f"${s:,.2f}"),
                ("N / TMAR", f"{n} años / {int(i*100)}%"),
            ],
            "pista_formula": "RC = P(A/P, i, N) − S(A/F, i, N)   |   VA = FEN − RC",
            "unidad": "$",
            "respuesta_correcta": round(va, 2),
            "tolerancia": max(15.0, abs(va) * 0.025 + 10.0),
            "explicacion": (
                f"RC = ${p:,.0f}({factor_ap(i, n):.4f}) − ${s:,.0f}({factor_af(i, n):.4f}) = ${rc:,.2f}.\n"
                f"VA = ${fen:,.0f} − ${rc:,.2f} = ${va:,.2f}."
            ),
            "periodos_comp": 2,
        }

    return [ej_vpn_con_rescate, ej_vfn_desde_flujos, ej_valor_anual_rc]


def _n4_banco_estatico():
    seleccion_unica = [
        {
            "tipo": "seleccion_unica",
            "categoria": "Regla de Decisión del VPN",
            "enunciado": "Si al evaluar un proyecto individual a la TMAR del 15% obtenemos un VPN = $0, ¿qué significa económicamente?",
            "opciones": [
                "El proyecto rinde exactamente el 15% (la TMAR); permanecemos indiferentes.",
                "El proyecto genera pérdidas por el monto total de la inversión inicial.",
                "El proyecto no recupera ni siquiera la inversión inicial.",
                "El Valor Anual (VA) será fuertemente negativo.",
            ],
            "respuesta_correcta": "El proyecto rinde exactamente el 15% (la TMAR); permanecemos indiferentes.",
            "explicacion": "Un VPN = 0 (y equivalentemente VA = 0, VFN = 0) significa que el proyecto logra exactamente la rentabilidad mínima exigida (TMAR).",
            "periodos_comp": 1,
        },
        {
            "tipo": "seleccion_unica",
            "categoria": "Equivalencia entre VP, VF y VA",
            "enunciado": "¿Cuál ecuación expresa correctamente la equivalencia entre el Valor Anual (VA), el Valor Presente (VP) y el Valor Futuro (VF)?",
            "opciones": [
                "VA = VP(A/P, i, N) = VF(A/F, i, N)",
                "VA = VP(P/A, i, N) = VF(F/A, i, N)",
                "VA = VP(F/P, i, N) = VF(P/F, i, N)",
                "VA = (VP + VF) / N",
            ],
            "respuesta_correcta": "VA = VP(A/P, i, N) = VF(A/F, i, N)",
            "explicacion": "Los tres indicadores son equivalentes en el tiempo: VA = VP(A/P, i, N) = VF(A/F, i, N).",
            "periodos_comp": 1,
        },
        {
            "tipo": "seleccion_unica",
            "categoria": "Valor de Mercado Negativo",
            "enunciado": "En un ejercicio de evaluación de proyectos, ¿qué significa que un activo tenga un valor de rescate (mercado) de −$1,000?",
            "opciones": [
                "Existe un costo neto de $1,000 al final de la vida útil por deshacerse o desmantelar el activo.",
                "El activo se vende con $1,000 de ganancia extraordinaria.",
                "El proyecto debe rechazarse automáticamente sin calcular el VPN.",
                "Se trata de un error de signos porque el valor de rescate nunca puede ser negativo.",
            ],
            "respuesta_correcta": "Existe un costo neto de $1,000 al final de la vida útil por deshacerse o desmantelar el activo.",
            "explicacion": "Un valor de mercado negativo representa un flujo de salida (egreso) al final del proyecto por desmantelamiento o disposición final.",
            "periodos_comp": 1,
        },
    ]

    seleccion_multiple = [
        {
            "tipo": "seleccion_multiple",
            "categoria": "Recuperación de Capital (RC)",
            "enunciado": "La Recuperación de Capital RC(i%) cubre anualmente dos conceptos fundamentales. Seleccione AMBOS:",
            "opciones": [
                "La pérdida de valor del activo a lo largo de su vida útil.",
                "El interés sobre el capital invertido a la TREMA / TMAR.",
                "Los ingresos por ventas anuales del producto.",
                "El impuesto sobre la renta corporativo.",
            ],
            "respuesta_correcta": [
                "La pérdida de valor del activo a lo largo de su vida útil.",
                "El interés sobre el capital invertido a la TREMA / TMAR.",
            ],
            "explicacion": "RC(i%) = P(A/P, i, N) − S(A/F, i, N) distribuye anualmente la pérdida de valor (depreciación económica) y el interés mínimo sobre el capital.",
            "periodos_comp": 1.5,
        },
        {
            "tipo": "seleccion_multiple",
            "categoria": "Características del Método de Análisis",
            "enunciado": "Seleccione TODAS las características deseables de un buen método de evaluación económica de proyectos:",
            "opciones": [
                "Ser capaz de seleccionar la mejor opción entre alternativas mutuamente exclusivas.",
                "Tomar en cuenta todos los flujos de efectivo del proyecto (positivos y negativos).",
                "Ser consistente en los supuestos teóricos que le dieron origen.",
                "Ignorar los flujos que ocurren después del segundo año.",
            ],
            "respuesta_correcta": [
                "Ser capaz de seleccionar la mejor opción entre alternativas mutuamente exclusivas.",
                "Tomar en cuenta todos los flujos de efectivo del proyecto (positivos y negativos).",
                "Ser consistente en los supuestos teóricos que le dieron origen.",
            ],
            "explicacion": "Un método robusto evalúa todos los flujos de efectivo, elige coherentemente entre opciones excluyentes y mantiene consistencia teórica.",
            "periodos_comp": 1.5,
        },
    ]

    verdadero_falso = [
        {
            "tipo": "verdadero_falso",
            "categoria": "Consistencia VP vs. VF",
            "enunciado": "Un proyecto individual con VPN > 0 a una TMAR dada puede llegar a tener un VFN < 0 a esa misma TMAR.",
            "respuesta_correcta": False,
            "explicacion": "Falso. Como VFN = VPN × (1 + i)ᴺ y (1 + i)ᴺ > 0 siempre, VPN y VFN tienen necesariamente el mismo signo y llevan a la misma decisión.",
            "periodos_comp": 1,
        },
        {
            "tipo": "verdadero_falso",
            "categoria": "Uso del Valor Futuro",
            "enunciado": "El análisis de Valor Futuro (VF) es especialmente útil para decidir si vender o conservar una propiedad y en proyectos que producen al final del horizonte.",
            "respuesta_correcta": True,
            "explicacion": "Verdadero. Tal como indica el Tema V, el VF se usa frecuentemente en decisiones de venta/conservación y activos con retornos al final del periodo.",
            "periodos_comp": 1,
        },
    ]

    return seleccion_unica, seleccion_multiple, verdadero_falso


# =============================================================================
# NIVEL 5 — TEMA V (PARTE 2): RENTABILIDAD Y LIQUIDEZ (TIR, TER Y PRI)
# =============================================================================

def _n5_calculos(tmar):
    def ej_tir_anualidad():
        p = random.choice([10000, 20000, 30000, 50000])
        tir_real = random.choice([0.10, 0.12, 0.15, 0.18, 0.20])
        n = random.choice([3, 4, 5])
        a_val = round(p * factor_ap(tir_real, n), 2)
        return {
            "tipo": "calculo",
            "categoria": "Tasa Interna de Rendimiento (TIR)",
            "enunciado": (
                f"Un proyecto requiere una inversión inicial de ${p:,.0f} y genera ahorros uniformes "
                f"de ${a_val:,.2f} al final de cada año durante {n} años (sin valor de rescate). "
                f"Calcule la Tasa Interna de Rendimiento (TIR %) del proyecto."
            ),
            "datos": [
                ("Inversión (P)", f"${p:,.2f}"),
                ("Flujo anual uniforme (A)", f"${a_val:,.2f}"),
                ("Vida útil (N)", f"{n} años"),
                ("Factor (P/A, TIR, N) = P / A", f"{p / a_val:.4f}"),
            ],
            "pista_formula": "0 = −P + A(P/A, TIR, N)  →  (P/A, TIR, N) = P / A",
            "unidad": "%",
            "respuesta_correcta": round(tir_real * 100, 2),
            "tolerancia": 0.4,
            "explicacion": (
                f"(P/A, TIR, {n}) = ${p:,.0f} / ${a_val:,.2f} = {p/a_val:.4f}.\n"
                f"Verificando: para i = {int(tir_real*100)}%, (P/A, {int(tir_real*100)}%, {n}) = {factor_pa(tir_real, n):.4f}.\n"
                f"Por tanto, TIR = {tir_real*100:.2f}%."
            ),
            "periodos_comp": 2,
        }

    def ej_ter_tirm():
        p = random.choice([10000, 20000, 25000])
        n = random.choice([3, 4, 5])
        r = random.choice([0.08, 0.09, 0.10, 0.12])
        a_val = round(p * factor_ap(r + 0.04, n), 0)
        f_abonos = a_val * factor_fa(r, n)
        ter = ((f_abonos / p) ** (1.0 / n) - 1.0) * 100.0
        return {
            "tipo": "calculo",
            "categoria": "Tasa Externa de Rendimiento (TER / TIRM)",
            "enunciado": (
                f"Se invierten ${p:,.0f} en un proyecto que genera flujos anuales de ${a_val:,.0f} "
                f"durante {n} años. Los ingresos pueden reinvertirse a una tasa externa r = {int(r*100)}% anual. "
                f"Calcule la Tasa Externa de Rendimiento (TER %)."
            ),
            "datos": [
                ("Inversión Inicial (P)", f"${p:,.2f}"),
                ("Flujo Anual (A)", f"${a_val:,.2f}"),
                ("Plazo (N)", f"{n} años"),
                ("Tasa de reinversión (r)", f"{int(r*100)}% anual"),
            ],
            "pista_formula": "F = A(F/A, r, N)   |   TER = (F / P)^(1/N) − 1",
            "unidad": "%",
            "respuesta_correcta": round(ter, 2),
            "tolerancia": 0.3,
            "explicacion": (
                f"1) F = ${a_val:,.0f} × (F/A, {int(r*100)}%, {n}) = ${a_val:,.0f} × {factor_fa(r, n):.4f} = ${f_abonos:,.2f}.\n"
                f"2) TER = (${f_abonos:,.2f} / ${p:,.0f})^(1/{n}) − 1 = {ter:.2f}%."
            ),
            "periodos_comp": 2,
        }

    def ej_pri_simple():
        fen = random.choice([4000, 5000, 8000, 12000, 15000])
        np_val = random.choice([2.5, 3.0, 3.5, 4.0, 4.5])
        p = int(fen * np_val)
        return {
            "tipo": "calculo",
            "categoria": "PRI Simple (i = 0%)",
            "enunciado": (
                f"Una inversión de ${p:,.0f} genera flujos de efectivo netos uniformes de ${fen:,.0f} al año. "
                f"Calcule el Periodo de Recuperación Simple (n_p en años, con i = 0%)."
            ),
            "datos": [
                ("Inversión Inicial (P)", f"${p:,.2f}"),
                ("Flujo de Efectivo Neto (FEN)", f"${fen:,.2f} / año"),
                ("Tasa considerada", "i = 0% (Simple)"),
            ],
            "pista_formula": "n_p = P / FEN",
            "unidad": "años",
            "respuesta_correcta": round(np_val, 2),
            "tolerancia": 0.1,
            "explicacion": f"n_p = ${p:,.0f} / ${fen:,.0f} = {np_val:.2f} años.",
            "periodos_comp": 2,
        }

    def ej_pri_descontado():
        p = random.choice([20000, 30000, 50000])
        i = random.choice([0.10, 0.12])
        fen = int(p * random.choice([0.30, 0.35, 0.40]))
        np_desc = -math.log(1.0 - (p * i) / fen) / math.log(1.0 + i)
        return {
            "tipo": "calculo",
            "categoria": "PRI Descontado (i > 0%)",
            "enunciado": (
                f"Un proyecto requiere una inversión de ${p:,.0f} y genera un flujo neto anual constante "
                f"de ${fen:,.0f}. Si la TMAR es del {int(i*100)}% anual, calcule el Periodo de Recuperación "
                f"DESCONTADO (n_p en años)."
            ),
            "datos": [
                ("Inversión Inicial (P)", f"${p:,.2f}"),
                ("Flujo Neto Anual (FEN)", f"${fen:,.2f} / año"),
                ("TMAR (i)", f"{int(i*100)}% anual"),
            ],
            "pista_formula": "0 = −P + FEN(P/A, i, n_p)  →  n_p = −ln(1 − P·i / FEN) / ln(1 + i)",
            "unidad": "años",
            "respuesta_correcta": round(np_desc, 2),
            "tolerancia": 0.15,
            "explicacion": (
                f"P·i / FEN = ({p:,.0f} × {i:.2f}) / {fen:,.0f} = {(p*i)/fen:.4f}.\n"
                f"n_p = −ln(1 − {(p*i)/fen:.4f}) / ln(1 + {i:.2f}) = {np_desc:.2f} años."
            ),
            "periodos_comp": 2,
        }

    return [ej_tir_anualidad, ej_ter_tirm, ej_pri_simple, ej_pri_descontado]


def _n5_banco_estatico():
    seleccion_unica = [
        {
            "tipo": "seleccion_unica",
            "categoria": "Definición de la TIR",
            "enunciado": "¿Cuál de las siguientes afirmaciones describe correctamente la Tasa Interna de Rendimiento (TIR)?",
            "opciones": [
                "Es la tasa de interés i* a la cual VPN(i*) = VF(i*) = VA(i*) = 0 y el saldo final del proyecto llega a cero.",
                "Es la tasa mínima que fija la gerencia según la inflación esperada.",
                "Es el tiempo en años requerido para recuperar el capital sin considerar intereses.",
                "Es siempre inferior a la Tasa Externa de Rendimiento (TER).",
            ],
            "respuesta_correcta": "Es la tasa de interés i* a la cual VPN(i*) = VF(i*) = VA(i*) = 0 y el saldo final del proyecto llega a cero.",
            "explicacion": "La TIR equilibra el valor presente de entradas y salidas (VPN = 0) y representa el rendimiento sobre el saldo no recuperado del proyecto.",
            "periodos_comp": 1,
        },
        {
            "tipo": "seleccion_unica",
            "categoria": "Criterio de Decisión PRI",
            "enunciado": "¿En qué situación específica es más recomendable utilizar el Periodo de Recuperación (PRI)?",
            "opciones": [
                "En análisis de riesgo, liquidez y entornos económicos volátiles.",
                "Cuando se busca maximizar el valor absoluto de proyectos a 30 años sin importar liquidez.",
                "Exclusivamente para calcular la tasa nominal bancaria.",
                "Cuando los flujos de efectivo son todos negativos.",
            ],
            "respuesta_correcta": "En análisis de riesgo, liquidez y entornos económicos volátiles.",
            "explicacion": "El PRI mide rapidez de retorno y liquidez; se acepta si PRI ≤ Vida útil y entre alternativas se prefiere el menor PRI.",
            "periodos_comp": 1,
        },
        {
            "tipo": "seleccion_unica",
            "categoria": "Ventaja de la TER / TIRM",
            "enunciado": "¿Por qué surgió la Tasa Externa de Rendimiento (TER o TIRM) frente a la TIR tradicional?",
            "opciones": [
                "Porque usa una tasa de reinversión más realista (r) y evita el problema de múltiples TIR.",
                "Porque elimina la necesidad de conocer la inversión inicial del proyecto.",
                "Porque asume que la tasa de interés es siempre 0%.",
                "Porque solo funciona para proyectos de 1 año de duración.",
            ],
            "respuesta_correcta": "Porque usa una tasa de reinversión más realista (r) y evita el problema de múltiples TIR.",
            "explicacion": "La TER/TIRM remedia la suposición poco realista de reinvertir flujos intermedios a la misma TIR y garantiza una solución única.",
            "periodos_comp": 1,
        },
    ]

    seleccion_multiple = [
        {
            "tipo": "seleccion_multiple",
            "categoria": "Criterios de Aceptación",
            "enunciado": "Para un proyecto individual con TMAR = 12% y vida útil de 6 años, seleccione TODOS los resultados que indican ACEPTAR o viabilidad:",
            "opciones": [
                "TIR = 16% (TIR ≥ TMAR)",
                "TER = 13.5% (TER ≥ TMAR)",
                "PRI descontado = 4.2 años (PRI ≤ Vida útil)",
                "TIR = 9.5% (TIR < TMAR)",
                "PRI descontado = 8.5 años (PRI > Vida útil)",
            ],
            "respuesta_correcta": [
                "TIR = 16% (TIR ≥ TMAR)",
                "TER = 13.5% (TER ≥ TMAR)",
                "PRI descontado = 4.2 años (PRI ≤ Vida útil)",
            ],
            "explicacion": "Se acepta cuando TIR ≥ TMAR, TER ≥ TMAR y PRI ≤ Vida útil (6 años).",
            "periodos_comp": 1.5,
        },
        {
            "tipo": "seleccion_multiple",
            "categoria": "Tasa de Reinversión en TER",
            "enunciado": "¿Qué tasas suele utilizar normalmente una empresa o banco como tasa de reinversión (r) al calcular la TER? (Seleccione TODAS las correctas)",
            "opciones": [
                "Tasa de interés de mercado para inversiones de similar riesgo",
                "Costo de oportunidad del capital",
                "La TMAR de la organización",
                "Una tasa negativa igual al valor de rescate",
            ],
            "respuesta_correcta": [
                "Tasa de interés de mercado para inversiones de similar riesgo",
                "Costo de oportunidad del capital",
                "La TMAR de la organización",
            ],
            "explicacion": "La tasa de reinversión externa (r) corresponde al costo de oportunidad, tasa de mercado de riesgo similar o TMAR de la empresa.",
            "periodos_comp": 1.5,
        },
    ]

    verdadero_falso = [
        {
            "tipo": "verdadero_falso",
            "categoria": "PRI Simple y VDT",
            "enunciado": "El Periodo de Recuperación Simple (i = 0%) considera el valor del dinero en el tiempo y mide con exactitud la rentabilidad total del proyecto.",
            "respuesta_correcta": False,
            "explicacion": "Falso. El PRI simple NO considera el valor del dinero en el tiempo; indica liquidez inicial, no rentabilidad completa.",
            "periodos_comp": 1,
        },
        {
            "tipo": "verdadero_falso",
            "categoria": "PRI Descontado vs. Simple",
            "enunciado": "Para un mismo proyecto rentable con i > 0%, el Periodo de Recuperación Descontado siempre será mayor que el Periodo de Recuperación Simple.",
            "respuesta_correcta": True,
            "explicacion": "Verdadero. Al descontar los flujos futuros a la tasa i > 0%, su valor presente es menor, por lo que toma más años recuperar la inversión inicial P.",
            "periodos_comp": 1,
        },
    ]

    return seleccion_unica, seleccion_multiple, verdadero_falso


# =============================================================================
# NIVEL 6 — TEMA VI: SELECCIÓN DE ALTERNATIVAS Y FÓRMULAS DE EXCEL
# =============================================================================

def _n6_calculos(tmar):
    def ej_vpn_incremental_vidas_iguales():
        i = random.choice([0.10, 0.12])
        n = 5
        pa = random.choice([40000, 50000])
        pb = pa + random.choice([15000, 20000])
        aa = int(pa * 0.36)
        ab = aa + random.choice([3500, 4000, 6000, 7500])
        delta_p = pb - pa
        delta_a = ab - aa
        vpn_inc = -delta_p + delta_a * factor_pa(i, n)
        return {
            "tipo": "calculo",
            "categoria": "Análisis Incremental (VPN_(B−A))",
            "enunciado": (
                f"Dos máquinas mutuamente excluyentes tienen vida útil de {n} años y TMAR = {int(i*100)}%.\n"
                f"• Máquina A: Inversión ${pa:,.0f}, Flujo anual ${aa:,.0f}.\n"
                f"• Máquina B: Inversión ${pb:,.0f}, Flujo anual ${ab:,.0f}.\n"
                f"Calcule el VPN INCREMENTAL (B vs. A) para verificar si se justifica la inversión adicional."
            ),
            "datos": [
                ("Inversión adicional (ΔP = P_B − P_A)", f"${delta_p:,.2f}"),
                ("Flujo anual adicional (ΔA = A_B − A_A)", f"${delta_a:,.2f} / año"),
                ("Vida útil (N) / TMAR (i)", f"{n} años / {int(i*100)}%"),
            ],
            "pista_formula": "VPN_(B−A) = −(P_B − P_A) + (A_B − A_A) × (P/A, i, N)",
            "unidad": "$",
            "respuesta_correcta": round(vpn_inc, 2),
            "tolerancia": max(15.0, abs(vpn_inc) * 0.025 + 15.0),
            "explicacion": (
                f"(P/A, {int(i*100)}%, {n}) = {factor_pa(i, n):.4f}.\n"
                f"VPN_(B−A) = −${delta_p:,.0f} + ${delta_a:,.0f}({factor_pa(i, n):.4f}) = ${vpn_inc:,.2f}.\n"
                f"{'Como VPN_(B−A) > 0, se justifica elegir B.' if vpn_inc > 0 else 'Como VPN_(B−A) < 0, NO se justifica B; se elige A.'}"
            ),
            "periodos_comp": 2,
        }

    def ej_vidas_diferentes_va():
        i = random.choice([0.10, 0.12])
        p = random.choice([50000, 65000, 80000])
        n = random.choice([4, 6, 8])
        a_ing = random.choice([18000, 22000, 26000])
        va = -p * factor_ap(i, n) + a_ing
        return {
            "tipo": "calculo",
            "categoria": "Vidas Diferentes — Cálculo de VA",
            "enunciado": (
                f"Para comparar máquinas con vidas útiles diferentes (TMAR = {int(i*100)}%, rescate = $0), "
                f"calcule el Valor Anual (VA) de una máquina con inversión inicial de ${p:,.0f}, "
                f"vida útil de {n} años y flujo anual neto de ${a_ing:,.0f}."
            ),
            "datos": [
                ("Inversión Inicial (P)", f"${p:,.2f}"),
                ("Flujo Anual Neto (A)", f"${a_ing:,.2f}"),
                ("Vida útil (N) / TMAR (i)", f"{n} años / {int(i*100)}%"),
                ("Valor de Rescate (S)", "$0.00"),
            ],
            "pista_formula": "VA = −P(A/P, i, N) + A",
            "unidad": "$",
            "respuesta_correcta": round(va, 2),
            "tolerancia": max(15.0, abs(va) * 0.025 + 10.0),
            "explicacion": (
                f"(A/P, {int(i*100)}%, {n}) = {factor_ap(i, n):.5f}.\n"
                f"VA = −${p:,.0f}({factor_ap(i, n):.5f}) + ${a_ing:,.0f} = ${va:,.2f}."
            ),
            "periodos_comp": 2,
        }

    def ej_mcm_y_vpn_horizonte():
        vidas = random.choice([(3, 4, 6), (4, 6, 8), (2, 3, 5), (3, 5, 6)])
        mcm = mcm_lista(vidas)
        va_ej = random.choice([1500, 2500, 4000, 6000])
        i = 0.12
        vpn_mcm = va_ej * factor_pa(i, mcm)
        return {
            "tipo": "calculo",
            "categoria": "VPN sobre Horizonte MCM",
            "enunciado": (
                f"Tres alternativas mutuamente excluyentes tienen vidas útiles de {vidas[0]}, {vidas[1]} y {vidas[2]} años. "
                f"Si una de ellas posee un Valor Anual de VA = ${va_ej:,.0f} a una TMAR del {int(i*100)}%, "
                f"calcule su VPN equivalente sobre el horizonte común del Mínimo Común Múltiplo (MCM = {mcm} años)."
            ),
            "datos": [
                ("Vidas útiles", f"{vidas[0]}, {vidas[1]} y {vidas[2]} años"),
                ("MCM (Horizonte común)", f"{mcm} años"),
                ("Valor Anual (VA)", f"${va_ej:,.2f}"),
                ("TMAR (i)", f"{int(i*100)}%"),
            ],
            "pista_formula": "VPN_MCM = VA × (P/A, i, MCM)",
            "unidad": "$",
            "respuesta_correcta": round(vpn_mcm, 2),
            "tolerancia": max(25.0, vpn_mcm * 0.02),
            "explicacion": (
                f"MCM({vidas[0]}, {vidas[1]}, {vidas[2]}) = {mcm} años.\n"
                f"(P/A, 12%, {mcm}) = {factor_pa(i, mcm):.4f}.\n"
                f"VPN_MCM = ${va_ej:,.0f} × {factor_pa(i, mcm):.4f} = ${vpn_mcm:,.2f}."
            ),
            "periodos_comp": 2,
        }

    return [ej_vpn_incremental_vidas_iguales, ej_vidas_diferentes_va, ej_mcm_y_vpn_horizonte]


def _n6_banco_estatico():
    seleccion_unica = [
        {
            "tipo": "seleccion_unica",
            "categoria": "Clasificación de Alternativas",
            "enunciado": "Dos proyectos A y B se evalúan juntos y cumplen: VAN(A y B) > VAN_A + VAN_B. ¿Cómo se clasifican estas alternativas?",
            "opciones": [
                "Alternativas complementarias",
                "Alternativas independientes",
                "Alternativas parcialmente excluyentes",
                "Alternativas mutuamente excluyentes",
            ],
            "respuesta_correcta": "Alternativas complementarias",
            "explicacion": "Son complementarias cuando ejecutar un proyecto mejora la rentabilidad del otro (sinergia): VAN(A y B) > VAN_A + VAN_B.",
            "periodos_comp": 1,
        },
        {
            "tipo": "seleccion_unica",
            "categoria": "Fórmulas de Excel en IE",
            "enunciado": "¿Qué función de Excel calcula el Valor Anual Equivalente (o pago periódico constante A) a partir de un valor presente o futuro?",
            "opciones": [
                "=PAGO(tasa, nper, va, vf, tipo)",
                "=VNA(tasa, serie)",
                "=TIRM(valores, tasa_fin, tasa_reinv)",
                "=NPER(tasa, pago, va, vf, tipo)",
            ],
            "respuesta_correcta": "=PAGO(tasa, nper, va, vf, tipo)",
            "explicacion": "La función =PAGO calcula cantidades periódicas equivalentes (A / VAE) basadas en VA y/o VF a una tasa constante.",
            "periodos_comp": 1,
        },
        {
            "tipo": "seleccion_unica",
            "categoria": "Criterio de Signos en Excel",
            "enunciado": "Al usar =VF(tasa, nper, pago, va, tipo) en Excel e ingresar una inversión inicial (va) con signo NEGATIVO, ¿con qué signo saldrá el Valor Futuro (VF)?",
            "opciones": [
                "Positivo (recuperación futura), por el criterio de doble perspectiva.",
                "Negativo, porque todos los argumentos deben conservar el mismo signo.",
                "Siempre igual a cero si no se indica el parámetro 'tipo'.",
                "Arroja error #NUM! si va es negativo.",
            ],
            "respuesta_correcta": "Positivo (recuperación futura), por el criterio de doble perspectiva.",
            "explicacion": "Excel aplica la doble perspectiva en VA, VF y PAGO: el flujo de entrada (egreso negativo) y el flujo de salida (ingreso positivo) tienen signos opuestos.",
            "periodos_comp": 1,
        },
        {
            "tipo": "seleccion_unica",
            "categoria": "Método Recomendado por Situación",
            "enunciado": "Para comparar alternativas mutuamente excluyentes con VIDAS ÚTILES DIFERENTES de forma más rápida y directa, ¿qué método se recomienda?",
            "opciones": [
                "Valor Anual (VA), eligiendo el mayor VA.",
                "VPN directo sobre la vida útil individual de cada máquina sin ajustar el horizonte.",
                "PRI simple (i = 0%).",
                "Interés simple acumulado.",
            ],
            "respuesta_correcta": "Valor Anual (VA), eligiendo el mayor VA.",
            "explicacion": "El VA anualiza cada alternativa sobre su propia vida útil y permite comparar directamente alternativas con vidas diferentes.",
            "periodos_comp": 1,
        },
    ]

    seleccion_multiple = [
        {
            "tipo": "seleccion_multiple",
            "categoria": "Suposiciones del Enfoque MCM",
            "enunciado": "Al comparar alternativas de vidas diferentes con VPN sobre el Mínimo Común Múltiplo (MCM), seleccione TODAS las suposiciones requeridas:",
            "opciones": [
                "El servicio ofrecido por las alternativas será necesario durante el MCM de años o más.",
                "La alternativa seleccionada se repetirá exactamente en la misma forma en cada ciclo de vida.",
                "Los estimados del flujo de efectivo serán los mismos en cada ciclo de vida.",
                "La tasa de interés debe ser exactamente 0% durante el segundo ciclo.",
            ],
            "respuesta_correcta": [
                "El servicio ofrecido por las alternativas será necesario durante el MCM de años o más.",
                "La alternativa seleccionada se repetirá exactamente en la misma forma en cada ciclo de vida.",
                "Los estimados del flujo de efectivo serán los mismos en cada ciclo de vida.",
            ],
            "explicacion": "El enfoque del MCM requiere igual servicio: necesidad por MCM años, repetición idéntica y mismos flujos estimados por ciclo.",
            "periodos_comp": 1.5,
        },
        {
            "tipo": "seleccion_multiple",
            "categoria": "Argumentos de Funciones Excel",
            "enunciado": "Seleccione TODAS las afirmaciones correctas sobre las funciones financieras de Excel:",
            "opciones": [
                "En =VA, =VF y =PAGO, el parámetro tipo = 0 (u omitido) representa pagos al FINAL del periodo.",
                "En =VA, =VF y =PAGO, el parámetro tipo = 1 representa pagos al INICIO del periodo (anticipada).",
                "En =TIR(valores), el rango debe contener al menos un valor positivo y uno negativo.",
                "La función =TIRM requiere tanto la tasa de financiación como la tasa de reinversión.",
                "La función =VNA(tasa, serie) incluye automáticamente el flujo de t = 0 sin descontarlo.",
            ],
            "respuesta_correcta": [
                "En =VA, =VF y =PAGO, el parámetro tipo = 0 (u omitido) representa pagos al FINAL del periodo.",
                "En =VA, =VF y =PAGO, el parámetro tipo = 1 representa pagos al INICIO del periodo (anticipada).",
                "En =TIR(valores), el rango debe contener al menos un valor positivo y uno negativo.",
                "La función =TIRM requiere tanto la tasa de financiación como la tasa de reinversión.",
            ],
            "explicacion": "Todas son correctas excepto =VNA: en Excel =VNA descuenta desde el periodo 1, por lo que la inversión inicial t=0 se suma fuera de la función.",
            "periodos_comp": 1.5,
        },
    ]

    verdadero_falso = [
        {
            "tipo": "verdadero_falso",
            "categoria": "Alternativa 'No Hacer Nada'",
            "enunciado": "Al evaluar alternativas mutuamente excluyentes, si ninguna resulta financieramente atractiva (todos los VPN < 0), se debe seleccionar obligatoriamente la de menor pérdida sin opción de descartarlas.",
            "respuesta_correcta": False,
            "explicacion": "Falso. Siempre existe la alternativa 'no hacer nada' (que es la primera que se debe analizar) cuando ninguna opción de inversión genera rendimiento aceptable.",
            "periodos_comp": 1,
        },
        {
            "tipo": "verdadero_falso",
            "categoria": "Coincidencia VA y VPN sobre MCM",
            "enunciado": "Evaluar alternativas mutuamente excluyentes de vidas diferentes mediante el Valor Anual (VA) produce exactamente la misma elección que usar el VPN sobre el MCM de sus vidas.",
            "respuesta_correcta": True,
            "explicacion": "Verdadero. Como VPN_MCM = VA × (P/A, i, MCM) y el factor (P/A, i, MCM) es positivo e idéntico para todas, el orden de preferencia coincide exactamente.",
            "periodos_comp": 1,
        },
    ]

    return seleccion_unica, seleccion_multiple, verdadero_falso


# =============================================================================
# GENERADOR DE RONDA DE 5 EJERCICIOS MEZCLADOS POR NIVEL
# =============================================================================

def generar_ronda_nivel(nivel_id, tasas_posibles):
    """
    Genera exactamente 5 ejercicios mezclados para el nivel indicado:
    - 2 ejercicios prácticos de cálculo numérico (dinámicos)
    - 1 pregunta de selección única
    - 1 pregunta de selección múltiple
    - 1 pregunta de verdadero o falso
    Todos mezclados aleatoriamente y con la TMAR sincronizada con el HUD.
    """
    if isinstance(tasas_posibles, (int, float)):
        tasas_lista = [float(tasas_posibles)]
    else:
        tasas_lista = list(tasas_posibles)

    mapa_calculos = {
        1: _n1_calculos,
        2: _n2_calculos,
        3: _n3_calculos,
        4: _n4_calculos,
        5: _n5_calculos,
        6: _n6_calculos,
    }
    mapa_estaticos = {
        1: _n1_banco_estatico,
        2: _n2_banco_estatico,
        3: _n3_banco_estatico,
        4: _n4_banco_estatico,
        5: _n5_banco_estatico,
        6: _n6_banco_estatico,
    }

    sel_unica, sel_mult, vf_list = mapa_estaticos[nivel_id]()

    # Elegir 2 generadores de cálculo distintos, cada uno con su TMAR sincronizada
    plantilla_calc = mapa_calculos[nivel_id](tasas_lista[0])
    indices_calc = random.sample(range(len(plantilla_calc)), k=min(2, len(plantilla_calc)))
    ejercicios = []
    for idx in indices_calc:
        tasa_ej = random.choice(tasas_lista)
        fn = mapa_calculos[nivel_id](tasa_ej)[idx]
        ej = fn()
        ej["tmar"] = tasa_ej
        ejercicios.append(ej)

    # 1 selección única (con opciones mezcladas)
    q_unica = dict(random.choice(sel_unica))
    opciones_u = list(q_unica["opciones"])
    random.shuffle(opciones_u)
    q_unica["opciones"] = opciones_u
    q_unica["tmar"] = random.choice(tasas_lista)
    ejercicios.append(q_unica)

    # 1 selección múltiple (con opciones mezcladas)
    q_mult = dict(random.choice(sel_mult))
    opciones_m = list(q_mult["opciones"])
    random.shuffle(opciones_m)
    q_mult["opciones"] = opciones_m
    q_mult["tmar"] = random.choice(tasas_lista)
    ejercicios.append(q_mult)

    # 1 verdadero/falso
    q_vf = dict(random.choice(vf_list))
    q_vf["tmar"] = random.choice(tasas_lista)
    ejercicios.append(q_vf)

    random.shuffle(ejercicios)
    return ejercicios
