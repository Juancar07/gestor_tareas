import json
import os

ARCHIVO = "tareas.json"

def cargar_tareas():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r") as f:
            return json.load(f)
        return[]
    
def guardar_tareas(tareas):
    with open(ARCHIVO, "w") as f:
        json.dump(tareas, f, indent=4)

def mostrar_menu():
    print("\n--- GESTOR DE TAREAS ---")
    print("1. Ver tareas")
    print("2. Agregar tarea")
    print("3. Eliminar tarea")
    print("4. Salir")

def main():
    tareas = cargar_tareas()

    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ")

        if opcion == "1":
            print("\nTAREAS:")
            for i, t in enumerate(tareas, start=1):
                print(f"{i}. {t}")

        elif opcion == "2":
            nueva = input("Escribe la nueva tarea: ")
            tareas.append(nueva)
            guardar_tareas(tareas)
            print("Tarea agregada.")

        elif opcion == "3":
            num = int(input("Número de tarea a eliminar: "))
            if 1 <= num <= len(tareas):
                tareas.pop(num - 1)
                guardar_tareas(tareas)
                print("Tarea eliminada.")
            else:
                print("Número inválido.")

        elif opcion == "4":
            print("Saliendo...")
            break

        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()