from collections import defaultdict, namedtuple

dados = [
    ("Ana", "SP", 30),
    ("Bia", "RJ", 25),
    ("Caio", "SP", 22),
    ("Duda", "RJ", 41),
    ("Eli", "BH", 35),
]

Pessoa = namedtuple("Pessoa", ["nome", "cidade", "idade"])
cidades = defaultdict(list)

for nome, cidade, idade in dados:
    cidades[cidade].append(Pessoa(nome, cidade, idade))

for cidade, pessoa in sorted(cidades.items()):
    nomes_pessoa = [p.nome for p in pessoa]
    media_idade = sum([p.idade for p in pessoa]) / len(pessoa)
    print(f"{cidade}: {', '.join(nomes_pessoa)} | idade média: {media_idade:.1f}")
