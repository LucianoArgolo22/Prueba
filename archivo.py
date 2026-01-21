from typing import List

# /c:/Users/Luciano/prueba/archivo.py


def funcion_corte(arr: List[float], low: int, high: int) -> int:
    """
    Partición (Lomuto) usada por el quicksort.
    Coloca el pivote en su posición final y devuelve su índice.
    """
    pivot = arr[high]
    i = low
    for j in range(low, high):
        if arr[j] <= pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
    arr[i], arr[high] = arr[high], arr[i]
    return i

def quicksort_recursivo(arr: List[float], low: int, high: int) -> None:
    """
    Quicksort recursivo in-place que ordena arr[low:high+1] de menor a mayor.
    """
    if low < high:
        p = funcion_corte(arr, low, high)
        quicksort_recursivo(arr, low, p - 1)
        quicksort_recursivo(arr, p + 1, high)

def ordenar_lista(lista: List[float]) -> List[float]:
    """
    Wrapper que recibe una lista de números y devuelve una nueva lista ordenada
    de menor a mayor usando quicksort recursivo con función de corte.
    """
    copia = lista[:]  # no modificar la lista original
    if copia:
        quicksort_recursivo(copia, 0, len(copia) - 1)
    return copia

# Ejemplo de uso (puede eliminarse al importar este módulo)
if __name__ == "__main__":
    datos = [3, 6, 2, 8, 1, 4]
    print("Original:", datos)
    print("Ordenada:", ordenar_lista(datos))