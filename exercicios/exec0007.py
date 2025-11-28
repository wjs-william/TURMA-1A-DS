import math

print ("--- Cálculo Hipotenusa de um Triângulo Retângulo ---")
a = float(input("Informe o cateto oposto: "))
b = float(input("Informe o cateto adjacente: "))

h = math.sqrt(a*a + b*b)

print(f"A hipotenusa do tiângulo mede: {h}")
