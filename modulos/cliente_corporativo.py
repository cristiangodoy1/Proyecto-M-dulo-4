from modulos.cliente import Cliente

class ClienteCorporativo(Cliente):
    def __init__(self, dni, nombre, apellido, direccion, telefono, email, empresa=None):
        super().__init__(dni, nombre, apellido, direccion, telefono, email)
        self.empresa = empresa

    def mostrar_info(self):
        base_info = super().mostrar_info()
        return f"[Corporativo] {base_info} - Empresa: {self.empresa}"

    def beneficio_exclusivo(self):
        return "Descuentos por volumen y facturación flexible."
