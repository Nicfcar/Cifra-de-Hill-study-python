# Cifra de Hill 2×2 em Python

Implementação didática da **cifra de Hill**, um sistema clássico de criptografia baseado em álgebra linear, feita para a disciplina de Álgebra Linear (tema: criptografia e operações matriciais).

Todas as contas centrais (multiplicação matriz × vetor, determinante, inversa modular e matriz inversa) foram escritas à mão, sem `numpy` e sem bibliotecas de criptografia, para deixar a matemática visível no código.

> ⚠️ **Aviso de segurança:** a cifra de Hill serve para **estudo**. Ela é linear e vulnerável a ataques simples (veja o Experimento 3). **Não use este projeto para proteger informações reais.**

---

## A ideia

1. Cada letra vira um número: `A = 0, B = 1, ..., Z = 25`.
2. O texto é cortado em blocos de 2 letras, e cada bloco vira um **vetor** $p$ de tamanho 2×1.
3. A **chave** é uma matriz quadrada $K$ de tamanho 2×2.
4. Cifrar é multiplicar a chave pelo vetor, mantendo o resultado dentro do alfabeto com o módulo 26:

$$c = K\,p \pmod{26}$$

Se o texto tem um número ímpar de letras, o último bloco é completado com a letra `X`.

### Exemplo na mão: `HI` → `TC`

Com a chave

$$K = \begin{pmatrix} 3 & 3 \\ 2 & 5 \end{pmatrix}$$

`H = 7` e `I = 8`, então $p = (7, 8)^T$:

$$K\,p = \begin{pmatrix} 3\cdot 7 + 3\cdot 8 \\ 2\cdot 7 + 5\cdot 8 \end{pmatrix} = \begin{pmatrix} 45 \\ 54 \end{pmatrix} \equiv \begin{pmatrix} 19 \\ 2 \end{pmatrix} \pmod{26}$$

`19 = T` e `2 = C`, então `HI` vira `TC`.

---

## Decifrando: a inversa modular

Para desfazer a multiplicação, é preciso da matriz inversa de $K$. Na fórmula da inversa 2×2 aparece uma divisão pelo determinante, mas **no módulo 26 não existe divisão comum**. No lugar dela usa-se o **inverso modular** do determinante.

Para a chave do exemplo:

- Determinante: $\det K = 3\cdot 5 - 3\cdot 2 = 9$
- Inverso de 9 módulo 26: o número $x$ tal que $9x \equiv 1 \pmod{26}$. Como $9 \cdot 3 = 27 \equiv 1$, temos $x = 3$.
- Inversa: troca-se `a` com `d`, inverte-se o sinal de `b` e `c`, multiplica-se tudo por 3 e aplica-se o módulo:

$$K^{-1} = \begin{pmatrix} 15 & 17 \\ 20 & 9 \end{pmatrix} \pmod{26}$$

Conferência: $K \cdot K^{-1} \equiv I \pmod{26}$. O código faz essa verificação automaticamente (`validar_inversa`).

Aplicando $K^{-1}$ em `TC` volta `HI`. No código, **cifrar e decifrar usam exatamente a mesma função**; só muda a matriz (a chave ou a sua inversa).

---

## Quando uma chave é válida?

Uma matriz $K$ só pode ser chave se o determinante dela, módulo 26, tiver inverso modular. Isso acontece quando:

$$\gcd(\det K,\ 26) = 1$$

Como $26 = 2 \times 13$, isso exclui qualquer determinante par e qualquer múltiplo de 13. Um exemplo de por que o inverso não existe: para o número 2, qualquer múltiplo de 2 menos um múltiplo de 26 continua par, então nunca se chega a 1.

O programa verifica a chave antes de usá-la e, quando ela é inválida, explica o motivo (por exemplo, `mdc(2, 26) = 2`).

---

## Estrutura do projeto

```
.
├── funcoes.py        # toda a lógica: texto, matemática modular, cifrar/decifrar e menu
├── exemplo.py        # demonstração interativa do ciclo completo
├── experimento1.py   # chave inválida e espaço nulo
├── experimento2.py   # padrões que vazam
├── experimento3.py   # ataque com texto conhecido
└── experimento4.py   # quantas chaves válidas existem
```

Principais funções de `funcoes.py`:

- `normalizar_texto`: remove acentos, espaços e símbolos, deixando só `A-Z`.
- `agrupar_em_pares`: monta os blocos de 2 letras e completa com `X` se for preciso.
- `transformar_par`: multiplicação matriz × vetor em módulo 26.
- `calcular_determinante_modular`, `eh_chave_invertivel`: validação da chave.
- `encontrar_inverso_modular`, `calcular_matriz_inversa`: inversa modular.
- `cifrar_mensagem`, `decifrar_mensagem`: fluxo completo.

---

## Como rodar

Requer **Python 3.9 ou mais novo** (o código usa `list[int]` nas anotações de tipo). Não há dependências externas.

```bash
git clone <url-do-repositorio>
cd <pasta-do-repositorio>

python3 exemplo.py      # demonstração: cifra e decifra uma frase
python3 funcoes.py      # menu interativo (cifrar / decifrar)
python3 experimento1.py # e assim por diante para os outros experimentos
```

### Exemplo de saída

Com a chave `3 3 2 5` e a frase `Olá, mundo!`:

```
==================================================
RESULTADO DO PROCESSAMENTO
==================================================
Chave escolhida       : [[3, 3], [2, 5]] (det mod 26 = 9)
Matriz inversa        : [[15, 17], [20, 9]] (Identidade válida: True)
--------------------------------------------------
Entrada original      : Olá, mundo!
Texto normalizado     : OLAMUNDO
Precisou de 'X'?      : Não
Texto CIFRADO         : XFKIVBZY
Texto DECIFRADO       : OLAMUNDO
==================================================
```

---

## Experimentos

Cada experimento investiga um ponto da álgebra linear por trás da cifra.

### 1. Chave inválida e espaço nulo

Usa a chave $\begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$, cujo determinante é 2 e que, portanto, não é invertível em módulo 26. O programa procura blocos que são transformados em `(0, 0)`: além do bloco nulo, aparece o bloco `(13, 0)` (`NA`).

Consequência: duas mensagens diferentes viram o **mesmo** texto cifrado. Por exemplo, `BA` e `OA` ambos viram `CA`, e a diferença entre eles é exatamente o vetor `(13, 0)` que a matriz "apaga". É o **espaço nulo** em ação: sem função inversa, não há como decifrar com certeza.

### 2. Padrões que vazam

Cifra `OLAOLAOLA` com a chave `3 3 2 5`. Com o enchimento, os blocos originais são `OL AO LA OL AX`, que viram `XF QS HW XF RL`.

O bloco `OL` aparece duas vezes e gera o mesmo bloco cifrado `XF` nas duas. A cifra não esconde repetições alinhadas em blocos, e isso entrega estrutura da mensagem.

### 3. Ataque com texto conhecido

Se um atacante conhece alguns blocos do texto original e os blocos cifrados correspondentes, ele monta duas matrizes com esses blocos como colunas:

$$C = K\,P \pmod{26} \quad\Longrightarrow\quad K = C\,P^{-1} \pmod{26}$$

Quebrar a cifra vira resolver um sistema linear. Para funcionar, a matriz $P$ precisa ser invertível em módulo 26, então a escolha dos blocos conhecidos importa.

<!-- CONFERIR antes de publicar: rode experimento3.py e veja se imprime "Ataque funcionou? : True". Se imprimir, pode acrescentar aqui uma frase com o resultado (chave real igual à recuperada). -->

### 4. Quantas chaves válidas existem?

O programa testa todas as $26^4 = 456\,976$ matrizes 2×2 e conta as invertíveis em módulo 26: **157 248**, cerca de **34,41%**.

O resultado bate com a contagem teórica. Como $26 = 2 \times 13$, contam-se as matrizes invertíveis módulo 2 e módulo 13 separadamente e multiplica-se: $6 \times 26\,208 = 157\,248$. Mesmo sendo um número grande para uma pessoa, é pequeno para um computador, então a força bruta sobre as chaves é viável.

---

## Limitações conhecidas

- **Segurança:** a cifra é linear, repete padrões e tem poucas chaves possíveis. Serve só para aprender.
- **Enchimento:** o programa devolve junto da mensagem cifrada um aviso de que foi usado `X`. Num uso real, essa informação precisaria viajar com a mensagem. Na decifragem, é o usuário que informa se houve enchimento.
- **Texto limpo:** espaços, acentos, números e símbolos são descartados. A mensagem decifrada volta sem espaços e em maiúsculas.
- **Entrada:** digitar uma letra no lugar de um número ao informar a chave interrompe o programa.
- **Tamanho de bloco:** só chaves 2×2 (blocos de 2 letras) são suportadas.

---

## Referência

Hill, L. S. (1929). *Cryptography in an Algebraic Alphabet*. The American Mathematical Monthly, 36(6).