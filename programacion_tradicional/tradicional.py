def registrar_mascota() -> dict:
    """Solicita los datos básicos de una mascota por teclado y los devuelve."""
    print("=== Registro de Mascota (Programación Tradicional) ===")
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie (perro, gato, ave, etc.): ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad en años: "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente de nuevo.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Ingrese un número entero para la edad.")

    return {
        "nombre": nombre,
        "especie": especie,
        "edad": edad,
    }

def mostrar_informacion(mascota: dict) -> None:
    """Muestra la información de la mascota de forma organizada."""
    print("\n--- Información Registrada ---")
    print(f"Nombre  : {mascota['nombre']}")
    print(f"Especie : {mascota['especie']}")
    print(f"Edad    : {mascota['edad']} {'año' if mascota['edad'] == 1 else 'años'}")
    print("------------------------------")

def main() -> None:
    mascota = registrar_mascota()
    mostrar_informacion(mascota)


if __name__ == "__main__":
    main()