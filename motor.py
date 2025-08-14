N = int(input())
rpm = [0] * N
i = 0
while i < N:
    rpm[i] = int(input())
    i = i + 1

indice_queda = 0
i = 1
while i < N:
    if rpm[i] < rpm[i - 1]:
        indice_queda = i + 1
        break
    i = i + 1

print(indice_queda)
