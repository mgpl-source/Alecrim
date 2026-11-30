# arquivo responsável por tudo relacionado ao usuário, desde cadstro, login e sessão ativa
from getpass import getpass
def login():
    return "usuario"

def cadastrar_usuario():

    print("\n" + "=" * 46)
    print("           CADASTRO DE NOVO USUÁRIO")
    print("    Conectando produtores e oportunidades")
    print("=" * 46)

    print("\nEscolha seu tipo de conta:\n")
    print("1 - Produtor")
    print("2 - Responsável por laboratório")
    print("3 - Representante institucional")
    print("\n0 - Voltar")

    escolha = input("\nEscolha: ")

    if escolha == "1":
        permissao = "produtor"

    elif escolha == "2":
        permissao = "laboratorio"

    elif escolha == "3":
        permissao = "institucional"

    elif escolha == "0":
        return

    else:
        print("Opção inválida.")
        return

    print("\n" + "-" * 46)
    print(f"CADASTRO — {permissao.upper()}")
    print("-" * 46)

    nome = input("Nome completo: ")
    email = input("E-mail: ")
    senha = getpass("Senha: ")
    confirmar_senha = getpass("Confirmar senha: ")
   

    login("user")
