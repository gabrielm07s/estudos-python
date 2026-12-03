# 05 e 06 · Coleções e Comprehensions

**Status:** concluído em 01/12/2026 (listas, tuplas, conjuntos, dicionários, collections e comprehensions).
**Bloco:** B · **Anterior:** [04 Controle de Fluxo](04_controle_de_fluxo.md) · **Próximo:** [07 Funções, Lambdas e Funções Integradas](07_funcoes.md)

Guia de tudo o que já deve estar dominado antes de seguir para funções, lambdas e exceções. Não é teoria nova: é o fechamento do que foi estudado e testado em `revisao/07_listas` a `revisao/13_collections`.

## Listas (`list`)
- **Mutável, ordenada, aceita repetição.** Índice `[0]`, `[-1]`; fatiamento `lista[a:b:passo]`, com `lista[::-1]` para inverter.
- **Métodos principais:** `append`, `insert`, `extend`, `remove`, `pop`, `sort`/`sorted` (com `key=` e `reverse=`), `reverse`, `count`, `index`.
- **Matriz = lista de listas.** `matriz[i][j]`; somar linha com `sum(linha)`; somar coluna com `sum(linha[j] for linha in matriz)`; transpor com `list(zip(*matriz))`.
- **Armadilhas:**
  - `b = a` não copia: as duas variáveis apontam para a mesma lista. Para copiar, `b = a.copy()`, `b = list(a)` ou `copy.deepcopy(a)` (esta última quando há lista dentro de lista).
  - `[[0] * 3] * 3` repete a **mesma** lista interna três vezes; mudar uma muda todas.
  - Nunca modificar uma lista enquanto a percorre com `for`.

## Tuplas (`tuple`)
- **Imutável, ordenada.** Serve para dados que não mudam (coordenadas, registros) e para desempacotamento.
- **Desempacotamento:** `a, b, c = tupla`; trocar valores com `a, b = b, a`; capturar o resto com `primeiro, *meio, ultimo = tupla`.
- **Tupla de um item precisa da vírgula:** `(1,)`, não `(1)`.
- **O que muda e o que não muda:** os itens da tupla não podem ser reatribuídos (`t[0] = 9` dá `TypeError`), mas se um item for uma lista, essa lista continua mutável por dentro (`t[1].append(4)` funciona).
- **Usos:** retorno múltiplo de função, `match` com padrão posicional (`case (0, y):`), chave de dicionário (só se todos os itens forem imutáveis).

## Conjuntos (`set`)
- **Mutável, sem ordem, sem repetição.** Bom para pertencimento (`in` é O(1)) e para comparar coleções.
- **Operações:** `&` interseção, `|` união, `-` diferença, `^` diferença simétrica, `<=`/`>=` subconjunto/superconjunto, `isdisjoint`.
- **Métodos:** `add`, `discard` (não quebra se o item não existir, ao contrário de `remove`), `clear`.
- **Armadilhas:**
  - `{}` é dicionário vazio; conjunto vazio é `set()`.
  - Comparar uma string inteira com um conjunto de letras é erro comum: `set("ler")` vira `{'l', 'e', 'r'}`, não o texto `"ler"`.
  - Para subtrair uma string solta de um conjunto, ela precisa virar conjunto de um elemento: `s - {texto}`.
- **`frozenset`:** versão imutável, serve como chave de dicionário ou item de outro conjunto.

## Dicionários (`dict`)
- **Mutável, pares chave-valor, mantém a ordem de inserção.**
- **Acesso:** `d[chave]` (quebra se não existir), `d.get(chave, padrão)` (não quebra), `chave in d`.
- **Métodos:** `keys()`, `values()`, `items()`, `update()`, `pop(chave)`, `setdefault(chave, padrão)`.
- **Agrupar e contar:**
  - Contar: `freq[palavra] = freq.get(palavra, 0) + 1` — **sem** testar `if palavra not in freq` antes, senão só a primeira ocorrência conta.
  - Agrupar em listas: `dicionario.setdefault(chave, []).append(valor)`.
  - Dicionário aninhado: `dicionario.setdefault(chave, {})[subchave] = valor` funciona; `dicionario.get(chave, {})[subchave] = valor` **não** funciona, porque o `{}` do `get` é descartado se a chave não existir.
- **Ordenar:** `dict(sorted(d.items(), key=lambda item: item[1]))`.
- **Percorrer:** `for chave, valor in d.items()`. `enumerate(d)` sem `.items()` devolve só as chaves.
- **Mesclar:** `a | b` (Python 3.9+), chave repetida vale o valor do dicionário da direita.
- **`max`/`min` por critério:** `max(d.items(), key=lambda item: item[1])`.

## Comprehensions
- **Lista:** `[expressão for item in iteravel if condição]`.
- **Dicionário:** `{chave: valor for ... }`. **Conjunto:** `{expressão for ...}`.
- **Aninhada:** dois `for` na mesma comprehension percorrem como laços aninhados, na mesma ordem em que seriam escritos (`[x for linha in matriz for x in linha]` achata a matriz).
- **Expressão geradora** (sem colchetes, dentro de uma função): `sum(x**2 for x in numeros)`, `any(...)`, `all(...)`. Não cria lista intermediária.
- **Quando não usar:** se o corpo precisa de mais de uma linha de lógica, ou se é preciso contar enquanto filtra, um `for` comum é mais legível que forçar numa comprehension.
- **Chave como tupla:** `sorted(lista, key=lambda item: (len(item), item))` ordena por mais de um critério de uma vez: o Python compara tuplas item a item, só olhando o segundo quando o primeiro empata.

## Módulo `collections`
- **`Counter`:** conta ocorrências. `Counter(iteravel)`, `.most_common(n)`, soma de dois `Counter` (`c1 + c2`), compara por igualdade para checar anagrama (`Counter(p1) == Counter(p2)`).
- **`defaultdict(tipo)`:** cria o valor padrão (`list`, `int`, `set`) na hora de acessar uma chave nova, sem precisar de `setdefault`.
- **`deque`:** fila/pilha eficiente nas duas pontas (`append`/`appendleft`, `pop`/`popleft`). `maxlen=N` descarta sozinho o mais antigo. `rotate(n)` gira os elementos.
- **`namedtuple`:** tupla com campos nomeados (`Pessoa = namedtuple("Pessoa", ["nome", "idade"])`); acessa por `.nome` além do índice; `_asdict()` e `._replace(campo=novo_valor)`.

## O que fica para depois (nível avançado / M32)
`bisect`, `heapq`, custo de tempo (`O(n)` × `O(1)`) e como `dict`/`set` funcionam por dentro (tabela hash, `__hash__`). Não é preciso agora; entra no módulo de estruturas de dados e algoritmos.

## Critério cumprido
- Escolher a coleção certa para um cenário e justificar.
- Copiar lista sem aliasing.
- Contar frequência de palavras com `dict`, com `get` e com `Counter`.
- Mais de 80% de acerto, na primeira tentativa, nas listas de fixação de tuplas, conjuntos, dicionários, comprehensions e collections.
