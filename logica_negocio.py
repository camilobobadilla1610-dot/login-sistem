import csv
import re
from pathlib import Path

from usuarios import Usuario


class LogicaNegocio:
    """Contiene las validaciones y la consulta de credenciales."""

    PATRON_CORREO = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"

    def __init__(self, ruta_csv: str = "usuarios.csv"):
        self.ruta_csv = Path(ruta_csv)
        self._inicializar_archivo_pruebas()

    def _inicializar_archivo_pruebas(self) -> None:
        """Crea el CSV con encabezados y un usuario de prueba si no existe."""
        if not self.ruta_csv.exists():
            with self.ruta_csv.open("w", newline="", encoding="utf-8") as archivo:
                escritor = csv.writer(archivo)
                escritor.writerow(["correo", "contrasenia"])
                escritor.writerow(["demo@correo.com", "Python123"])

    def validar_formato_correo(self, correo: str) -> bool:
        return bool(re.match(self.PATRON_CORREO, correo.strip()))

    def validar_seguridad_contrasenia(self, contrasenia: str) -> bool:
        # Regla básica para este ejercicio: mínimo 8 caracteres.
        return len(contrasenia) >= 8

    def verificar_credenciales(self, usuario_ingresado: Usuario) -> bool:
        """Busca las credenciales en el archivo CSV usando un gestor de contexto."""
        try:
            with self.ruta_csv.open("r", newline="", encoding="utf-8") as archivo:
                lector = csv.DictReader(archivo)
                for fila in lector:
                    correo_guardado = fila.get("correo", "").strip()
                    contrasenia_guardada = fila.get("contrasenia", "")
                    if (
                        correo_guardado == usuario_ingresado.correo.strip()
                        and contrasenia_guardada == usuario_ingresado.contrasenia
                    ):
                        return True
        except (OSError, csv.Error):
            return False

        return False