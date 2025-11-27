from multiprocessing import Process
import time
import random

class Cocinero(Process):
    def __init__(self, cola_pedidos, cola_listos):
        super().__init__()
        self.cola_pedidos = cola_pedidos
        self.cola_listos = cola_listos

    def run(self):
        while True:
            pedido = self.cola_pedidos.get()
            if pedido is None:
                print("[Cocinero] Señal de fin recibida. Cerrando cocina.")
                self.cola_listos.put(None)  # Pasar señal de fin al repartidor
                break
            print(f"[Cocinero] Preparando {pedido}...")
            time.sleep(random.uniform(1.0, 3.0))
            print(f"[Cocinero] {pedido} listo.")
            self.cola_listos.put(pedido)