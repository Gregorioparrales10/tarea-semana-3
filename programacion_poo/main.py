from mascota import Gato, Mascota, Perro

def main() -> None:
    mascotas: list[Mascota] = [
        Perro(nombre="Rocky", edad=3),
        Gato(nombre="Misu", edad=2),
    ]

    print("=== Gestión de Mascotas (Programación Orientada a Objetos) ===")
    for mascota in mascotas:
        mascota.mostrar_informacion()
        print(f"Sonido: {mascota.hacer_sonido()}\n")

if __name__ == "__main__":
    main()