from modulos.cliente import Cliente

class ClientePremium(Cliente):
    def __init__(self, dni, nombre, apellido, direccion, telefono, email, gestor_personal=None):
        super().__init__(dni, nombre, apellido, direccion, telefono, email)
        self.gestor_personal = gestor_personal

    def mostrar_info(self):
        base_info = super().mostrar_info()
        return f"[Premium] {base_info} - Gestor: {self.gestor_personal or 'Asignando...'}"

    def beneficio_exclusivo(self):
        return "Acceso a sala VIP y atención 24/7."
