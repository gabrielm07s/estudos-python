# 07 · Funções, Lambdas e Funções Integradas

**Status:** em andamento — iniciado em 02/12/2026 (`07a` Funções + `07b` Lambdas e Integradas).
**Bloco:** B · **Anterior:** [05/06 Coleções e Comprehensions](05_colecoes.md) · **Próximo:** 08 Exceções e Debug

## Objetivos
- Definir funções limpas com `def`, separando cálculo (`return`) de entrada e saída (`input()`/`print()`).
- Dominar parâmetros posicionais, nomeados, valores padrão (sem default mutável), `/` (somente posicional), `*` (somente nomeado), `*args` e `**kwargs`.
- Entender escopo **LEGB**, `global`, `nonlocal`, closures e passagem por referência de objetos mutáveis.
- Usar Type Hints modernos (Python 3.10+), docstrings, `if __name__ == "__main__"`, `functools.partial` e `@functools.cache`.
- Aplicar `lambda` apenas onde simplifica (`key=`, callbacks curtos) e usar funções integradas (`map`, `filter`, `any`, `all`, `sorted`, `min`, `max`, `zip(..., strict=True)`).

## Onde estudar
- `Material_Python_Fundamentos.pdf` — Módulo 11 (Funções) e Módulo 13 (Lambdas e Funções Integradas).
- Geek University — `cursos/geek_university/06_funcoes` e `cursos/geek_university/08_lambdas_e_builtins`.
- Luiz Otávio — seção *Python Intermediário* (funções, `*args`/`**kwargs`, closures, `map`/`filter`/`reduce`).

## Conceitos-chave (com foco em código de produção)
| Conceito | Resumo |
|---|---|
| Função pura vs *side effect* | Funções que recebem dados e devolvem resultado (`return`) sem depender de `input()`/`print()` ou estado global são fáceis de testar com `pytest` |
| Parâmetros `/` e `*` | Tudo antes de `/` é posicional obrigatório; tudo depois de `*` exige argumento nomeado |
| `*args` e `**kwargs` | Agrupam posicionais extras em `tuple` e nomeados extras em `dict`; na chamada, `*seq` e `**dic` desempacotam |
| Escopo LEGB | Busca de nomes na ordem Local → Enclosing → Global → Built-in; `nonlocal` altera variável da função externa |
| Type Hints (3.10+) | Assinaturas explícitas como `def calc(itens: list[float], desc: float \| None = None) -> float:` e `Callable` |
| `functools` | `partial` fixa argumentos de uma função; `@cache` / `@lru_cache` memoiza resultados (base para recursão e DSA) |
| Regra do `lambda` | Use para 1 expressão curta inline (`key=lambda x: x[1]`); se precisar dar nome ou crescer, escreva `def` |
| Integradas & iteradores | `map` e `filter` são lazy (esgotam após 1 consumo); `any`/`all` fazem curto-circuito; `zip(..., strict=True)` valida tamanhos iguais |

## Armadilhas para dominar
- **Default mutável:** `def f(itens=[])` compartilha a mesma lista entre chamadas; sempre usar `itens: list[int] | None = None` e criar a lista dentro da função.
- **Confundir `print` com `return`:** função sem `return` devolve `None`.
- **Late-binding em `lambda` dentro de laço:** `[lambda: i for i in range(3)]` faz todas capturarem o último `i`; fixar com valor padrão (`lambda i=i: i`).
- **Iterador esgotável:** após converter `map(...)` ou `filter(...)` em `list(...)`, reutilizar o mesmo objeto devolve vazio.
- **Mutar argumento sem avisar:** alterar uma lista recebida por parâmetro modifica o objeto do chamador; decida explicitamente entre mutar *in-place* (retornando `None`) ou devolver nova cópia.

## Plano de prática (Protocolo 5 + 5 + 1)
- **5 exercícios de mecânica pura:** assinatura (`/` e `*`, `*args`/`**kwargs`), default mutável, escopo LEGB + closure, Type Hints + `functools`, `lambda` + integradas (`sorted`, `any`/`all`, `zip(..., strict=True)`).
- **5 exercícios de leitura, debug e armadilhas:** prever saída e corrigir bugs sutis em código pronto.
- **1 refatoração real:** evoluir [ex21_mini_sistema_de_estoque_vendas.py](../../revisao/11_revisao_geral/ex21_mini_sistema_de_estoque_vendas.py) separando regra de negócio em funções puras tipadas, interface CLI separada e guarda `if __name__ == "__main__":`.

## Critério para avançar
- [ ] Caderno enxuto (máx. 1 folha por capítulo: `07a` Funções e `07b` Lambdas/Integradas).
- [ ] ≥ 80% de acerto na 1ª tentativa nos exercícios cirúrgicos (mecânica + debug).
- [ ] Refatoração de `ex21_mini_sistema_de_estoque_vendas.py` executando limpa (Ruff 79 colunas + `assert`s de validação).
