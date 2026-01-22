from modulos.cliente import Cliente

class ClienteRegular(Cliente):
    def __init__(self, dni, nombre, apellido, direccion, telefono, email, descuento=0.0):
        super().__init__(dni, nombre, apellido, direccion, telefono, email)
        self.descuento = descuento

    def mostrar_info(self):
        base_info = super().mostrar_info()
        return f"[Regular] {base_info} - Descuento: {self.descuento*100}%"

    def beneficio_exclusivo(self):
        return "Acceso a promociones básicas."
