import json

def carregar_dados():
    try:

        with open("dados/laboratorios.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

    except FileNotFoundError:

        dados = {
            "ultimo_codigo": 0,
            "laboratorios": {}
        }

    return dados

def salvar_dados(dados):

    with open("dados/laboratorios.json", "w", encoding="UTF-8") as arquivo:
        json.dump(dados, arquivo, indent=5, ensure_ascii=False)

def gerar_codigo(dados):

    dados["ultimo_codigo"] += 1

    numero = dados["ultimo_codigo"]

    codigo = f"LAB{numero:03d}"

    return codigo
    
def cadastrar_laboratorio(dados):
    
    print( "\n---Cadastro de Laboratório---\n")

    rzsocial = input("Digite a Razão Social: ")
    cnpj = input("Digite o CNPJ do laboratório (XX.XXX.XXX/YYYY-DD): ")
    responsavel = input("Digite o Nome do Resposável pelo CNPJ: ")
    cpf_responsavel = input("Digite o CPF do responsável do CPNJ (000.000.000-00): ")
    telefone = input("Digite um Telefone de Contato: ")

    codigo = gerar_codigo(dados)

    dados["laboratorios"][codigo] = {
        "razao_social": rzsocial,
        "cnpj": cnpj,
        "responsavel": responsavel,
        "cpf": cpf_responsavel,
        "telefone": telefone
    }

    salvar_dados(dados)

    print("=" * 30)
    print("\nLABORATÓRIO CASDASTRADO!")
    print(f"Código: {codigo}\n")
    print("=" * 30)

def listar_laboratorios(dados):
    print("\n --- Lista de Laboratórios ---")

    if len(dados["laboratorios"]) == 0:
        print("Nenhum Laboratório Cadastrado!")

    else:
        for chave, valor in dados["laboratorios"].items():

            print(f"\nCódigo: {chave}")
            print(f"Razão Social: {valor['razao_social']}")
            print(f"CNPJ: {valor['cnpj']}")
            print(f"Responsável: {valor['responsavel']}")
            print(f"Telefone para contato: {valor['telefone']}")

def editar_laboratorio(dados):

    print("\n--- Editar laboratório ---")

    codigo = input("\nCódigo do laboratório a editar: ").strip().upper()

    if codigo in dados["laboratorios"]:

        laboratorio = dados["laboratorios"][codigo]

        print("\n============ATENÇÃO=============\nDeixe em branco para manter o valor atual.")

        print(f"\nRazão Social: {laboratorio['razao_social']}")
        print(f"CNPJ: {laboratorio['cnpj']}")
        print(f"Responsável: {laboratorio['responsavel']}")
        print(f"CPF: {laboratorio['cpf']}")
        print(f"Telefone: {laboratorio['telefone']}\n")

        print("-" * 15)

        novo_valor = input("\nNova Razão Social: ").strip()
        if novo_valor != "":
            laboratorio["razao_social"] = novo_valor

        novo_valor = input("Novo CNPJ: ").strip()
        if novo_valor != "":
            laboratorio["cnpj"] = novo_valor

        novo_valor = input("Novo Responsável: ").strip()
        if novo_valor != "":
            laboratorio["responsavel"] = novo_valor

        novo_valor = input("Novo CPF: ").strip()
        if novo_valor != "":
            laboratorio["cpf"] = novo_valor

        novo_valor = input("Novo Telefone: ").strip()
        if novo_valor != "":
            laboratorio["telefone"] = novo_valor

        salvar_dados(dados)

        print("-" * 15)
        print("\nLaboratório editado com sucesso!")

    else:
        print("Laboratório não encontrado.")

def excluir_laboratorio(dados):
    print("\n---Excluir Laboratório---")

    codigo = input("\nCódigo do laboratório a excluir: ").strip().upper()

    # Procura o laboratório pelo código e remove da lista
    if codigo in dados["laboratorios"]:

        print(f"\nRazão Social: {dados['laboratorios'][codigo]['razao_social']}")

        confirmacao = input("Deseja excluir? (S/N): ").strip().upper()

        while True:

            if confirmacao == "S":
                del dados["laboratorios"][codigo]

                salvar_dados(dados)

                print("\nLaboratório excluído com sucesso!")

                break

            elif confirmacao == "N":
                print("\nExclusão Cancelada!")

                break

            else:
                print("\nOpção inválida, tente novamente.")
                confirmacao = input("\nDigite S para confirmar ou N para cancelar: ").strip().upper()


    else:
        print("Laboratório não encontrado.")


def menu_laboratorios(dados):

    while True:
        print("\n--- MENU DE LABORATÓRIOS ---")
        print("1 - Cadastrar laboratório")
        print("2 - Listar laboratórios")
        print("3 - Editar laboratório")
        print("4 - Excluir laboratório")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_laboratorio(dados)
        elif opcao == "2":
            listar_laboratorios(dados)
        elif opcao == "3":
            editar_laboratorio(dados)
        elif opcao == "4":
            excluir_laboratorio(dados)
        elif opcao == "0":
            print("\nSistema Encerrado!\n")
            break
        else:
            print("Opção inválida.")
