def ler_altura(indice):
    while True:
        s = input(f"Pessoa {indice} - altura em metros (ex: 1.75): ").strip()
        s = s.replace(',', '.')
        try:
            h = float(s)
            if h <= 0:
                print("Altura deve ser maior que zero. Tente novamente.")
                continue
            return h
        except ValueError:
            print("Entrada inválida. Digite um número como 1.70")


def ler_genero(indice):
    while True:
        s = input(f"Pessoa {indice} - gênero (M/F ou Masculino/Feminino): ").strip().lower()
        if not s:
            print("Entrada vazia. Tente 'M' ou 'F'.")
            continue
        if s[0] == 'm':
            return 'M'
        if s[0] == 'f':
            return 'F'
        print("Gênero inválido. Use 'M' para Masculino ou 'F' para Feminino.")


def main():
    N = 15
    alturas = []
    generos = []

    for i in range(1, N+1):
        h = ler_altura(i)
        g = ler_genero(i)
        alturas.append(h)
        generos.append(g)

    maior = max(alturas)
    menor = min(alturas)

    alturas_masculinas = [h for h, g in zip(alturas, generos) if g == 'M']
    if alturas_masculinas:
        media_masculina = sum(alturas_masculinas) / len(alturas_masculinas)
    else:
        media_masculina = None

    contador_feminino = sum(1 for g in generos if g == 'F')

    print('\nResultados:')
    print(f'Maior altura: {maior:.2f} m')
    print(f'Menor altura: {menor:.2f} m')
    if media_masculina is not None:
        print(f'Média de altura (Masculino): {media_masculina:.2f} m')
    else:
        print('Não houve pessoas do gênero Masculino para calcular média.')
    print(f'Número de pessoas do gênero Feminino: {contador_feminino}')


if __name__ == '__main__':
    main()

