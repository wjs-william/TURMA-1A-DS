import math

x = float(input("Informe um angulo (em graus): "))

rad = math.radians(x)

seno = math.sin(rad)
cosseno = math.cos(rad)
tangente = math.tan(rad)

print(f"O valor do seno do ângulo {x}° é: {seno:.2f}")
print(f"O valor do cosseno do ângulo {x}° é: {cosseno:.2f}")

if (x != 90.0 ) :
    print(f"O valor da tangente do ângulo {x}° é: {tangente:.2f}")
else :
    print(f"Não Existe Tangente de {x}°")