from funcoes import (
    LETRA_PADDING,
    calcular_determinante_modular,
    calcular_matriz_inversa,
    cifrar_mensagem,
    decifrar_mensagem,
    eh_chave_invertivel,
    exibir_diagnostico_chave_invalida,
    normalizar_texto,
    solicitar_matriz_chave,
    validar_inversa,
)

print("=== EXEMPLO PERSONALIZADO: CIFRA DE HILL (2x2) ===")

# 1. Loop para o usuário escolher uma matriz chave válida
while True:
    chave = solicitar_matriz_chave()
    if eh_chave_invertivel(chave):
        break
    # Se a matriz não tiver inversa em mod 26, explica o motivo e pede novamente
    exibir_diagnostico_chave_invalida(chave)

# 2. Usuário escolhe a palavra ou frase
palavra_original = input("\nDigite a palavra ou frase que deseja cifrar: ")
texto_limpo = normalizar_texto(palavra_original)

# 3. Cifragem
mensagem_cifrada, teve_padding = cifrar_mensagem(palavra_original, chave)

# 4. Cálculo da matriz inversa e decifragem para demonstrar o ciclo completo
matriz_inversa = calcular_matriz_inversa(chave)
inversa_ok = validar_inversa(chave, matriz_inversa)
mensagem_decifrada = decifrar_mensagem(mensagem_cifrada, chave, teve_padding)

# 5. Exibição detalhada dos resultados
print("\n" + "=" * 50)
print("RESULTADO DO PROCESSAMENTO")
print("=" * 50)
print(f"Chave escolhida       : {chave} (det mod 26 = {calcular_determinante_modular(chave)})")
print(f"Matriz inversa        : {matriz_inversa} (Identidade válida: {inversa_ok})")
print("-" * 50)
print(f"Entrada original      : {palavra_original}")
print(f"Texto normalizado     : {texto_limpo}")
print(f"Precisou de '{LETRA_PADDING}'?      : {'Sim' if teve_padding else 'Não'}")
print(f"Texto CIFRADO         : {mensagem_cifrada}")
print(f"Texto DECIFRADO       : {mensagem_decifrada}")
print("=" * 50)