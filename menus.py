#arquivo responsável pelos menus individuais para cada tipo de permissão 
from user import cadastrar_usuario
from user import login



def onboarding():
    while True:
        print("\n" + "=" * 46)
        print("           BEM-VINDO AO ALECRIM")
        print("    Conectando produtores e oportunidades")
        print("=" * 46)
        print("\n1 - Cadastrar novo usuário")
        print("2 - Fazer login")
        print("0 - Encerrar")

        escolha = input("\nEscolha: ").strip()

        if escolha == "1":
            cadastrar_usuario()

        elif escolha == "2":
            usuario = login()

            if usuario:
                menu_principal(usuario)

        elif escolha == "0":
            break

        else:
            print("Opção inválida.")


from getpass import getpass

def menu_cadastro():
    print("\n" + "=" * 46)
    print("            CADASTRO DE USUÁRIO")
    print("=" * 46)

    print("\nComo deseja se cadastrar?")
    print("1 - Produtor")
    print("2 - Responsável por laboratório")
    print("3 - Representante institucional")
    print("0 - Voltar")

    escolha = input("\nEscolha: ").strip()

    if escolha == "1":
        permissao = "PROD"

    elif escolha == "2":
        permissao = "LABO"

    elif escolha == "3":
        permissao = "INST"

    elif escolha == "0":
        return

    else:
        print("Opção inválida.")
        return

    nome = input("\nNome completo: ").strip()
    email = input("E-mail: ").strip().lower()
    senha = getpass("Senha: ")
    confirmacao = getpass("Confirme sua senha: ")

    if not nome or not email or not senha:
        print("Preencha todos os campos.")
        return

    if senha != confirmacao:
        print("As senhas não coincidem.")
        return

    cadastrar_usuario(nome, email, senha, permissao)

"""
def menu_principal(usuario):
    while True:
        print("\n" + "=" * 42)
        print("             SISTEMA ALECRIM")
        print("=" * 42)
        #importa o tipo de usuário, as 3 primerias letras do id 
        #dependendo do id algumas opções serão puladas
        print("1 - Produtores")
        print("2 - Laboratórios")
        print("3 - Editais")
        print("4 - Comparação e relatórios")
        print("0 - Sair")
        print("=" * 42)

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            menu_produtores()
        elif opcao == "2":
            menu_laboratorios()
        elif opcao == "3":
            menu_editais()
        elif opcao == "4":
            menu_comparacao()
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

"""