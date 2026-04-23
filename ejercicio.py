import time

class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.conexiones = []

    def agregar_conexion(self, nodo):
        if nodo not in self.conexiones:
            self.conexiones.append(nodo)

    def eliminar_conexion(self, nodo):
        if nodo in self.conexiones:
            self.conexiones.remove(nodo)

    def enviar_mensaje(self, mensaje):
        print(f"{self.nombre} envía: {mensaje}")
        for conexion in self.conexiones:
            conexion.recibir_mensaje(mensaje)

    def recibir_mensaje(self, mensaje):
        print(f"{self.nombre} recibe: {mensaje}")


servidor = Nodo("Servidor")
cliente1 = Nodo("Cliente 1")
cliente2 = Nodo("Cliente 2")
cliente3 = Nodo("Cliente 3")

servidor.agregar_conexion(cliente1)
servidor.agregar_conexion(cliente2)
servidor.agregar_conexion(cliente3)

cliente1.agregar_conexion(servidor)
cliente2.agregar_conexion(servidor)
cliente3.agregar_conexion(servidor)

print("=== Comunicación inicial ===")
servidor.enviar_mensaje("Hola clientes!")

time.sleep(10)
print("\nSimulando desconexión y reconexión dinámica...\n")

servidor.eliminar_conexion(cliente2)
cliente2.eliminar_conexion(servidor)

print("=== Después de desconectar Cliente 2 ===")
servidor.enviar_mensaje("¿Quién sigue conectado?")

time.sleep(10)

servidor.agregar_conexion(cliente2)
cliente2.agregar_conexion(servidor)

print("\n=== Después de reconectar Cliente 2 ===")
servidor.enviar_mensaje("¡Hola de nuevo a todos!")