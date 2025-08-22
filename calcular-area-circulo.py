
#Solicitar al ususario que ingrese el radio del circulo 
import math


radio = float (input("Ingrese el radio del círculo: "))


#calcular el área del círculo utilizando la fórmula A = π * r²
area = math.pi * (radio ** 2)

#mostrar al usuario el área calculada
print(f"El área del círculo con radio {radio} es: {area:.2f}")
