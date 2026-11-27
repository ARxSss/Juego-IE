"""
Catálogo de pisos (niveles), temas, puestos corporativos, salarios, tutorial,
conceptos clave y fórmulas de Ingeniería Económica (UNIMAR - Código INE0904341).
"""

PUESTOS_CARRERA = [
    "Empleado Novato",
    "Analista Junior",
    "Analista Financiero",
    "Consultor de Costos",
    "Evaluador Senior",
    "Director de Inversiones",
    "👑 Jefe de la Empresa (CEO)",
]

NIVELES_CONFIG = [
    {
        "id": 1,
        "piso": 1,
        "tema": "Tema II (Parte 1)",
        "titulo": "Valor del Dinero en el Tiempo e Interés",
        "subtitulo": "Dinero, capital, interés simple y compuesto, equivalencia y flujos de efectivo.",
        "puesto_requerido": "Empleado Novato",
        "puesto_ascenso": "Analista Junior",
        "salario_ronda": 4000.0,
        "color": "#0F294A",
        "icono": "💰",
        "tmar_base": 0.08,
        "tasas_posibles": [0.06, 0.08, 0.10, 0.12],
    },
    {
        "id": 2,
        "piso": 2,
        "tema": "Tema II (Parte 2)",
        "titulo": "Factores de Equivalencia y Anualidades",
        "subtitulo": "Factores F/P, P/F, F/A, P/A, A/F, A/P y rentas vencidas, anticipadas y diferidas.",
        "puesto_requerido": "Analista Junior",
        "puesto_ascenso": "Analista Financiero",
        "salario_ronda": 6000.0,
        "color": "#163A63",
        "icono": "📐",
        "tmar_base": 0.10,
        "tasas_posibles": [0.06, 0.08, 0.10, 0.12, 0.15],
    },
    {
        "id": 3,
        "piso": 3,
        "tema": "Temas III y IV",
        "titulo": "Capital, Tasas Efectivas, Costos y Utilidad",
        "subtitulo": "TMAR, tasas nominal/efectiva/continua, costos fijos/variables y punto de equilibrio.",
        "puesto_requerido": "Analista Financiero",
        "puesto_ascenso": "Consultor de Costos",
        "salario_ronda": 8500.0,
        "color": "#1D4ED8",
        "icono": "🏭",
        "tmar_base": 0.12,
        "tasas_posibles": [0.08, 0.10, 0.12, 0.15],
    },
    {
        "id": 4,
        "piso": 4,
        "tema": "Tema V (Parte 1)",
        "titulo": "Evaluación de Proyectos: VPN, VFN y VA",
        "subtitulo": "Valor Presente Neto, Valor Futuro Neto, Valor Anual y Recuperación de Capital.",
        "puesto_requerido": "Consultor de Costos",
        "puesto_ascenso": "Evaluador Senior",
        "salario_ronda": 11500.0,
        "color": "#1E40AF",
        "icono": "📊",
        "tmar_base": 0.12,
        "tasas_posibles": [0.10, 0.12, 0.15, 0.20],
    },
    {
        "id": 5,
        "piso": 5,
        "tema": "Tema V (Parte 2)",
        "titulo": "Rentabilidad y Liquidez: TIR, TER y PRI",
        "subtitulo": "Tasa Interna de Rendimiento, Tasa Externa (TIRM) y Periodo de Recuperación.",
        "puesto_requerido": "Evaluador Senior",
        "puesto_ascenso": "Director de Inversiones",
        "salario_ronda": 15000.0,
        "color": "#153E75",
        "icono": "📈",
        "tmar_base": 0.15,
        "tasas_posibles": [0.10, 0.12, 0.15, 0.18],
    },
    {
        "id": 6,
        "piso": 6,
        "tema": "Tema VI",
        "titulo": "Selección de Alternativas y Excel en IE",
        "subtitulo": "Vidas iguales y diferentes, análisis incremental, MCM y funciones financieras de Excel.",
        "puesto_requerido": "Director de Inversiones",
        "puesto_ascenso": "👑 Jefe de la Empresa (CEO)",
        "salario_ronda": 20000.0,
        "color": "#0B2545",
        "icono": "🏆",
        "tmar_base": 0.12,
        "tasas_posibles": [0.10, 0.12, 0.15],
    },
]


PASOS_TUTORIAL = [
    {
        "numero": 1,
        "icono": "🏢",
        "titulo": "Bienvenido a TechCorp Empire: Tu Carrera en la Firma",
        "subtitulo": "Historia y objetivo principal del juego",
        "cuerpo": (
            "Acabas de ser contratado como Empleado Novato en TechCorp Empire, una prestigiosa "
            "firma de economistas e ingenieros financieros.\n\n"
            "El edificio corporativo de la empresa tiene 6 pisos, y cada piso corresponde a un "
            "tema clave de Ingeniería Económica. Para demostrar tu valía deberás resolver los "
            "desafíos de cada departamento, empezar desde la planta baja y escalar piso por piso "
            "hasta llegar a la cima.\n\n"
            "Cuando completes los 6 pisos del edificio habrás demostrado dominio total de la firma "
            "y te convertirás en el Jefe de la Empresa (CEO)."
        ),
        "destacado_titulo": "🎯 TU RUTA DE ASCENSO CORPORATIVO",
        "destacado_texto": (
            "Piso 1 (Empleado Novato → Analista Junior)  •  Piso 2 (Analista Financiero)  •  "
            "Piso 3 (Consultor de Costos)  •  Piso 4 (Evaluador Senior)  •  "
            "Piso 5 (Director de Inversiones)  •  Piso 6 (👑 Jefe de la Empresa - CEO)"
        ),
    },
    {
        "numero": 2,
        "icono": "💵",
        "titulo": "Pisos, Rondas, Ascensos y Aumentos de Salario",
        "subtitulo": "Cómo progresas y cómo crecen tus ingresos en cada piso",
        "cuerpo": (
            "Cada piso del edificio consiste en un turno de 5 rondas mezcladas. Al superar las 5 "
            "rondas de un piso, recibes un ascenso oficial de puesto y desbloqueas el siguiente "
            "piso (tema) del edificio.\n\n"
            "Por cada ronda que aciertas dentro de un piso, la firma te paga tu salario por ronda "
            "además de capitalizar el dinero que ya tienes invertido. Y lo mejor: cada vez que subes "
            "de piso, obtienes un aumento importante de salario para las rondas del nuevo departamento."
        ),
        "destacado_titulo": "💼 ESCALA DE SALARIO POR RONDA ACERTADA",
        "destacado_texto": (
            "Piso 1: +$4,000/ronda   |   Piso 2: +$6,000/ronda   |   Piso 3: +$8,500/ronda\n"
            "Piso 4: +$11,500/ronda   |   Piso 5: +$15,000/ronda   |   Piso 6: +$20,000/ronda"
        ),
    },
    {
        "numero": 3,
        "icono": "📈",
        "titulo": "Capital Compuesto, 3 Intentos y Regla de Protección",
        "subtitulo": "Cómo funciona tu dinero en la barra superior y cuándo cambia",
        "cuerpo": (
            "Durante cada piso verás la barra superior ordenada en tres zonas:\n"
            "• Izquierda: Tu Capital actual, tu Salario por ronda y la TMAR vigente.\n"
            "• Centro: El Piso donde trabajas y la Ronda actual (1 a 5).\n"
            "• Derecha: Tus 3 Intentos disponibles (❤️❤️❤️) y tus herramientas.\n\n"
            "Cada acierto suma tu Salario del piso más el Interés Compuesto generado sobre tu capital "
            "a la TMAR. Cada error resta 1 intento y produce una pérdida compuesta; si cometes 3 "
            "errores o tu capital cae a $0.00 pierdes el piso."
        ),
        "destacado_titulo": "🛡️ REGLA DE PROTECCIÓN DEL CAPITAL",
        "destacado_texto": (
            "Tu capital oficial guardado SOLO cambia cuando TERMINAS el intento completo del piso "
            "(ya sea ganando las 5 rondas o perdiendo por 3 errores / bancarrota).\n"
            "Si decides salir al menú a mitad de un piso sin terminarlo, tu capital previo permanece intacto."
        ),
    },
    {
        "numero": 4,
        "icono": "📚",
        "titulo": "Dónde Encontrar la Teoría, Fórmulas y Calculadora",
        "subtitulo": "Tus herramientas oficiales dentro de la firma",
        "cuerpo": (
            "Antes de entrar a un piso puedes estudiar todo el contenido en el botón TEORÍA del "
            "menú principal. Allí encontrarás cuadros organizados y filtrables por cada piso con "
            "los conceptos clave, las fórmulas resaltadas en azul claro y las reglas de decisión.\n\n"
            "Además, mientras estás resolviendo un ejercicio en cualquier piso, cuentas con dos "
            "ayudas directas para no calcular a ciegas:"
        ),
        "destacado_titulo": "🧰 HERRAMIENTAS EN PANTALLA DURANTE LAS RONDAS",
        "destacado_texto": (
            "1. Botón '💡 Ver Fórmula': aparece en los ejercicios de cálculo para recordarte la ecuación exacta.\n"
            "2. Botón '🧮 Calculadora' (arriba a la derecha): evalúa expresiones (potencias, ln, exp) "
            "y calcula al instante los 6 factores de interés (F/P, P/F, F/A, P/A, A/F, A/P) para cualquier i% y N."
        ),
    },
    {
        "numero": 5,
        "icono": "🎯",
        "titulo": "Tips Clave para Dominar las 5 Rondas Mezcladas",
        "subtitulo": "Consejos prácticos antes de comenzar en el Piso 1",
        "cuerpo": (
            "Cada piso mezcla 4 formatos distintos de preguntas para que el reto sea real:\n"
            "• Cálculo Numérico: lee bien si piden '$', '%' o 'años'. Usa punto decimal (ej: 14886.40) "
            "y respeta el signo negativo si el VPN o flujo es pérdida. Hay tolerancia por redondeo de tablas.\n"
            "• Selección Única: elige la única respuesta correcta y verifica.\n"
            "• Selección Múltiple: debes marcar TODAS las casillas correctas; si falta una o sobra una, cuenta como error.\n"
            "• Verdadero o Falso: presta atención a detalles clave (interés simple vs. compuesto, anticipada vs. vencida)."
        ),
        "destacado_titulo": "🚀 ¡LISTO PARA TU PRIMER DÍA!",
        "destacado_texto": (
            "También puedes usar '🔄 Cambiar de Jugador' en el menú principal para competir con tus "
            "compañeros en las tablas de Mejores Aciertos y Máximo Capital Adquirido.\n"
            "Presiona el botón verde de abajo para completar el tutorial y entrar al edificio."
        ),
    },
]


TARJETAS_TEORIA = [
    # --- TEMA II (PARTE 1): VDT E INTERÉS ---
    {
        "categoria": "Piso 1 • Tema II: VDT e Interés",
        "nivel_id": 1,
        "titulo": "El Dinero y su Transformación en Capital",
        "color": "#0F294A",
        "concepto": (
            "El dinero es una unidad de valor dinámico que cumple tres funciones: "
            "medio de cambio (elimina el trueque), unidad de cuenta (mide precios y riqueza) "
            "y depósito de valor (transfiere poder adquisitivo al futuro, vulnerable a la inflación).\n"
            "El dinero por sí solo NO es capital: se convierte en capital cuando se invierte "
            "en actividades productivas o financieras con expectativa de generar un rendimiento."
        ),
        "formula": "Ganancia real si:  Tasa de interés ganada (i) > Tasa de inflación",
        "regla": "Un dólar hoy vale más que un dólar futuro por el interés o utilidad que puede generar (VDT).",
    },
    {
        "categoria": "Piso 1 • Tema II: VDT e Interés",
        "nivel_id": 1,
        "titulo": "Interés Pagado vs. Interés Ganado",
        "color": "#0F294A",
        "concepto": (
            "El interés es el costo de tener dinero disponible para su uso.\n"
            "• Interés pagado: cuando se pide prestado y se devuelve una cantidad mayor.\n"
            "• Interés ganado: cuando se ahorra, invierte o presta dinero y se recibe más.\n"
            "Notación IE: P (o Cᵢ) = capital inicial, F (o C_f) = cantidad futura, "
            "i = tasa efectiva por periodo, N = número de periodos, A = serie uniforme."
        ),
        "formula": "I = C_f − Cᵢ\ni(%) = (I / Cᵢ) × 100%\nC_f = Cᵢ · (1 + i)",
        "regla": "Desde el inversionista, i(%) se denomina Tasa de Rendimiento (TR) o RSI.",
    },
    {
        "categoria": "Piso 1 • Tema II: VDT e Interés",
        "nivel_id": 1,
        "titulo": "Interés Simple vs. Interés Compuesto",
        "color": "#0F294A",
        "concepto": (
            "• Interés Simple: el interés se calcula solo sobre el capital inicial P en cada periodo; "
            "los intereses generados no producen nuevos intereses.\n"
            "• Interés Compuesto: el interés de cada periodo se calcula sobre el capital inicial más "
            "los intereses acumulados anteriores (interés sobre interés). Es el estándar en Ingeniería Económica."
        ),
        "formula": "Simple:     I = (P · i) · N   |   F = P · (1 + i · N)\nCompuesto:  F = P · (1 + i)ᴺ",
        "regla": "Despejes en compuesto:  i = (F / P)^(1/N) − 1   |   N = ln(F / P) / ln(1 + i)",
    },
    {
        "categoria": "Piso 1 • Tema II: VDT e Interés",
        "nivel_id": 1,
        "titulo": "Equivalencia y Diagrama de Flujo de Efectivo",
        "color": "#0F294A",
        "concepto": (
            "Equivalencia económica significa que distintos planes de pago pueden tener el mismo valor "
            "en el tiempo bajo una tasa de interés i.\n"
            "En el diagrama de flujo de efectivo:\n"
            "• Línea horizontal = escala de tiempo (n = 0 es el presente).\n"
            "• Flechas hacia ARRIBA (+) = ingresos o entradas de efectivo (ventas, ahorros, valor de rescate).\n"
            "• Flechas hacia ABAJO (−) = egresos o salidas de efectivo (inversión, gastos, impuestos)."
        ),
        "formula": "Flujo de Efectivo Neto (FEN) = Ingresos − Egresos\nConvención de fin de periodo: los flujos ocurren al final de cada periodo.",
        "regla": "El diagrama siempre depende del punto de vista (inversionista/prestamista vs. prestatario).",
    },
    # --- TEMA II (PARTE 2): FACTORES Y ANUALIDADES ---
    {
        "categoria": "Piso 2 • Tema II: Factores y Anualidades",
        "nivel_id": 2,
        "titulo": "Factores de Pago Único (F/P y P/F)",
        "color": "#163A63",
        "concepto": (
            "Convierten una cantidad única entre el presente (P) y el futuro (F):\n"
            "• (F/P, i, N): Factor de cantidad compuesta (proceso de capitalización). Halla F dado P.\n"
            "• (P/F, i, N): Factor de valor presente (proceso de descuento). Halla P dado F."
        ),
        "formula": "F = P · (F/P, i, N) = P · (1 + i)ᴺ\nP = F · (P/F, i, N) = F · [1 / (1 + i)ᴺ] = F · (1 + i)⁻ᴺ",
        "regla": "Capitalizar lleva el dinero hacia el futuro (multiplica); descontar lo trae al presente (divide).",
    },
    {
        "categoria": "Piso 2 • Tema II: Factores y Anualidades",
        "nivel_id": 2,
        "titulo": "Factores de Serie Uniforme: F/A y P/A",
        "color": "#163A63",
        "concepto": (
            "Aplican a una anualidad o serie uniforme de pagos iguales A al final de cada periodo:\n"
            "• (F/A, i, N): Cantidad compuesta de serie uniforme (halla F dado A).\n"
            "• (P/A, i, N): Valor presente de serie uniforme (halla P dado A)."
        ),
        "formula": "F = A · [( (1 + i)ᴺ − 1 ) / i]\nP = A · [( (1 + i)ᴺ − 1 ) / ( i(1 + i)ᴺ )] = A · [(1 − (1 + i)⁻ᴺ) / i]",
        "regla": "P siempre queda ubicado un periodo ANTES del primer pago A; F coincide con el último pago A.",
    },
    {
        "categoria": "Piso 2 • Tema II: Factores y Anualidades",
        "nivel_id": 2,
        "titulo": "Factores Inversos: A/F y A/P",
        "color": "#163A63",
        "concepto": (
            "Permiten calcular la cuota uniforme A a partir de un valor futuro F o presente P:\n"
            "• (A/F, i, N): Factor de fondo de amortización (cuota periódica para acumular F).\n"
            "• (A/P, i, N): Factor de recuperación de capital o anualidad (cuota fija para liquidar P)."
        ),
        "formula": "A = F · [ i / ((1 + i)ᴺ − 1) ]\nA = P · [ (i(1 + i)ᴺ) / ((1 + i)ᴺ − 1) ]",
        "regla": "Notar la identidad fundamental:  (A/P, i, N) = (A/F, i, N) + i.",
    },
    {
        "categoria": "Piso 2 • Tema II: Factores y Anualidades",
        "nivel_id": 2,
        "titulo": "Clasificación de Rentas o Anualidades",
        "color": "#163A63",
        "concepto": (
            "Características: Uniformidad (A igual), Periodicidad (intervalos constantes), Finitud (N pagos) y Tasa constante (i).\n"
            "• Vencida (Ordinaria): pagos al FINAL de cada periodo (préstamos, bonos).\n"
            "• Anticipada: pagos al INICIO (t=0 hasta n−1), como arriendos o seguros.\n"
            "• Diferida: existe periodo de gracia de k periodos antes de iniciar los pagos.\n"
            "• Inmediata: inicia en el primer periodo sin espera."
        ),
        "formula": "Anticipada:  P_ant = P_ord · (1 + i)   |   F_ant = F_ord · (1 + i)\nDiferida:    P₀ = P_ord · (1 + i)⁻ᵏ    |   F_dif = F_ord (no cambia)",
        "regla": "Una renta anticipada siempre tiene mayor P y mayor F que una vencida equivalente.",
    },
    # --- TEMAS III Y IV: CAPITAL, TASAS Y COSTOS ---
    {
        "categoria": "Piso 3 • Temas III y IV: Capital y Costos",
        "nivel_id": 3,
        "titulo": "Costo de Capital, Costo de Oportunidad y TMAR",
        "color": "#1D4ED8",
        "concepto": (
            "• Costo del Capital: costo ponderado de financiar proyectos (deuda y capital propio).\n"
            "• Costo de Oportunidad: beneficio dejado de percibir al descartar la mejor alternativa siguiente.\n"
            "• TMAR (o TREMA): Tasa Mínima Aceptable de Rendimiento. Es el piso de rentabilidad "
            "que exige la dirección para aprobar un proyecto, debiendo superar la inflación + premio al riesgo."
        ),
        "formula": "TMAR = Tasa de Inflación + Premio al Riesgo + (Inflación × Riesgo)\nCriterio: Rendimiento real exige i > inflación",
        "regla": "Si un proyecto rinde igual a la inflación, el capital solo mantiene su poder adquisitivo, no crece.",
    },
    {
        "categoria": "Piso 3 • Temas III y IV: Capital y Costos",
        "nivel_id": 3,
        "titulo": "Tasas Nominales, Efectivas y Capitalización Continua",
        "color": "#1D4ED8",
        "concepto": (
            "• Tasa nominal (r): tasa anual expresada sin considerar la capitalización dentro del año (ej. 12% anual capitalizable mensualmente).\n"
            "• Frecuencia de capitalización (m): número de periodos de capitalización por año (m=12 mensual, m=4 trimestral, m=2 semestral).\n"
            "• Tasa efectiva anual (i_e): rendimiento real compuesto en un año.\n"
            "• Capitalización continua: cuando m → ∞."
        ),
        "formula": "Tasa por periodo:        i_p = r / m\nEfectiva discreta anual: i_e = (1 + r / m)ᵐ − 1\nEfectiva continua anual: i_e = eʳ − 1",
        "regla": "Cuando los periodos de pago y capitalización no coinciden, se debe hallar la tasa efectiva por periodo de pago.",
    },
    {
        "categoria": "Piso 3 • Temas III y IV: Capital y Costos",
        "nivel_id": 3,
        "titulo": "Costos Fijos, Variables, Punto de Equilibrio y Margen",
        "color": "#1D4ED8",
        "concepto": (
            "• Costos Fijos (CF): independientes del volumen producido (alquiler, nómina fija).\n"
            "• Costos Variables (CV_u): varían proporcionalmente con las unidades producidas Q.\n"
            "• Punto de Equilibrio (Q_PE): nivel de producción donde Ingresos = Costos Totales (Utilidad = 0).\n"
            "• Margen de contribución unitario: diferencia entre precio de venta y costo variable unitario."
        ),
        "formula": "CT = CF + CV_u · Q     |     IT = P_v · Q\nQ_PE = CF / (P_v − CV_u)\nMargen Bruto (%) = [(P_v − CV_u) / P_v] × 100%",
        "regla": "Si Q > Q_PE la empresa genera utilidades; si Q < Q_PE opera con pérdidas.",
    },
    # --- TEMA V (PARTE 1): VPN, VFN Y VA ---
    {
        "categoria": "Piso 4 • Tema V: Evaluación de Proyectos",
        "nivel_id": 4,
        "titulo": "Valor Presente Neto (VPN / VP)",
        "color": "#1E40AF",
        "concepto": (
            "Descuenta todos los flujos de efectivo netos (entradas y salidas) al momento presente (t = 0) "
            "utilizando la TMAR. Compara el VP de las entradas contra el VP de las salidas."
        ),
        "formula": "VPN = ∑ (n=0..N) Aₙ · (1 + i)⁻ⁿ\nVPN = −P + FEN(P/A, i, N) + S(P/F, i, N)",
        "regla": "VPN > 0 → Aceptar  |  VPN = 0 → Indiferente (rinde exacto la TMAR)  |  VPN < 0 → Rechazar.",
    },
    {
        "categoria": "Piso 4 • Tema V: Evaluación de Proyectos",
        "nivel_id": 4,
        "titulo": "Valor Futuro Neto (VFN / VF)",
        "color": "#1E40AF",
        "concepto": (
            "Lleva todos los flujos de entrada y salida al final del horizonte de planeación (t = N) "
            "a la TMAR. Es ideal para decidir si vender o conservar un activo y en proyectos que "
            "producen hasta el final del periodo de inversión."
        ),
        "formula": "VFN = ∑ (n=0..N) Aₙ · (1 + i)ᴺ⁻ⁿ\nEquivalencia: VFN = VPN · (F/P, i%, N) = VPN · (1 + i)ᴺ",
        "regla": "VFN ≥ 0 → Aceptar (se alcanza o supera la TMAR). Siempre produce la misma decisión que el VPN.",
    },
    {
        "categoria": "Piso 4 • Tema V: Evaluación de Proyectos",
        "nivel_id": 4,
        "titulo": "Valor Anual (VA) y Recuperación de Capital (RC)",
        "color": "#1E40AF",
        "concepto": (
            "Convierte todos los flujos de un proyecto en una serie anual uniforme equivalente a la TMAR.\n"
            "La Recuperación de Capital (RC) es el costo anual equivalente del capital invertido "
            "(cubre pérdida de valor del activo + interés sobre el capital invertido a la TREMA)."
        ),
        "formula": "RC(i%) = P(A/P, i, N) − S(A/F, i, N)\nVA(i%) = FEA − FSA − RC(i%)\nEquivalencia: VA = VP(A/P, i, N) = VF(A/F, i, N)",
        "regla": "VA ≥ 0 → Aceptar. Es la técnica más recomendable para comparar alternativas con vidas útiles diferentes.",
    },
    # --- TEMA V (PARTE 2): TIR, TER Y PRI ---
    {
        "categoria": "Piso 5 • Tema V: Rentabilidad y Liquidez",
        "nivel_id": 5,
        "titulo": "Tasa Interna de Rendimiento (TIR)",
        "color": "#153E75",
        "concepto": (
            "Es la tasa de interés de equilibrio i* que iguala a cero el VPN, el VFN y el VA del proyecto.\n"
            "Representa el interés ganado sobre el saldo no recuperado del proyecto de inversión, "
            "de modo que al concluir la vida útil el saldo pendiente llega exactamente a cero."
        ),
        "formula": "0 = ∑ (n=0..N) Aₙ · (1 + TIR)⁻ⁿ\nVPN(TIR) = VF(TIR) = VA(TIR) = 0",
        "regla": "TIR ≥ TMAR → Aceptar el proyecto  |  TIR < TMAR → Rechazar.",
    },
    {
        "categoria": "Piso 5 • Tema V: Rentabilidad y Liquidez",
        "nivel_id": 5,
        "titulo": "Tasa Externa de Rendimiento (TER o TIRM)",
        "color": "#153E75",
        "concepto": (
            "Resuelve dos deficiencias de la TIR: la suposición poco realista de reinvertir flujos "
            "intermedios a la propia TIR y la posibilidad de múltiples tasas internas.\n"
            "Utiliza una tasa de reinversión externa realista r (costo de capital o tasa de mercado)."
        ),
        "formula": "1) F_entradas = ∑ Ingresos_t · (1 + r)ᴺ⁻ᵗ  (o A(F/A, r, N))\n2) P · (1 + TER)ᴺ = F_entradas\n3) TER = (F_entradas / P)^(1/N) − 1",
        "regla": "TER ≥ TMAR → Aceptar. Generalmente es más conservadora y realista que la TIR.",
    },
    {
        "categoria": "Piso 5 • Tema V: Rentabilidad y Liquidez",
        "nivel_id": 5,
        "titulo": "Periodo de Recuperación de la Inversión (PRI)",
        "color": "#153E75",
        "concepto": (
            "Tiempo estimado n_p (en años) para que los flujos netos recuperen la inversión inicial P.\n"
            "• PRI Simple (i = 0%): NO considera el valor del dinero en el tiempo; mide liquidez/rapidez.\n"
            "• PRI Descontado (i > 0%): actualiza cada flujo con la TMAR; sí considera el VDT."
        ),
        "formula": "Simple:     n_p = P / FEN   (para FEN uniforme)\nDescontado: 0 = −P + FEN(P/A, i, n_p)\n            n_p = −ln(1 − P·i / FEN) / ln(1 + i)",
        "regla": "PRI ≤ Vida útil → Viable (preferir menor PRI). Útil para análisis de riesgo/liquidez en entornos volátiles.",
    },
    # --- TEMA VI: SELECCIÓN DE ALTERNATIVAS Y EXCEL ---
    {
        "categoria": "Piso 6 • Tema VI: Alternativas y Excel",
        "nivel_id": 6,
        "titulo": "Tipos de Alternativas de Inversión",
        "color": "#0B2545",
        "concepto": (
            "Al evaluar una canasta de proyectos A y B:\n"
            "• Independientes: ejecutar A no afecta a B → VAN(A y B) = VAN_A + VAN_B.\n"
            "• Complementarias: ejecutar uno mejora al otro → VAN(A y B) > VAN_A + VAN_B.\n"
            "• Parcialmente excluyentes: uno reduce rentabilidad del otro → VAN(A y B) < VAN_A + VAN_B.\n"
            "• Mutuamente excluyentes: elegir una descarta la otra. La primera opción siempre es 'No hacer nada'."
        ),
        "formula": "Indep: VAN(A,B) = VAN_A + VAN_B\nCompl: VAN(A,B) > VAN_A + VAN_B\nParc. Excl: VAN(A,B) < VAN_A + VAN_B",
        "regla": "Si ninguna alternativa mutuamente excluyente es rentable (VPN < 0), se elige 'No hacer nada'.",
    },
    {
        "categoria": "Piso 6 • Tema VI: Alternativas y Excel",
        "nivel_id": 6,
        "titulo": "Mutuamente Excluyentes: Vidas Iguales vs. Diferentes",
        "color": "#0B2545",
        "concepto": (
            "• Vidas útiles IGUALES: elegir mayor VPN y verificar con Análisis Incremental "
            "(VPN_(B−A) > 0 o TIR_(B−A) ≥ TMAR por interpolación lineal).\n"
            "• Vidas útiles DIFERENTES: deben compararse sobre igual servicio usando:\n"
            "  1) Método del Valor Anual (VA): elegir mayor VA directamente.\n"
            "  2) Método del VPN sobre el Mínimo Común Múltiplo (MCM) de las vidas."
        ),
        "formula": "Interpolación: i = i_men + [((P/A)_i − (P/A)_men) / ((P/A)_may − (P/A)_men)] × (i_may − i_men)\nVPN sobre MCM: VPN_MCM = VA · (P/A, i, MCM)",
        "regla": "Suposiciones MCM: 1) Servicio necesario por MCM años, 2) Repetición exacta, 3) Mismos flujos.",
    },
    {
        "categoria": "Piso 6 • Tema VI: Alternativas y Excel",
        "nivel_id": 6,
        "titulo": "Fórmulas de Excel para Ingeniería Económica",
        "color": "#0B2545",
        "concepto": (
            "Excel usa el criterio de doble perspectiva (egresos negativos, ingresos positivos):\n"
            "• =VA(tasa, nper, pago, vf, tipo) → Valor Presente (VP).\n"
            "• =VF(tasa, nper, pago, va, tipo) → Valor Futuro (VF).\n"
            "• =VNA(tasa, serie) → VPN de flujos futuros (el flujo t=0 se suma aparte).\n"
            "• =PAGO(tasa, nper, va, vf, tipo) → Serie periódica equivalente (A / VAE).\n"
            "• =TIR(valores, est) y =TIRM(valores, tasa_fin, tasa_reinv) → TIR y TER.\n"
            "• =NPER(tasa, pago, va, vf, tipo) y =TASA(nper, pago, va, vf) → Periodos y tasa."
        ),
        "formula": "tipo = 0 → pagos vencidos (fin de periodo, por defecto)\ntipo = 1 → pagos anticipados (inicio de periodo)",
        "regla": "En =VA, =VF y =PAGO, si la entrada (ej. VA) es negativa, la salida saldrá positiva (signos opuestos).",
    },
]
