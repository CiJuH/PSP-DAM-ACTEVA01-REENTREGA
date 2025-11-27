import java.io.BufferedReader;
import java.io.InputStreamReader;

public class Repartidor {

	public static void main(String[] args) throws Exception {
		
		// BufferedReader para leer los pedidos listos del Cocinero
		try (BufferedReader entrada = new BufferedReader(new InputStreamReader(System.in))) {
			// Ya no nos hace falta el writer
			
			String pedidoListo;
			
			while ((pedidoListo = entrada.readLine()) != null) {
				
				if (pedidoListo.equals("FIN")) {
					System.err.println("[Repartidor] FIN recibido -> terminado");
					break;
				}
				
				// Simulamos el tiempo de entrega: entre 400 y 800 ms
				Thread.sleep(400 + (long)(Math.random() * 300));
				
				// Mostramos en pantalla que el pedido ha sido entregado
				System.err.println("[Repartidor] " + pedidoListo + " entregado");
			}
			
		}

	}

}
