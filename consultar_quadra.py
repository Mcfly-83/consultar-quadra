# arquivo: consultar_quadra.py
# Versão 1.0 - SGAQE
# Caso de Uso: Consultar Quadras

def carregar_quadras():
    quadras = [
        {"id": 1, "nome": "Quadra Central", "tipo": "Futsal", "endereco": "Rua A, 123"},
        {"id": 2, "nome": "Arena Esportiva", "tipo": "Basquete", "endereco": "Rua B, 456"},
        {"id": 3, "nome": "Quadra Socity Top", "tipo": "Socity", "endereco": "Rua C, 789"},
    ]
    return quadras

def exibir_quadras(lista):
    print("\n=== QUADRAS DISPONÍVEIS ===\n")
    for quadra in lista:
        print(f"ID: {quadra['id']}")
        print(f"Nome: {quadra['nome']}")
        print(f"Tipo: {quadra['tipo']}")
        print(f"Endereço: {quadra['endereco']}")
        print("-" * 35)
    print ("\nFim da listagem.\n")

def main():
    print("SGAQE - Sistema de Gestão e Agendamento de Quadras Esportivas")
    print("Função: Consultar Quadras")

    quadras = carregar_quadras()
    exibir_quadras(quadras)

if __name__ == "__main__":
    main()