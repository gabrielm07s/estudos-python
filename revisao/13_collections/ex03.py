from collections import Counter

palavra1 = input()
palavra2 = input()

if Counter(palavra1) == Counter(palavra2):
    print("ANAGRAMAS")
