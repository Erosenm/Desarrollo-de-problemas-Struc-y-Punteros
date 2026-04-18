# Práctica de Programación: Estructuras y Referencias en Python 

Este repositorio contiene la resolución de la práctica de programación enfocada en el manejo de estructuras de datos y conceptos de memoria aplicados en Python.

## Análisis de la Estructura de Datos y Gestión de Memoria

Para esta práctica implementé una clase en Python denominada `EvaluacionHacking`. Esta funciona como el equivalente a un `struct` en C, permitiendo agrupar datos de distintos tipos (atributos) en una sola entidad. 

### Conceptos Técnicos Aplicados:

* **Punteros Implícitos (Referencias):** Se comprobó que al asignar una instancia de clase a otra variable, ambas comparten la misma dirección de memoria. 
* **Validación:** Se utilizó el operador `is`, que devuelve `True` al confirmar que las variables referencian al mismo objeto. 
* **Paso por Referencia:** Al trabajar con objetos mutables (como las listas de los ejercicios), se comprendió que cualquier modificación dentro de una función afecta directamente al objeto original. 
* **Análisis de Complejidad:** El código utiliza estructuras eficientes como *list comprehensions*, manteniendo una complejidad algorítmica óptima para el procesamiento de datos y el filtrado de números. 

---

## Resolución de Programas Propuestos 

Ahora detallo los programas realizados siguiendo los requerimientos de la guía:

1. **Matriz:** Generación de una estructura de $5\times4$ con números aleatorios mediante la librería `random`. 
2. **Rango:** Creación de una lista dinámica con el intervalo numérico de 505 a 615. 
3. **Clasificación:** Implementación de un algoritmo para clasificar números entre **primos** y **compuestos** dentro de una lista. 
4. **Multiplicación:** Procesamiento de valores de 7 dígitos, expresando el resultado con formato de lectura de miles para mejorar la legibilidad.
5. **Análisis de Imagen:** La lógica del programa responde a la arquitectura de una **Red Neuronal Convolucional (CNN)**, diseñada para procesar datos de entrada y clasificar imágenes en las categorías "CAT" y "DOG". 

---
