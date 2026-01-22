
class Cliente:
    """
    Clase base que representa a un cliente general.
    """
    def __init__(self, dni, nombre, apellido, direccion, telefono, email):
        self._dni = dni
        self._nombre = nombre
        self._apellido = apellido
        self._direccion = direccion
        self._telefono = telefono
        self._email = email

    # Getters y Setters (Encapsulamiento)
    
    @property
    def dni(self):
        return self._dni
    
    @dni.setter
    def dni(self, value):
        self._dni = value

    @property
    def nombre(self):
        return self._nombre
    
    @nombre.setter
    def nombre(self, value):
        self._nombre = value

    @property
    def apellido(self):
        return self._apellido
    
    @apellido.setter
    def apellido(self, value):
        self._apellido = value

    @property
    def direccion(self):
        return self._direccion
    
    @direccion.setter
    def direccion(self, value):
        self._direccion = value

    @property
    def telefono(self):
        return self._telefono
    
    @telefono.setter
    def telefono(self, value):
        self._telefono = value

    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, value):
        self._email = value

    def mostrar_info(self):
        """Devuelve un string con la información del cliente."""
        return f"DNI: {self.dni}, Nombre: {self.nombre} {self.apellido}, Email: {self.email}"

    def __str__(self):
        return self.mostrar_info()
