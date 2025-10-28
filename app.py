# app.py
import sys

print("Nome do script:", sys.argv[0])
print("Argumentos:", sys.argv[1:])
print("Número de argumentos:", len(sys.argv) - 1)

if len(sys.argv) < 4:
    print("⚠️ Você precisa passar pelo menos 3 argumentos!")
    print("Ex.: python app.py 12 34 56")
    sys.exit(1)

v1, v2, v3 = sys.argv[1], sys.argv[2], sys.argv[3]
print("Valores recebidos:", v1, v2, v3)
print("Tipos:", type(v1), type(v2), type(v3))
