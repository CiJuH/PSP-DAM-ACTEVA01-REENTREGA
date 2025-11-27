import java.io.PrintWriter;

public class Cliente {

	

	public static void main(String[] args) throws Exception {
	
		int totalPedidos = (int)(5 + (long)(Math.random() * 11));	// número de pedidos que se generarán (entre 5 y 15)
		long pausaEntrePedidos = (int)(50 + (long)(Math.random() * 551));	// milisegundos entre pedido y pedido (entre 50 y 600)
		
		// PrintWriter conectado a la salida standar (stdout)
		// Esto es lo que lee el siguiente proceso del pipeline
		try (PrintWriter salida = new PrintWriter(System.out, true)) {		// como está true, hace flush automáticamente
			
			for (int i = 1; i <= totalPedidos; i++) {
				String pedido = "Pedido-" + i;
				
				//Enviamos el pedido al siguiente proceso
				salida.println(pedido);
				
				//Lo notificamos por stderr para que se vea en consola
				System.err.println("[Cliente] Generando " + pedido);
				Thread.sleep(pausaEntrePedidos);
				
			}
			
			// Cuando ya no hay más pedidos, enviamos la señal de fin
			salida.println("FIN");
			System.err.println("[Cliente] Señal de FIN");
			
		}

	}
	
}
