from collections import deque

palavra = deque(input().lower())
iguais = True

while len(palavra) > 1:
    if palavra.pop() != palavra.popleft():
        iguais = False
        break

print(f"{'Palindromo' if iguais else 'Não palindromo'}")
