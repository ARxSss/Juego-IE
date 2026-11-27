import json
import os
from datetime import datetime

from datos_teoria import PUESTOS_CARRERA

ARCHIVO_DATOS = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "datos_jugadores.json"
)
CAPITAL_INICIAL = 50000.0
TOTAL_NIVELES = 6


class GestorDatos:
    """Gestiona perfiles de jugadores, tutorial obligatorio, progreso por pisos y tablas de récords."""

    def __init__(self, ruta_archivo=ARCHIVO_DATOS):
        self.ruta_archivo = ruta_archivo
        self.datos = {
            "jugador_actual": "Jugador 1",
            "jugadores": {},
        }
        self.cargar()
        if not self.datos["jugadores"]:
            self.crear_jugador("Jugador 1")
        elif self.datos["jugador_actual"] not in self.datos["jugadores"]:
            self.datos["jugador_actual"] = next(iter(self.datos["jugadores"]))
            self.guardar()

    def cargar(self):
        if os.path.exists(self.ruta_archivo):
            try:
                with open(self.ruta_archivo, "r", encoding="utf-8") as f:
                    cargado = json.load(f)
                if isinstance(cargado, dict) and "jugadores" in cargado:
                    self.datos = cargado
                    for nombre, perfil in self.datos["jugadores"].items():
                        self._normalizar_perfil(perfil, nombre)
            except (json.JSONDecodeError, OSError):
                pass

    def _normalizar_perfil(self, perfil, nombre):
        perfil.setdefault("nombre", nombre)
        perfil.setdefault("capital_actual", CAPITAL_INICIAL)
        perfil.setdefault("max_capital", CAPITAL_INICIAL)
        perfil.setdefault("aciertos_totales", 0)
        perfil.setdefault("mejor_racha_aciertos", 0)
        perfil.setdefault("ejercicios_respondidos", 0)
        perfil.setdefault("nivel_desbloqueado", 1)
        perfil.setdefault("niveles_completados", [])
        perfil.setdefault("partidas_jugadas", 0)
        perfil.setdefault("tutorial_completado", False)
        perfil.setdefault("ultima_sesion", datetime.now().strftime("%Y-%m-%d %H:%M"))

    def guardar(self):
        try:
            with open(self.ruta_archivo, "w", encoding="utf-8") as f:
                json.dump(self.datos, f, indent=2, ensure_ascii=False)
        except OSError:
            pass

    def crear_jugador(self, nombre):
        nombre = nombre.strip()
        if not nombre:
            return False, "El nombre del jugador no puede estar vacío."
        if nombre in self.datos["jugadores"]:
            return False, f"Ya existe un jugador llamado '{nombre}'."

        self.datos["jugadores"][nombre] = {
            "nombre": nombre,
            "capital_actual": CAPITAL_INICIAL,
            "max_capital": CAPITAL_INICIAL,
            "aciertos_totales": 0,
            "mejor_racha_aciertos": 0,
            "ejercicios_respondidos": 0,
            "nivel_desbloqueado": 1,
            "niveles_completados": [],
            "partidas_jugadas": 0,
            "tutorial_completado": False,
            "ultima_sesion": datetime.now().strftime("%Y-%m-%d %H:%M"),
        }
        self.datos["jugador_actual"] = nombre
        self.guardar()
        return True, f"Jugador '{nombre}' creado y seleccionado."

    def seleccionar_jugador(self, nombre):
        if nombre in self.datos["jugadores"]:
            self.datos["jugador_actual"] = nombre
            self.datos["jugadores"][nombre]["ultima_sesion"] = datetime.now().strftime(
                "%Y-%m-%d %H:%M"
            )
            self.guardar()
            return True
        return False

    def eliminar_jugador(self, nombre):
        if len(self.datos["jugadores"]) <= 1:
            return False, "Debe existir al menos un jugador registrado."
        if nombre in self.datos["jugadores"]:
            del self.datos["jugadores"][nombre]
            if self.datos["jugador_actual"] == nombre:
                self.datos["jugador_actual"] = next(iter(self.datos["jugadores"]))
            self.guardar()
            return True, f"Jugador '{nombre}' eliminado."
        return False, "Jugador no encontrado."

    def listar_jugadores(self):
        return list(self.datos["jugadores"].keys())

    def obtener_jugador_actual(self):
        nombre = self.datos["jugador_actual"]
        perfil = self.datos["jugadores"][nombre]
        self._normalizar_perfil(perfil, nombre)
        return perfil

    def obtener_puesto_actual(self, perfil=None):
        if perfil is None:
            perfil = self.obtener_jugador_actual()
        completados = len(perfil.get("niveles_completados", []))
        idx = min(completados, len(PUESTOS_CARRERA) - 1)
        return PUESTOS_CARRERA[idx]

    def completar_tutorial(self):
        perfil = self.obtener_jugador_actual()
        perfil["tutorial_completado"] = True
        perfil["ultima_sesion"] = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.guardar()

    def finalizar_intento_nivel(
        self, nivel_id, capital_final, aciertos_nivel, respondidas_nivel, completado
    ):
        """
        Guarda el resultado de un intento SOLO cuando el jugador termina el piso
        (ya sea completando las 5 rondas o perdiendo por 3 errores / bancarrota).
        Si el jugador abandona a mitad, este método no se invoca y el capital previo queda intacto.
        """
        perfil = self.obtener_jugador_actual()
        perfil["ejercicios_respondidos"] += respondidas_nivel
        perfil["aciertos_totales"] += aciertos_nivel
        perfil["partidas_jugadas"] += 1
        perfil["capital_actual"] = round(max(0.0, capital_final), 2)
        if perfil["capital_actual"] > perfil["max_capital"]:
            perfil["max_capital"] = perfil["capital_actual"]
        if aciertos_nivel > perfil["mejor_racha_aciertos"]:
            perfil["mejor_racha_aciertos"] = aciertos_nivel

        if completado:
            if nivel_id not in perfil["niveles_completados"]:
                perfil["niveles_completados"].append(nivel_id)
                perfil["niveles_completados"].sort()
            if nivel_id >= perfil["nivel_desbloqueado"] and nivel_id < TOTAL_NIVELES:
                perfil["nivel_desbloqueado"] = nivel_id + 1

        perfil["ultima_sesion"] = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.guardar()

    def actualizar_capital(self, nuevo_capital):
        perfil = self.obtener_jugador_actual()
        perfil["capital_actual"] = round(max(0.0, nuevo_capital), 2)
        if perfil["capital_actual"] > perfil["max_capital"]:
            perfil["max_capital"] = perfil["capital_actual"]
        self.guardar()

    def reiniciar_campana_jugador(self):
        """Reinicia capital actual y ascenso de pisos, conservando tutorial y récords históricos."""
        perfil = self.obtener_jugador_actual()
        perfil["capital_actual"] = CAPITAL_INICIAL
        perfil["nivel_desbloqueado"] = 1
        perfil["niveles_completados"] = []
        perfil["ultima_sesion"] = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.guardar()

    def top_aciertos(self, limite=10):
        jugadores = list(self.datos["jugadores"].values())
        jugadores.sort(
            key=lambda p: (
                p.get("aciertos_totales", 0),
                p.get("mejor_racha_aciertos", 0),
                p.get("max_capital", 0),
            ),
            reverse=True,
        )
        return jugadores[:limite]

    def top_capital(self, limite=10):
        jugadores = list(self.datos["jugadores"].values())
        jugadores.sort(
            key=lambda p: (
                p.get("max_capital", 0.0),
                p.get("aciertos_totales", 0),
            ),
            reverse=True,
        )
        return jugadores[:limite]
