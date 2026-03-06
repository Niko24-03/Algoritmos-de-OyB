
import javax.swing.JOptionPane;

public class CompletarPalabras {

    public static void main(String[] args) {

        String[] diccionario = {
            "Facultad", "Facil", "Factura", "Fachada", "Fallo", "Familia", "Fantasia",
            "Sistema", "Sistemas", "Sismo", "Simbolo", "Simulacion", "Silla", "Silencio",
            "Cumple", "Cumplea?os", "Cumplir", "Cumbre", "Cultura", "Culpa",
            "A?os", "Aniversario"
        };

        StringBuilder fraseFinal = new StringBuilder();
        boolean continuar = true;

        while (continuar) {

            String entrada = JOptionPane.showInputDialog(
                    "Ingrese una palabra o parte de ella:"
            );

            if (entrada == null || entrada.isEmpty()) {
                break;
            }

            StringBuilder sugerencias = new StringBuilder("Sugerencias:\n");
            int contador = 1;

            for (String palabra : diccionario) {
                if (palabra.toLowerCase().startsWith(entrada.toLowerCase())) {
                    sugerencias.append(contador)
                               .append(". ")
                               .append(palabra)
                               .append("\n");
                    contador++;
                }
            }

            String seleccion;

            if (contador == 1) {
                seleccion = entrada;
            } else {
                seleccion = JOptionPane.showInputDialog(
                        sugerencias +
                        "\nEscriba el n?mero de la palabra o escriba la palabra completa:"
                );

                try {
                    int opcion = Integer.parseInt(seleccion);
                    contador = 1;
                    for (String palabra : diccionario) {
                        if (palabra.toLowerCase().startsWith(entrada.toLowerCase())) {
                            if (contador == opcion) {
                                seleccion = palabra;
                                break;
                            }
                            contador++;
                        }
                    }
                } catch (NumberFormatException e) {
                    // El usuario escribi? la palabra completa
                }
            }

            fraseFinal.append(seleccion).append(" ");

            int resp = JOptionPane.showConfirmDialog(
                    null,
                    "?Desea ingresar otra palabra?",
                    "Continuar",
                    JOptionPane.YES_NO_OPTION
            );

            if (resp != JOptionPane.YES_OPTION) {
                continuar = false;
            }
        }

        JOptionPane.showMessageDialog(
                null,
                "Frase final:\n" + fraseFinal.toString()
        );
    }
}


