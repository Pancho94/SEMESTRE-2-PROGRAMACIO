# Programa: Clase Automóvil
# Nombre: Antonio Francisco Pozo Zambrano


class Automovil:
    def __init__(self, marca, modelo, color):
        # Atributos
        self.marca = marca
        self.modelo = modelo
        self.color = color

    # Método 1: mostrar los datos del automóvil
    def mostrar_datos(self):
        print(f"Marca: {self.marca} | Modelo: {self.modelo} | Color: {self.color}")

    # Método 2: encender el automóvil
    def encender(self):
        print(f"El {self.marca} {self.modelo} está encendido.")


# Creación de objetos
auto1 = Automovil("Toyota", "Corolla", "rojo")
auto2 = Automovil("Chevrolet", "Spark", "blanco")

# Uso de los objetos
auto1.mostrar_datos()
auto1.encender()

auto2.mostrar_datos()
auto2.encender()
