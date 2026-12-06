def burbuja(lista):
    arr = lista.copy()
    n = len(arr)
    for i in range(n):
        intercambio = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                intercambio = True
        if not intercambio:
            break
    return arr


def quick_sort(lista):
    arr = lista.copy()
    if len(arr) <= 1:
        return arr
    pivote = arr[len(arr) // 2]
    izquierda = [x for x in arr if x < pivote]
    centro = [x for x in arr if x == pivote]
    derecha = [x for x in arr if x > pivote]
    return quick_sort(izquierda) + centro + quick_sort(derecha)


def shell_sort(lista):
    arr = lista.copy()
    n = len(arr)
    brecha = n // 2
    while brecha > 0:
        for i in range(brecha, n):
            temp = arr[i]
            j = i
            while j >= brecha and arr[j - brecha] > temp:
                arr[j] = arr[j - brecha]
                j -= brecha
            arr[j] = temp
        brecha //= 2
    return arr


def radix_sort(lista):
    arr = lista.copy()
    if not arr:
        return arr

    if min(arr) < 0 or max(arr) > 999:
        raise ValueError(
            "Esta versión de Radix Sort solo admite números enteros entre 0 y 999."
        )

    for exp in [1, 10, 100]:
        cubetas = [[] for _ in range(10)]
        for num in arr:
            digito = (num // exp) % 10
            cubetas[digito].append(num)
        arr = [num for cubeta in cubetas for num in cubeta]

    return arr


def merge_sort(lista):
    arr = lista.copy()
    if len(arr) <= 1:
        return arr

    medio = len(arr) // 2
    izquierda = merge_sort(arr[:medio])
    derecha = merge_sort(arr[medio:])

    resultado = []
    i = j = 0
    while i < len(izquierda) and j < len(derecha):
        if izquierda[i] <= derecha[j]:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1

    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])
    return resultado
