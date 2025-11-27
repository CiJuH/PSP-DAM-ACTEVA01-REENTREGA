import java.io.File;

public class Gestor {

	public static void main(String[] args) throws Exception {
		
		// Carpeta donde Eclipse genera los .class
		File carpetaBin = new File("./bin").getAbsoluteFile();
		
		// Comando que conecta Cliente -> Cocinero -> Repartidor con Pipes
		String pipelineCompleto = "java -cp . Cliente | java -cp . Cocinero | java -cp . Repartidor";
		
		ProcessBuilder pb = new ProcessBuilder("cmd.exe", "/c", pipelineCompleto);
		
		// Directorio de trabajo
		pb.directory(carpetaBin);
		
		// Mezcla la salida de todos los procesos con la consola del gestor
		pb.inheritIO();
		
		// Ejecutar pipeline completo
		Process pipeline = pb.start();
		
		// Esperar a que termine todo
		pipeline.waitFor();
		System.out.println("Programa finalizado");

	}

}
