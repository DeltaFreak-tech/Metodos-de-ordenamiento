import time
import Metodos as mo


def mostrar_menu():
    print("MÉTODOS DE ORDENAMIENTO INTERNO")
    print("1. Burbuja (Bubble Sort)")
    print("2. Quick Sort")
    print("3. Shell Sort")
    print("4. Radix Sort (Unidades, Decenas, Centenas)")
    print("5. Merge Sort (Método nuevo)")
    print("0. Salir")


def main():
    # Lista predefinida
    datos = [340, 72, 235, 32, 5, 621, 129, 9, 850, 41]

    while True:
        print(f"Lista predefinida ({len(datos)} elementos): {datos}")
        mostrar_menu()
        opcion = input("Selecciona un método para ordenar: ").strip()

        if opcion == "0":
            print("Saliendo del programa...")
            break

        inicio = time.perf_counter()
        try:
            if opcion == "1":
                resultado = mo.burbuja(datos)
                nombre = "Burbuja"
            elif opcion == "2":
                resultado = mo.quick_sort(datos)
                nombre = "Quick Sort"
            elif opcion == "3":
                resultado = mo.shell_sort(datos)
                nombre = "Shell Sort"
            elif opcion == "4":
                resultado = mo.radix_sort(datos)
                nombre = "Radix Sort"
            elif opcion == "5":
                resultado = mo.merge_sort(datos)
                nombre = "Merge Sort"
            else:
                print("Opción no válida. Intenta de nuevo.")
                continue

            fin = time.perf_counter()
            tiempo_ms = (fin - inicio) * 1000

            print(f"\n[OK] Ordenado con {nombre}:")
            print(f"Resultado: {resultado}")
            print(f"Tiempo de ejecución: {tiempo_ms:.4f} ms")

        except ValueError as e:
            print(f"\n[Error]: {e}")


if __name__ == "__main__":
    main()
