import json
import os

ARQUIVO_JSON = "dados/produtores.json"
ARQUIVO_TXT = "dados/relatorio_produtores.txt"
CAMPOS = ("rzsocial", "cnpj", "responsavel", "cpf_responsavel", "telefone")

def carregar_dados():
    try:
        with open(ARQUIVO_JSON, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def salvar_dados(laboratorios):
    try:
        os.makedirs("dados", exist_ok=True)
        with open(ARQUIVO_JSON, "w", encoding="utf-8") as f:
            json.dump(laboratorios, f, ensure_ascii=False, indent=4)
        with open(ARQUIVO_TXT, "w", encoding="utf-8") as f:
            for i, p in enumerate(laboratorios, start=1):
                f.write(f"{i} - {p['razão_social']} | {p['cnpj']} | {p['responsavel']} | {p['cpf_responsavel']} | {p['telefone']}\n")
    except OSError:
        print("Erro ao salvar os arquivos.")

def cadastrar_laboratorio(laboratorios):
    laboratorios = carregar_dados()

    laboratorios = {}

    for campo in CAMPOS:
        valor = input(f"{campo.capitalize()}: ").strip()
        if valor == "":
            print("Campo vazio. Cadastro cancelado.")
            return
        laboratorios[campo] = valor
        laboratorios.append(laboratorios)
        salvar_dados(laboratorios)
        print("Laboratório cadastrado!")

def listar_laboratorios(laboratorios):
        laboratorios = carregar_dados()
        if len(laboratorios) == 0:
            print("Nenhum laboratório cadastrado.")
            return
        for i, p in enumerate(laboratorios, start=1):
            print(f"{i} - {p['razão_social']} | CNPJ: {p['cnpj']} | Responsável: {p['responsavel']} | CPF_Responsável: {p['cpf_responsavel']} | Telefone: {p['telefone']}")

def editar_laboratorio(laboratorios):
    laboratorios = carregar_dados()
    # Se a lista estiver vazia, avisa o usuário e sai da função
    if len(laboratorios) == 0:
        print("Nenhum laboratório para editar.")
        return
    # Mostra os laboratórios cadastrados, numerados, para o usuário escolher
    listar_laboratorios()
    try:
        # se o usuário digitar letras, o int() gera um ValueError
        num = int(input("Número do laboratório a editar: "))
        laboratorios = laboratorios[num - 1] # num - 1 porque a lista começa com 0
        # Números menores que 1 não são válidos.
        if num < 1:
            raise IndexError
    except ValueError:
        # Cai aqui quando o usuário não digitou um número
        print("Digite apenas números.")
        return
    except IndexError:
        # Cai aqui quando o número não corresponde a nenhum laboratório
        print("Laboratório não encontrado.")
        return
    # Percorre cada campo do laboratório (os nomes dos campos estão na lista CAMPOS)
    for campo in CAMPOS:
        # capitalize() deixa a primeira letra maiúscula; strip() tira os espaços das pontas
        novo = input(f"{campo.capitalize()} ({laboratorios[campo]}): ").strip()
        if novo != "":  # Enter mantém o valor atual
            # Só troca o valor se o usuário digitou alguma coisa
            laboratorios[campo] = novo
    # Salva no arquivo o conteúdo da variável "laboratorios"
    salvar_dados(laboratorios)
    print("Laboratorio atualizado!")

def excluir_laboratorio(laboratorios):
        laboratorios = carregar_dados()
        # Se a lista estiver vazia, avisa o usuário e sai da função
        if len(laboratorios) == 0:
            print("Nenhum laboratório para excluir.")
            return
        # Mostra os laboratórios cadastrados, numerados, para o usuário escolher
        listar_laboratorios()
        try:
            # se o usuário digitar letras, o int() gera um ValueError
            num = int(input("Número do laboratório a excluir: "))
            # Números menores que 1 não são válidos.
            if num < 1:
                raise IndexError
            # Tira o laboratório da lista e guarda ele na variável "removido"
            removido = laboratorios.pop(num - 1) # num - 1 porque a lista começa com 0
        except ValueError:
            # Cai aqui quando o usuário não digitou um número
            print("Digite apenas números.")
            return
        except IndexError:
            # Cai aqui quando o número não corresponde a nenhum laboratório
            print("Produtor não encontrado.")
            return
        # Salva no arquivo a lista atualizada, já sem o laboratório removido
        salvar_dados(laboratorios)
        print(f"{removido['razão_social']} foi excluído!")


def menu_laboratorios(laboratorios):

    while True:
        print("\n--- MENU DE LABORATÓRIOS ---")
        print("1 - Cadastrar laboratório")
        print("2 - Listar laboratórios")
        print("3 - Editar laboratório")
        print("4 - Excluir laboratório")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_laboratorio(laboratorios)
        elif opcao == "2":
            listar_laboratorios(laboratorios)
        elif opcao == "3":
            editar_laboratorio(laboratorios)
        elif opcao == "4":
            excluir_laboratorio(laboratorios)
        elif opcao == "0":
            print("\nSistema Encerrado!\n")
            break
        else:
            print("Opção inválida.")

menu_laboratorios([])
