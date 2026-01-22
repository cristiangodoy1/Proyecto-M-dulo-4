from modulos.gestor_clientes import GestorClientes
from modulos.cliente_regular import ClienteRegular
from modulos.cliente_premium import ClientePremium
from modulos.cliente_corporativo import ClienteCorporativo

def menu():
    print("\n--- GESTOR INTELIGENTE DE CLIENTES (GIC) ---")
    print("1. Agregar Cliente")
    print("2. Listar Clientes")
    print("3. Buscar y Mostrar Cliente")
    print("4. Eliminar Cliente")
    print("5. Exportar a CSV")
    print("6. Importar de CSV")
    print("7. Generar Reporte TXT")
    print("8. Salir")

def main():
    gestor = GestorClientes()
    
    while True:
        menu()
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            tipo = input("Tipo de cliente (1: Regular, 2: Premium, 3: Corporativo): ")
            dni = input("DNI: ")
            nombre = input("Nombre: ")
            apellido = input("Apellido: ")
            direccion = input("Dirección: ")
            telefono = input("Teléfono: ")
            email = input("Email: ")
            
            if tipo == '1':
                try:
                    desc_input = input("Descuento (ej: 0.1 para 10%): ")
                    descuento = float(desc_input) if desc_input else 0.0
                    cliente = ClienteRegular(dni, nombre, apellido, direccion, telefono, email, descuento)
                    gestor.agregar_cliente(cliente)
                except ValueError:
                    print("Error: El descuento debe ser un número.")
            elif tipo == '2':
                gestor_personal = input("Nombre del gestor personal: ")
                cliente = ClientePremium(dni, nombre, apellido, direccion, telefono, email, gestor_personal)
                gestor.agregar_cliente(cliente)
            elif tipo == '3':
                empresa = input("Nombre de la empresa: ")
                cliente = ClienteCorporativo(dni, nombre, apellido, direccion, telefono, email, empresa)
                gestor.agregar_cliente(cliente)
            else:
                print("Tipo de cliente no válido.")

        elif opcion == '2':
            print("\n--- Listado de Clientes ---")
            gestor.listar_clientes()

        elif opcion == '3':
            dni = input("Ingrese el DNI del cliente a buscar: ")
            cliente = gestor.buscar_cliente(dni)
            if cliente:
                print("\nCliente encontrado:")
                print(cliente.mostrar_info())
                # Mostrar beneficio exclusivo usando polimorfismo (si lo implementamos asi)
                # O simplemente llamando al método
                print(f"Beneficio: {cliente.beneficio_exclusivo()}")
            else:
                print("Cliente no encontrado.")

        elif opcion == '4':
            dni = input("Ingrese el DNI del cliente a eliminar: ")
            gestor.eliminar_cliente(dni)

        elif opcion == '5':
            nombre = input("Nombre del archivo (enter para default 'data/clientes.csv'): ")
            if not nombre:
                gestor.exportar_csv()
            else:
                # Asegurar que esté en data/ si no pone ruta completa, para orden
                if not nombre.startswith("data/") and not "/" in nombre and not "\\" in nombre:
                    nombre = f"data/{nombre}"
                gestor.exportar_csv(nombre)

        elif opcion == '6':
            nombre = input("Nombre del archivo (enter para default 'data/clientes.csv'): ")
            if not nombre:
                gestor.importar_csv()
            else:
                if not nombre.startswith("data/") and not "/" in nombre and not "\\" in nombre:
                    nombre = f"data/{nombre}"
                gestor.importar_csv(nombre)

        elif opcion == '7':
            gestor.generar_reporte_txt()

        elif opcion == '8':
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    main()
