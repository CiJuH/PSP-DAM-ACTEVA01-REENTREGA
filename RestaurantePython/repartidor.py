from multiprocessing import Process
import time
import random

class Repartidor(Process):
    def __init__(self, cola_listos):
        super().__init__()
        self.cola_listos = cola_listos

    def run(self):
        while True:
            pedido = self.cola_listos.get()
            if pedido is None:
                print("[Repartidor] Señal de fin recibida. Cerrando entregas.")
                break
            print(f"[Repartidor] Entregando {pedido}...")
            time.sleep(random.uniform(1.0, 2.0))
            print(f"[Repartidor] {pedido} entregado.")