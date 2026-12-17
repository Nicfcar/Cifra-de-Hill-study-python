from funcoes import cifrar_mensagem

print("=== EXPERIMENTO 2: PADRÕES QUE VAZAM ===")

chave_valida = [
    [3, 3],
    [2, 5],
]

mensagem = "OLAOLAOLA"
cifrado, teve_padding = cifrar_mensagem(mensagem, chave_valida)

mensagem_ajustada = mensagem + "X" if teve_padding else mensagem
print(f"Mensagem original : {mensagem}")
print(f"Com padding       : {mensagem_ajustada}")
print(f"Mensagem cifrada  : {cifrado}\n")

# Separando em blocos de 2 letras para visualizar a repetição
pares_originais = [mensagem_ajustada[i : i + 2] for i in range(0, len(mensagem_ajustada), 2)]
pares_cifrados = [cifrado[i : i + 2] for i in range(0, len(cifrado), 2)]

print(f"Blocos originais  : {pares_originais}")
print(f"Blocos cifrados   : {pares_cifrados}")