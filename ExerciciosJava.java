import java.util.ArrayList;
import java.util.Locale;
import java.util.Scanner;

public class ExerciciosJava {
    public static double calcularMedia(double[] notas) {
        if (notas == null || notas.length == 0) {
            return 0.0;
        }
        double soma = 0.0;
        for (int i = 0; i < notas.length; i++) {
            soma += notas[i];
        }
        return soma / notas.length;
    }

    public static String removerPrimeiraOcorrencia(ArrayList<String> nomes, String alvo) {
        if (nomes != null && alvo != null && nomes.contains(alvo)) {
            nomes.remove(alvo);
            return "Nome removido";
        }
        return "Nome não encontrado";
    }

    public static String parOuImparTernario(int numero) {
        return (numero % 2 == 0) ? "Par" : "Ímpar";
    }

    public static String converterMoedaSwitch(double reais, int opcao) {
        if (reais < 0) {
            return "Valor inválido";
        }
        double taxa;
        String moeda;
        switch (opcao) {
            case 1: taxa = 5.4082; moeda = "USD"; break;
            case 2: taxa = 5.4548; moeda = "EUR"; break;
            case 3: taxa = 6.4125; moeda = "GBP"; break;
            case 4: taxa = 0.03905; moeda = "JPY"; break;
            case 5: taxa = 5.5402; moeda = "CHF"; break;
            case 6: taxa = 4.1514; moeda = "CAD"; break;
            case 7: taxa = 3.6732; moeda = "AUD"; break;
            default: return "Opção inválida";
        }
        return String.format(Locale.forLanguageTag("pt-BR"), "%s %.2f", moeda, reais / taxa);
    }

    public static void main(String[] args) {
        Locale.setDefault(Locale.forLanguageTag("pt-BR"));
        Scanner entrada = new Scanner(System.in);

        double[] notas = {8.0, 6.0, 7.0, 9.0, 10.0};
        for (int i = 0; i < notas.length; i++) {
            System.out.printf("Nota %d: %.2f%n", i + 1, notas[i]);
        }
        System.out.printf("Média da turma: %.2f%n", calcularMedia(notas));

        ArrayList<String> nomes = new ArrayList<>();
        nomes.add("Ana");
        nomes.add("Bruno");
        nomes.add("Carla");
        nomes.add("Diego");
        nomes.add("Eva");
        System.out.println("Lista inicial: " + nomes);
        System.out.println(removerPrimeiraOcorrencia(nomes, "Carla"));
        System.out.println("Lista final: " + nomes);
        System.out.println("Conversão: " + converterMoedaSwitch(540.82, 1));

        entrada.close();
    }
}