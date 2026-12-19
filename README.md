# tarea-semana-4 — Sistema de Gestión de Mascotas

Este proyecto contiene dos implementaciones en Python para resolver el mismo problema: registrar y mostrar la información básica de una mascota (**nombre**, **especie** y **edad**), comparando el enfoque tradicional con la Programación Orientada a Objetos.

## Estructura del proyecto

- `README.md`
- `programacion_tradicional/tradicional.py`
- `programacion_poo/main.py`
- `programacion_poo/mascota.py`

## Programas incluidos

### 1. Programación Tradicional (`programacion_tradicional/tradicional.py`)
* Usa funciones (`registrar_mascota`, `mostrar_informacion`, `main`) y un diccionario sin usar clases ni objetos.
* Solicita `nombre`, `especie` y `edad` por teclado, valida que la edad sea un entero no negativo y muestra los datos de forma organizada.

### 2. Programación Orientada a Objetos (`programacion_poo/`)
* `mascota.py`: define la clase abstracta `Mascota` (`ABC` y `@abstractmethod`) con los atributos `nombre`, `especie` y `edad`, el método `mostrar_informacion()` y el método abstracto `hacer_sonido()`, junto con las subclases `Perro` y `Gato`.
* `main.py`: importa las clases desde `mascota.py`, crea objetos (`Perro` y `Gato`) y ejecuta `mostrar_informacion()` y `hacer_sonido()`.

## Cómo ejecutar

Desde la terminal, dentro de la carpeta del proyecto:

    python programacion_tradicional/tradicional.py
    python programacion_poo/main.py
    
