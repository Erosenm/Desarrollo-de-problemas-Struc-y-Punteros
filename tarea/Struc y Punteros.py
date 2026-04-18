import random

# Cumpliendo punto 1 y 6: Uso de Clase como estructura (Equivalente a struct en C)
class EvaluacionHacking:
    def __init__(self):
        self.datos_procesados = []
        self.matriz = []

def es_primo(n):
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: return False
    return True

def ejecutar_tareas():
  
    matriz = [[random.randint(1, 100) for _ in range(4)] for _ in range(5)]
    
    rango_numeros = list(range(505, 616))
   
    config_seguridad = ("Kali", "VirtualBox", "SOC-L1", "PortSwigger")
    
    numeros_test = [7, 12, 19, 21, 33, 47, 50, 97]
    primos = [x for x in numeros_test if es_primo(x)]
    compuestos = [x for x in numeros_test if not es_primo(x) and x > 1]
    
    val1, val2 = 1234567, 7654321
    producto = val1 * val2
  
    producto_legible = f"{producto:,}".replace(",", ".")

    def logica_neuronal():
        print("Para programar la imagen: Usar TensorFlow/Keras con capas Dense y Conv2D.")
        print("Flujo: Input Image -> Feature Maps -> Flatten -> Output (Cat/Dog)")


    print(f"1. Matriz 5x4:\n{matriz}")
    print(f"\n2. Rango 505-615 (primeros 5): {rango_numeros[:5]}...")
    print(f"\n3. Tupla: {config_seguridad}")
    print(f"\n4. Primos: {primos} | Compuestos: {compuestos}")
    print(f"\n5. Multiplicación 7 dígitos: {producto_legible}")
    print("\n6. Concepto Imagen:")
    logica_neuronal()
   
    obj_a = EvaluacionHacking()
    obj_b = obj_a 
    print(f"\n¿Referencian al mismo objeto? (Punto 3): {obj_a is obj_b}")

if __name__ == "__main__":
    ejecutar_tareas()