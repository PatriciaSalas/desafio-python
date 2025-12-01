# prime_numbers.py
# # Mostrar todos los números primos entre 1 y 250 y guardarlos en results.txt

def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

primos = [str(n) for n in range(1, 251) if es_primo(n)]

with open("results.txt", "w") as f:
    f.write("\n".join(primos))

print("Archivo results.txt generado con éxito.")
