# print(list(range(1, 6)))

# cores = ['vermelho', 'azul', 'verde', 'amarelo']
# print(cores[1])

# numeros = [1, 2, 3]
# numeros.append(10)

# frutas = ['maçã', 'banana', 'laranja']
# frutas.remove("banana")

# itens = [10, 20, 30, 40, 50]
# print(len(itens))

# valores = [1, 3, 5, 7, 9]
# print(7 in valores)

# lista1, lista2 = [1, 2], [3, 4]
# lista3 = lista1 + lista2

# letras = ['a', 'b', 'c', 'd']
# letras.reverse()

# numeros_repetidos = [1, 2, 2, 3, 2, 4]
# print(numeros_repetidos.count(2))

# precos = [10.5, 20.0, 15.5]
# print(sum(precos))

# def remover_duplicatas(l):
#     nova = []
#     [nova.append(i) for i in l if i not in nova]
#     return nova

# def max_min_manual(lista):
#     maior = menor = lista[0]
#     for i in lista:
#         if i > maior: maior = i
#         if i < menor: menor = i
#     return maior, menor

# quadrados = [x**2 for x in range(1, 11)]

# impares = [x for x in [1, 2, 3, 4, 5] if x % 2 != 0]

# def rotacionar_direita(lista, n):
#     n = n % len(lista)
#     return lista[-n:] + lista[:-n]

# def intersecao(l1, l2):
#     return [x for x in l1 if x in l2]

# def achatar(matriz):
#     return [item for sublista in matriz for item in sublista]

# def merge_sort(lista):
#     if len(lista) > 1:
#         meio = len(lista) // 2
#         L = lista[:meio]
#         R = lista[meio:]
#         merge_sort(L); merge_sort(R)
#         i = j = k = 0
#         while i < len(L) and j < len(R):
#             if L[i] < R[j]:
#                 lista[k] = L[i]; i += 1
#             else:
#                 lista[k] = R[j]; j += 1
#             k += 1
#         while i < len(L):
#             lista[k] = L[i]; i += 1; k += 1
#         while j < len(R):
#             lista[k] = R[j]; j += 1; k += 1

# def kadane(lista):
#     max_atual = max_total = lista[0]
#     for x in lista[1:]:
#         max_atual = max(x, max_atual + x)
#         max_total = max(max_total, max_atual)
#     return max_total

# def permutar(lista):
#     if len(lista) == 0: return [[]]
#     res = []
#     for i in range(len(lista)):
#         m = lista[i]
#         remanescente = lista[:i] + lista[i+1:]
#         for p in permutar(remanescente):
#             res.append([m] + p)
#     return res