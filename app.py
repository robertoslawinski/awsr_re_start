import sys

print("Nome do script:", sys.argv[0])
print("Argumentos:", sys.argv[1:])
print("Número de argumentos:", len(sys.argv) - 1)

if len(sys.argv) < 4:
    print("⚠️  Você precisa passar pelo menos 3 argumentos!")
    print("Exemplo: python app.py valor1 valor2 valor3")
else:
    v1 = sys.argv[1]
    v2 = sys.argv[2]
    v3 = sys.argv[3]

    print("Valores recebidos:", v1, v2, v3)
    print("Tipos dos valores recebidos:", type(v1), type(v2), type(v3))
