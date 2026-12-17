from funcoes import (
    TAMANHO_ALFABETO,
    calcular_determinante_modular,
    codigos_para_texto,
    eh_chave_invertivel,
    texto_para_codigos,
    transformar_par,
)

print("=== EXPERIMENTO 1: CHAVE INVÁLIDA E ESPAÇO NULO ===")

chave_invalida = [
    [2, 0],
    [0, 1],
]

det = calcular_determinante_modular(chave_invalida)
print(f"Chave testada: {chave_invalida} | Determinante (mod 26): {det}")
print(f"É invertível? {eh_chave_invertivel(chave_invalida)}\n")

# 1. Procurando blocos não nulos que viram (0, 0) — o espaço nulo em mod 26
print("Blocos que viram (0, 0) ('AA'):")
for x in range(TAMANHO_ALFABETO):
    for y in range(TAMANHO_ALFABETO):
        if transformar_par((x, y), chave_invalida) == (0, 0):
            letras = codigos_para_texto([x, y])
            print(f"  Par ({x}, {y}) ['{letras}'] -> (0, 0) ['AA']")

# 2. Exemplo prático de colisão: duas palavras diferentes virando o mesmo cifrado
par_1 = (texto_para_codigos("BA")[0], texto_para_codigos("BA")[1])  # (1, 0)
par_2 = (texto_para_codigos("OA")[0], texto_para_codigos("OA")[1])  # (14, 0)

cifrado_1 = codigos_para_texto(list(transformar_par(par_1, chave_invalida)))
cifrado_2 = codigos_para_texto(list(transformar_par(par_2, chave_invalida)))

print("\nExemplo de colisão:")
print(f"  'BA' {par_1} -> cifrado: '{cifrado_1}'")
print(f"  'OA' {par_2} -> cifrado: '{cifrado_2}'")