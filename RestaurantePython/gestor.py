from multiprocessing import Queue
from cliente import Cliente
from cocinero import Cocinero
from repartidor import Repartidor



class Gestor:
    def __init__(self, num_pedidos=5):
        self.cola_pedidos = Queue()
        self.cola_listos = Queue()
        self.num_pedidos = num_pedidos

        self.cliente = Cliente(self.cola_pedidos, num_pedidos)
        self.cocinero = Cocinero(self.cola_pedidos, self.cola_listos)
        self.repartidor = Repartidor(self.cola_listos)

    def iniciar(self):
        print("[Gestor] Restaurante abierto.\n")
        self.cliente.start()
        self.cocinero.start()
        self.repartidor.start()

        self.cliente.join()
        self.cocinero.join()
        self.repartidor.join()
        print("\n[Gestor] Restaurante cerrado.")


if __name__ == "__main__":
    gestor = Gestor(num_pedidos=5)
    gestor.iniciar()