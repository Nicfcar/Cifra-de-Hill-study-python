import math
import unicodedata

# --- Constantes de Domínio ---
TAMANHO_ALFABETO = 26
CODIGO_LETRA_A = ord("A")  # Código ASCII da letra 'A' (65) usado como base 0
LETRA_PADDING = "X"        # Letra usada para completar pares caso o texto tenha tamanho ímpar
CODIGO_PADDING = ord(LETRA_PADDING) - CODIGO_LETRA_A  # Índice numérico do 'X' (23)

# --- Tipos Semânticos ---
# Apelidos de tipo (Type Aliases) para deixar claro o que cada função espera e retorna
Matriz2x2 = list[list[int]]
ParDeCodigos = tuple[int, int]


# --- 1. Tratamento e Conversão de Texto ---

def normalizar_texto(texto_bruto: str) -> str:
    """Remove acentos, espaços e símbolos, mantendo apenas letras A-Z em maiúsculas."""
    
    # Decompõe caracteres acentuados em letra base + acento separado (ex: 'Á' -> 'A' + '´')
    texto_decomposto = unicodedata.normalize("NFD", texto_bruto)
    
    # Filtra e descarta os caracteres que são apenas marcas de acentuação (categoria 'Mn')
    letras_sem_acento = (
        caractere
        for caractere in texto_decomposto
        if unicodedata.category(caractere) != "Mn"
    )
    
    # Converte para maiúscula e mantém apenas letras do alfabeto inglês (A-Z)
    return "".join(
        caractere.upper()
        for caractere in letras_sem_acento
        if caractere.isascii() and caractere.isalpha()
    )


def texto_para_codigos(texto_limpo: str) -> list[int]:
    """Converte letras (A-Z) em seus respectivos índices numéricos (0-25)."""

    # Subtrai o código ASCII de 'A' para mapear: A=0, B=1, ..., Z=25
    return [ord(letra) - CODIGO_LETRA_A for letra in texto_limpo]


def codigos_para_texto(codigos: list[int]) -> str:
    """Converte índices numéricos (0-25) de volta para letras (A-Z)."""

    # Soma o código ASCII de 'A' de volta para recuperar o caractere original
    return "".join(chr(codigo + CODIGO_LETRA_A) for codigo in codigos)


def agrupar_em_pares(codigos: list[int]) -> tuple[list[ParDeCodigos], bool]:
    """
    Agrupa uma lista de códigos em pares. Se a quantidade for ímpar,
    completa o último par com o código de preenchimento ('X').
    """

    # Cria uma cópia para não modificar a lista original fora da função
    lista_ajustada = list(codigos)
    precisou_padding = len(lista_ajustada) % 2 != 0

    # Como a matriz chave é 2x2, precisamos processar letras em blocos de 2
    if precisou_padding:
        lista_ajustada.append(CODIGO_PADDING)

    # Percorre a lista de 2 em 2 criando tuplas (par_1, par_2)
    pares = [
        (lista_ajustada[i], lista_ajustada[i + 1])
        for i in range(0, len(lista_ajustada), 2)
    ]
    return pares, precisou_padding


# --- 2. Matemática Matricial (Cifra de Hill) ---

def calcular_determinante_modular(matriz: Matriz2x2) -> int:
    """Calcula o determinante de uma matriz 2x2 em módulo 26."""
    a, b = matriz[0]
    c, d = matriz[1]
    # Fórmula padrão do determinante 2x2 (ad - bc) ajustada ao tamanho do alfabeto
    return (a * d - b * c) % TAMANHO_ALFABETO


def eh_chave_invertivel(chave: Matriz2x2) -> bool:
    """Verifica se a matriz chave possui inversa modular (determinante coprimo com 26)."""
    
    determinante = calcular_determinante_modular(chave)

    # Na aritmética modular, uma matriz só tem inversa se o MDC(det, 26) for igual a 1
    return math.gcd(determinante, TAMANHO_ALFABETO) == 1


def encontrar_inverso_modular(numero: int) -> int:
    """Encontra x tal que (numero * x) % 26 == 1."""
    numero_mod = numero % TAMANHO_ALFABETO
    # Testa todos os valores possíveis de 1 a 25 até achar o inverso multiplicativo
    for candidato in range(1, TAMANHO_ALFABETO):
        if (numero_mod * candidato) % TAMANHO_ALFABETO == 1:
            return candidato
    raise ValueError(f"O número {numero_mod} não possui inverso em módulo {TAMANHO_ALFABETO}.")


def calcular_matriz_inversa(chave: Matriz2x2) -> Matriz2x2:
    """Calcula a matriz inversa módulo 26 necessária para decifrar."""
    if not eh_chave_invertivel(chave):
        raise ValueError("Chave inválida: a matriz não é invertível em módulo 26.")

    determinante = calcular_determinante_modular(chave)
    inverso_det = encontrar_inverso_modular(determinante)
    a, b = chave[0]
    c, d = chave[1]

    # Aplica a fórmula da inversa 2x2: (1/det) * [[d, -b], [-c, a]] em módulo 26
    return [
        [(d * inverso_det) % TAMANHO_ALFABETO, (-b * inverso_det) % TAMANHO_ALFABETO],
        [(-c * inverso_det) % TAMANHO_ALFABETO, (a * inverso_det) % TAMANHO_ALFABETO],
    ]


def multiplicar_matrizes_mod26(matriz_a: Matriz2x2, matriz_b: Matriz2x2) -> Matriz2x2:
    """Multiplica duas matrizes 2x2 aplicando módulo 26 em cada elemento."""
    return [
        [
            (matriz_a[0][0] * matriz_b[0][0] + matriz_a[0][1] * matriz_b[1][0]) % TAMANHO_ALFABETO,
            (matriz_a[0][0] * matriz_b[0][1] + matriz_a[0][1] * matriz_b[1][1]) % TAMANHO_ALFABETO,
        ],
        [
            (matriz_a[1][0] * matriz_b[0][0] + matriz_a[1][1] * matriz_b[1][0]) % TAMANHO_ALFABETO,
            (matriz_a[1][0] * matriz_b[0][1] + matriz_a[1][1] * matriz_b[1][1]) % TAMANHO_ALFABETO,
        ],
    ]


def validar_inversa(chave: Matriz2x2, inversa: Matriz2x2) -> bool:
    """Confirma se chave * inversa resulta na matriz identidade."""
    identidade_esperada = [[1, 0], [0, 1]]
    return multiplicar_matrizes_mod26(chave, inversa) == identidade_esperada


def transformar_par(par: ParDeCodigos, matriz: Matriz2x2) -> ParDeCodigos:
    """Multiplica um vetor coluna (x, y) por uma matriz 2x2 em módulo 26."""
    x, y = par
    # Produto matricial: [novo_x, novo_y]^T = Matriz * [x, y]^T (mod 26)
    novo_x = (matriz[0][0] * x + matriz[0][1] * y) % TAMANHO_ALFABETO
    novo_y = (matriz[1][0] * x + matriz[1][1] * y) % TAMANHO_ALFABETO
    return (novo_x, novo_y)


# --- 3. Fluxos Principais (Cifrar e Decifrar) ---

def _processar_texto_com_matriz(texto: str, matriz: Matriz2x2) -> tuple[str, bool]:
    """Pipeline interno compartilhado entre cifragem e decifragem."""

    texto_limpo = normalizar_texto(texto)
    codigos = texto_para_codigos(texto_limpo)
    pares, houve_padding = agrupar_em_pares(codigos)

    codigos_transformados: list[int] = []
    for par in pares:
        x_novo, y_novo = transformar_par(par, matriz)

        # Adiciona os dois números transformados de volta em uma lista única (plana)
        codigos_transformados.extend([x_novo, y_novo])

    return codigos_para_texto(codigos_transformados), houve_padding


def cifrar_mensagem(mensagem_original: str, chave: Matriz2x2) -> tuple[str, bool]:
    """Cifra uma mensagem usando a matriz chave e indica se houve preenchimento."""
    if not eh_chave_invertivel(chave):
        raise ValueError("Chave inválida: o determinante não tem inverso módulo 26.")

    return _processar_texto_com_matriz(mensagem_original, chave)


def decifrar_mensagem(
    mensagem_cifrada: str, chave: Matriz2x2, remover_padding: bool) -> str:
    """Decifra uma mensagem usando a inversa da chave e remove o 'X' extra, se aplicável."""

    # Para decifrar, executamos exatamente o mesmo processo, mas usando a matriz inversa
    matriz_inversa = calcular_matriz_inversa(chave)
    texto_decifrado, _ = _processar_texto_com_matriz(mensagem_cifrada, matriz_inversa)

    # Se o usuário informar que houve preenchimento ('X') na cifragem, remove o último caractere
    if remover_padding and texto_decifrado.endswith(LETRA_PADDING):
        return texto_decifrado[:-1]

    return texto_decifrado


# --- 4. Interface de Linha de Comando (CLI) ---

def solicitar_matriz_chave() -> Matriz2x2:
    """Solicita ao usuário os 4 valores inteiros da matriz 2x2."""
    print("\nDigite os 4 números inteiros da matriz chave (2x2):")
    a = int(input("  Linha 1, Coluna 1 (a): "))
    b = int(input("  Linha 1, Coluna 2 (b): "))
    c = int(input("  Linha 2, Coluna 1 (c): "))
    d = int(input("  Linha 2, Coluna 2 (d): "))
    return [[a, b], [c, d]]


def exibir_diagnostico_chave_invalida(chave: Matriz2x2) -> None:
    """Explica matematicamente por que a matriz informada não pode ser usada."""
    a, b = chave[0]
    c, d = chave[1]
    det_bruto = a * d - b * c
    det_mod = det_bruto % TAMANHO_ALFABETO
    mdc = math.gcd(det_mod, TAMANHO_ALFABETO)

    print("\n[ERRO] Chave inválida!")
    print(f"  Determinante: ({a}*{d}) - ({b}*{c}) = {det_bruto} -> {det_mod} (mod {TAMANHO_ALFABETO})")

    # Detalha o motivo exato da falha na validação algébrica
    if det_mod == 0:
        print(f"  Motivo: O determinante é 0 em mod {TAMANHO_ALFABETO}, logo a matriz não tem inversa.")
    else:
        print(f"  Motivo: mdc({det_mod}, {TAMANHO_ALFABETO}) = {mdc} (precisa ser 1 para ter inverso modular).")


def executar_menu() -> None:
    """Loop principal da aplicação no terminal."""
    while True:
        print("\n=== CIFRA DE HILL (2x2) ===")
        print("1 - Cifrar mensagem")
        print("2 - Decifrar mensagem")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            print("Encerrando...")
            break

        if opcao not in ("1", "2"):
            print("Opção inválida. Tente novamente.")
            continue

        # Lê e valida a chave antes de pedir o texto
        chave = solicitar_matriz_chave()
        if not eh_chave_invertivel(chave):
            exibir_diagnostico_chave_invalida(chave)
            continue

        if opcao == "1":
            mensagem = input("\nDigite a mensagem para cifrar: ")
            cifrada, teve_padding = cifrar_mensagem(mensagem, chave)
            print(f"\nMensagem cifrada : {cifrada}")
            print(f"Teve enchimento  : {'Sim' if teve_padding else 'Não'}")

        elif opcao == "2":
            cifrada = input("\nDigite a mensagem cifrada: ")
            resposta = input(f"A mensagem original teve enchimento de '{LETRA_PADDING}'? (s/n): ").strip().lower()
            remover_padding = resposta == "s"

            # Exibe a inversa calculada e prova que chave * inversa == identidade
            inversa = calcular_matriz_inversa(chave)
            print(f"Matriz inversa   : {inversa} (Identidade validada: {validar_inversa(chave, inversa)})")

            decifrada = decifrar_mensagem(cifrada, chave, remover_padding)
            print(f"Mensagem original: {decifrada}")


# Garante que o menu só seja executado se o arquivo for rodado diretamente (não ao ser importado)
if __name__ == "__main__":
    executar_menu()