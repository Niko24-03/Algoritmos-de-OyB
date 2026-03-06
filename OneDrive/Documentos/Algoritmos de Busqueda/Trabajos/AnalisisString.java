import javax.swing.JOptionPane;
public class AnalisisString {

	    public static void main(String[] args) {

	        String texto;
	        int opcion;

	        texto = JOptionPane.showInputDialog("Ingrese un texto:");

	        do {
	            opcion = Integer.parseInt(
	                    JOptionPane.showInputDialog(
	                            "===== MENÚ =====\n"
	                            + "1. Longitud del texto\n"
	                            + "2. Número de vocales\n"
	                            + "3. Número de consonantes\n"
	                            + "4. Número de dígitos\n"
	                            + "5. Número de espacios\n"
	                            + "6. Número de caracteres especiales\n"
	                            + "7. Número de palabras\n"
	                            + "8. Convertir a MAYÚSCULAS\n"
	                            + "9. Convertir a minúsculas\n"
	                            + "10. Palabras que inician con vocal\n"
	                            + "11. Invertir texto\n"
	                            + "12. Salir\n"
	                            + "Elige una opción:"
	                    )
	            );

	            int letras = 0, vocales = 0, consonantes = 0;
	            int digitos = 0, espacios = 0, especiales = 0;
	            int palabras = 0, palabrasConVocal = 0;

	            for (int i = 0; i < texto.length(); i++) {
	                char c = texto.charAt(i);

	                if (Character.isLetter(c)) {
	                    letras++;
	                    if ("AEIOUaeiouÁÉÍÓÚáéíóú".indexOf(c) != -1) {
	                        vocales++;
	                    } else {
	                        consonantes++;
	                    }
	                } else if (Character.isDigit(c)) {
	                    digitos++;
	                } else if (c == ' ') {
	                    espacios++;
	                } else {
	                    especiales++;
	                }
	            }

	            if (!texto.trim().isEmpty()) {
	                palabras = texto.trim().split("\\s+").length;
	            }

	            String[] arreglo = texto.trim().split("\\s+");
	            for (String p : arreglo) {
	                if (!p.isEmpty()) {
	                    char ini = p.charAt(0);
	                    if ("AEIOUaeiouÁÉÍÓÚáéíóú".indexOf(ini) != -1) {
	                        palabrasConVocal++;
	                    }
	                }
	            }

	            switch (opcion) {
	                case 1:
	                    JOptionPane.showMessageDialog(null, "Longitud: " + texto.length());
	                    break;

	                case 2:
	                    JOptionPane.showMessageDialog(null, "Vocales: " + vocales);
	                    break;

	                case 3:
	                    JOptionPane.showMessageDialog(null, "Consonantes: " + consonantes);
	                    break;

	                case 4:
	                    JOptionPane.showMessageDialog(null, "Dígitos: " + digitos);
	                    break;

	                case 5:
	                    JOptionPane.showMessageDialog(null, "Espacios: " + espacios);
	                    break;

	                case 6:
	                    JOptionPane.showMessageDialog(null, "Caracteres especiales: " + especiales);
	                    break;

	                case 7:
	                    JOptionPane.showMessageDialog(null, "Palabras: " + palabras);
	                    break;

	                case 8:
	                    JOptionPane.showMessageDialog(null, texto.toUpperCase());
	                    break;

	                case 9:
	                    JOptionPane.showMessageDialog(null, texto.toLowerCase());
	                    break;

	                case 10:
	                    JOptionPane.showMessageDialog(null, "Palabras que inician con vocal: " + palabrasConVocal);
	                    break;

	                case 11:
	                    String invertido = "";
	                    for (int i = texto.length() - 1; i >= 0; i--) {
	                        invertido += texto.charAt(i);
	                    }
	                    JOptionPane.showMessageDialog(null, "Texto invertido: " + invertido);
	                    break;

	                case 12:
	                    JOptionPane.showMessageDialog(null, "Saliendo...");
	                    break;

	                default:
	                    JOptionPane.showMessageDialog(null, "Opción inválida");
	            }

	        } while (opcion != 12);
	    }
	}
