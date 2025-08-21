import os


class Cliente:
    def __init__(self, cedula, nombre, saldo):
        self.cedula = cedula
        self.nombre = nombre
        self.saldo = float(saldo)  

    def __str__(self):
        
        return f"{self.cedula},{self.nombre},{self.saldo}"


archivocli = "banco.txt"

#
if not os.path.exists(archivocli):
    with open(archivocli, "w") as f:
        pass

#
def ingresar_cliente():
    print("\n--- Registrar Cliente ---")
    cedula = input("Cédula: ")
    nombre = input("Nombre: ")

    
    while True:
        try:
            saldo = float(input("Saldo: "))
            break
        except ValueError:
            print("Error el saldo debe ser un nummero")

    cliente = Cliente(cedula, nombre, saldo)

    
    with open(archivocli, "a") as f:
        f.write(str(cliente) + "\n")

    print(" Cliente guardado con éxito.\n")

def buscar_cliente():
    print("\n--- Buscar Cliente ---")
    nmbbuscado = input("Ingrese el nombre a buscar: ")
    encontrado = False

    with open(archivocli, "r") as f:
        for linea in f:
            datos = linea.strip().split(",")
            if len(datos) == 3:
                nombre = datos[1]
                saldo = datos[2]
                if nombre.lower() == nmbbuscado.lower():
                    print(f" Cliente encontrado: {nombre} | Saldo: {saldo}")
                    encontrado = True
                    break

    if not encontrado:
        print(f" No se encontró ningún cliente llamado: {nmbbuscado}")

def clientes_mayores_50():
    print("\n--- Clientes con saldo mayor a 50 ---")
    alguno = False

    with open(archivocli, "r") as f:
        for linea in f:
            datos = linea.strip().split(",")
            if len(datos) == 3:
                nombre = datos[1]
                saldo = float(datos[2])
                if saldo > 50:
                    print(f"Nombre: {nombre} | Saldo: {saldo}")
                    alguno = True

    if not alguno:
        print("No hay clientes con más de 50 en saldo.")

def ordenar_por_saldo():
    print("\n--- Clientes ordenados por saldo ---")
    lclientes = []

    with open(archivocli, "r") as f:
        for linea in f:
            datos = linea.strip().split(",")
            if len(datos) == 3:
                lclientes.append(Cliente(datos[0], datos[1], datos[2]))

    
    lclientes.sort(key=lambda c: c.saldo)

    for c in lclientes:
        print(f"{c.nombre} | Saldo: {c.saldo}")



def menu():
    salir = False
    while not salir:
        print("\n========= MENU DEL BANCO =========")
        print("1. Ingresar un cliente")
        print("2. Buscar cliente por nombre")
        print("3. Mostrar clientes con saldo > 50")
        print("4. Ordenar clientes por saldo ascendente")
        print("5. Salir")
        print("==============================")

        opcion = input("Elija una opción: ")

        if opcion == "1":
            ingresar_cliente()
        elif opcion == "2":
            buscar_cliente()
        elif opcion == "3":
            clientes_mayores_50()
        elif opcion == "4":
            ordenar_por_saldo()
        elif opcion == "5":
            salir = True
            print(" Gracias por elegirnos")
        else:
            print("Opción inválida  intete otra vez")


if __name__ == "__main__":
    menu()





