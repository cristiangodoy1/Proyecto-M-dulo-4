import csv
import logging
import re
from modulos.cliente_regular import ClienteRegular
from modulos.cliente_premium import ClientePremium
from modulos.cliente_corporativo import ClienteCorporativo

# Configuración básica de logging
logging.basicConfig(
    filename='logs/app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class GestorClientes:
    def __init__(self):
        self.clientes = []

    def validar_email(self, email):
        """Valida que el email tenga un formato correcto simple."""
        patron = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not re.match(patron, email):
            raise ValueError("El email no tiene un formato válido.")
        return True

    def validar_telefono(self, telefono):
        """Valida que el teléfono contenga solo números y tenga longitud razonable."""
        if not telefono.isdigit() or len(telefono) < 7:
            raise ValueError("El teléfono debe contener solo números y tener al menos 7 dígitos.")
        return True

    def agregar_cliente(self, cliente):
        try:
            # Validaciones antes de agregar
            self.validar_email(cliente.email)
            self.validar_telefono(cliente.telefono)
            
            # Verificar duplicados por DNI
            for c in self.clientes:
                if c.dni == cliente.dni:
                    raise ValueError(f"Ya existe un cliente con el DNI {cliente.dni}")

            self.clientes.append(cliente)
            print("Cliente agregado exitosamente.")
            logging.info(f"Cliente agregado: {cliente.dni}")
        except ValueError as e:
            print(f"Error al agregar cliente: {e}")
            logging.error(f"Error al agregar cliente: {e}")
        except Exception as e:
            print(f"Error inesperado: {e}")
            logging.error(f"Error inesperado: {e}")

    def eliminar_cliente(self, dni):
        for cliente in self.clientes:
            if cliente.dni == dni:
                self.clientes.remove(cliente)
                print("Cliente eliminado.")
                logging.info(f"Cliente eliminado: {dni}")
                return
        print("Cliente no encontrado.")
        logging.warning(f"Intento de eliminar cliente no existente: {dni}")

    def buscar_cliente(self, dni):
        for cliente in self.clientes:
            if cliente.dni == dni:
                return cliente
        return None

    def listar_clientes(self):
        if not self.clientes:
            print("No hay clientes registrados.")
        for cliente in self.clientes:
            print(cliente.mostrar_info())

    def exportar_csv(self, nombre_archivo='data/clientes.csv'):
        try:
            with open(nombre_archivo, 'w', newline='', encoding='utf-8') as archivo:
                writer = csv.writer(archivo)
                writer.writerow(["Tipo", "DNI", "Nombre", "Apellido", "Direccion", "Telefono", "Email", "Extra"])
                for c in self.clientes:
                    tipo = type(c).__name__
                    extra = ""
                    if isinstance(c, ClienteRegular):
                        extra = c.descuento
                    elif isinstance(c, ClientePremium):
                        extra = c.gestor_personal
                    elif isinstance(c, ClienteCorporativo):
                        extra = c.empresa
                    
                    writer.writerow([tipo, c.dni, c.nombre, c.apellido, c.direccion, c.telefono, c.email, extra])
            print(f"Datos exportados a {nombre_archivo}")
            logging.info(f"Exportación a CSV exitosa: {nombre_archivo}")
        except Exception as e:
            print(f"Error al exportar: {e}")
            logging.error(f"Error al exportar CSV: {e}")

    def importar_csv(self, nombre_archivo='data/clientes.csv'):
        try:
            with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
                reader = csv.reader(archivo)
                next(reader) # Saltar cabecera
                self.clientes = [] # Limpiar lista actual o ¿acumular? Limpiamos para importar limpio
                for fila in reader:
                    tipo, dni, nombre, apellido, direccion, telefono, email, extra = fila
                    if tipo == 'ClienteRegular':
                        c = ClienteRegular(dni, nombre, apellido, direccion, telefono, email, float(extra))
                    elif tipo == 'ClientePremium':
                        c = ClientePremium(dni, nombre, apellido, direccion, telefono, email, extra)
                    elif tipo == 'ClienteCorporativo':
                        c = ClienteCorporativo(dni, nombre, apellido, direccion, telefono, email, extra)
                    else:
                        continue # Tipo desconocido
                    self.clientes.append(c)
            print("Datos importados correctamente.")
            logging.info(f"Importación de CSV exitosa: {nombre_archivo}")
        except FileNotFoundError:
            print("El archivo no existe.")
            logging.warning("Intento de importar archivo inexistente.")
        except Exception as e:
            print(f"Error al importar: {e}")
            logging.error(f"Error al importar CSV: {e}")

    def generar_reporte_txt(self, nombre_archivo='data/reporte.txt'):
        try:
            with open(nombre_archivo, 'w', encoding='utf-8') as archivo:
                archivo.write("Reporte de Clientes\n")
                archivo.write("===================\n\n")
                if not self.clientes:
                    archivo.write("No hay clientes registrados.\n")
                for c in self.clientes:
                    archivo.write(f"{c.mostrar_info()}\n")
            print(f"Reporte generado en {nombre_archivo}")
            logging.info(f"Reporte TXT generado: {nombre_archivo}")
        except Exception as e:
            print(f"Error al generar reporte: {e}")
            logging.error(f"Error al generar reporte TXT: {e}")
