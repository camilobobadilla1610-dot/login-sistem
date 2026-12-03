class Usuario:
    """Representa un usuario y protege sus datos mediante atributos privados."""

    def _init_(self, correo: str, contrasenia: str):
        self.__correo = correo
        self.__contrasenia = contrasenia

    @property
    def correo(self) -> str:
        return self.__correo

    @correo.setter
    def correo(self, nuevo_correo: str) -> None:
        self.__correo = nuevo_correo

    @property
    def contrasenia(self) -> str:
        return self.__contrasenia

    @contrasenia.setter
    def contrasenia(self, nueva_contrasenia: str) -> None:
        self.__contrasenia = nueva_contrasenia

    def _str_(self) -> str:
        return f"Usuario: {self.__correo}"