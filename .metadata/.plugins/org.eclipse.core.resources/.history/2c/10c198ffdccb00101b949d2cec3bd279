import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.PrintWriter;

public class Cocinero {

	public static void main(String[] args) throws Exception {
		
		// Creamos un BufferedReader para leer el stdin (el flujo que envía Cliente)
		try (BufferedReader entrada = new BufferedReader(new InputStreamReader(System.in));
				PrintWriter salida = new PrintWriter(System.out, true)) {	// Para enviar al siguiente proceso
			
			String pedido;
			
			while ((pedido = entrada.readLine()) != null) {		// Leemos línea a línea
				
				if (pedido.equals("FIN")) { // Señal de fin
					salida.println("FIN"); // Propagamos FIN al siguiente proceso
					System.err.println("[Cocinero] FIN recibido -> FIN enviado");
					break;
				}
				
				// Simulamos la preparación
				System.err.println("[Cocinero] Preparando: " + pedido);
				Thread.sleep(100 + (long)(Math.random() * 701)); // Entre 100 y 800 ms
				
				// Enviamos el pedido listo al siguiente proceso (Repartidor)
				salida.println(pedido + " (listo)");
				System.err.println("[Cocinero] " + pedido + " listo");
			}
		}

	}

}
