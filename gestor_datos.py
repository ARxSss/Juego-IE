import json
import os
from datetime import datetime

ARCHIVO_DATOS = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "datos_jugadores.json"
)
CAPITAL_INICIAL = 50000.0
TOTAL_NIVELES = 6


class GestorDatos:
    """Gestiona perfiles de jugadores, progreso por niveles y tablas de récords."""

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
                    # Asegurar compatibilidad de campos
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

    def registrar_respuesta(self, correcta, nuevo_capital, aciertos_sesion=0):
        perfil = self.obtener_jugador_actual()
        perfil["ejercicios_respondidos"] += 1
        if correcta:
            perfil["aciertos_totales"] += 1
        if aciertos_sesion > perfil["mejor_racha_aciertos"]:
            perfil["mejor_racha_aciertos"] = aciertos_sesion
        perfil["capital_actual"] = round(max(0.0, nuevo_capital), 2)
        if perfil["capital_actual"] > perfil["max_capital"]:
            perfil["max_capital"] = perfil["capital_actual"]
        perfil["ultima_sesion"] = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.guardar()

    def completar_nivel(self, nivel_id, capital_final, aciertos_nivel):
        perfil = self.obtener_jugador_actual()
        perfil["capital_actual"] = round(max(0.0, capital_final), 2)
        if perfil["capital_actual"] > perfil["max_capital"]:
            perfil["max_capital"] = perfil["capital_actual"]
        if nivel_id not in perfil["niveles_completados"]:
            perfil["niveles_completados"].append(nivel_id)
            perfil["niveles_completados"].sort()
        if nivel_id >= perfil["nivel_desbloqueado"] and nivel_id < TOTAL_NIVELES:
            perfil["nivel_desbloqueado"] = nivel_id + 1
        perfil["partidas_jugadas"] += 1
        if aciertos_nivel > perfil["mejor_racha_aciertos"]:
            perfil["mejor_racha_aciertos"] = aciertos_nivel
        perfil["ultima_sesion"] = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.guardar()

    def actualizar_capital(self, nuevo_capital):
        perfil = self.obtener_jugador_actual()
        perfil["capital_actual"] = round(max(0.0, nuevo_capital), 2)
        if perfil["capital_actual"] > perfil["max_capital"]:
            perfil["max_capital"] = perfil["capital_actual"]
        self.guardar()

    def reiniciar_campana_jugador(self):
        """Reinicia capital actual y progreso de niveles, conservando los récords históricos."""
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
