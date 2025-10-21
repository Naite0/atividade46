# Sistema de Avaliação Contínua
# Permita que o usuário digite notas enquanto desejar (perguntando se quer continuar).
# Ao final, exiba a média geral e quantas notas foram informadas.

soma = 0
contador = 0

while True:
    nota = float(input("Digite sua nota: "))
    soma += nota
    contador += 1

    continuar = input("Deseja continuar a inserir notas? (S/N): ")
    if continuar != "S":
        break

media = soma / contador
print(f"\nForam informadas {contador} notas.")
print(f"A média geral é: {media:.2f}")

