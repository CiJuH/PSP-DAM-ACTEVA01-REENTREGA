from multiprocessing import Process
import time
import random

class Cliente(Process):
    def __init__(self, cola_pedidos, num_pedidos):
        super().__init__()
        self.cola_pedidos = cola_pedidos
        self.num_pedidos = num_pedidos

    def run(self):
        for i in range(1, self.num_pedidos + 1):
            pedido = f"Pedido-{i}"
            print(f"[Cliente] Generando {pedido}")
            self.cola_pedidos.put(pedido)
            time.sleep(random.uniform(0.5, 1.5))

        # Enviar señal de fin
        print("[Cliente] Todos los pedidos generados. Enviando señal de fin.")
        self.cola_pedidos.put(None)  # Señal de fin