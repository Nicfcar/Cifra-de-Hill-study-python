from funcoes import TAMANHO_ALFABETO, eh_chave_invertivel

print("=== EXPERIMENTO 4: QUANTAS CHAVES VÁLIDAS EXISTEM? ===")

total_matrizes = TAMANHO_ALFABETO ** 4
chaves_validas = 0

# 4 laços aninhados testando todas as combinações de (a, b, c, d) de 0 a 25
for a in range(TAMANHO_ALFABETO):
    for b in range(TAMANHO_ALFABETO):
        for c in range(TAMANHO_ALFABETO):
            for d in range(TAMANHO_ALFABETO):
                if eh_chave_invertivel([[a, b], [c, d]]):
                    chaves_validas += 1

porcentagem = (chaves_validas / total_matrizes) * 100

print(f"Total de matrizes 2x2 possíveis (26^4) : {total_matrizes:,}")
print(f"Total de chaves válidas                : {chaves_validas:,}")
print(f"Proporção de chaves válidas            : {porcentagem:.2f}%")