import json
import os

ARQUIVO_JSON = "dados/produtores.json"
ARQUIVO_TXT = "dados/produtores.txt"
CAMPOS = ("nome", "cpf", "cidade")  # tupla

def carregar():
    try:
        with open(ARQUIVO_JSON, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def salvar(produtores):
    try:
        os.makedirs("dados", exist_ok=True)
        with open(ARQUIVO_JSON, "w", encoding="utf-8") as f:
            json.dump(produtores, f, ensure_ascii=False, indent=4)
        with open(ARQUIVO_TXT, "w", encoding="utf-8") as f:
            for i, p in enumerate(produtores, start=1):
                f.write(f"{i} - {p['nome']} | {p['cpf']} | {p['cidade']}\n")
    except OSError:
        print("Erro ao salvar os arquivos.")


def cadastrar_produtor():
    produtores = carregar()
    produtor = {}  # dicionário
    for campo in CAMPOS:
        valor = input(f"{campo.capitalize()}: ").strip()
        if valor == "":
            print("Campo vazio. Cadastro cancelado.")
            return
        produtor[campo] = valor
    produtores.append(produtor)
    salvar(produtores)
    print("Produtor cadastrado!")
    
def listar_produtores():
    produtores = carregar()
    if len(produtores) == 0:
        print("Nenhum produtor cadastrado.")
        return
    for i, p in enumerate(produtores, start=1):
        print(f"{i} - {p['nome']} | CPF: {p['cpf']} | Cidade: {p['cidade']}")

def editar_produtor():
    produtores = carregar()
    if len(produtores) == 0:
        print("Nenhum produtor para editar.")
        return
    listar_produtores()
    try:
        num = int(input("Número do produtor a editar: "))
        produtor = produtores[num - 1]
        if num < 1:
            raise IndexError
    except ValueError:
        print("Digite apenas números.")
        return
    except IndexError:
        print("Produtor não encontrado.")
        return

    for campo in CAMPOS:
        novo = input(f"{campo.capitalize()} ({produtor[campo]}): ").strip()
        if novo != "":  # Enter mantém o valor atual
            produtor[campo] = novo
    salvar(produtores)
    print("Produtor atualizado!")

def excluir_produtor():
    produtores = carregar()
    if len(produtores) == 0:
        print("Nenhum produtor para excluir.")
        return
    listar_produtores()
    try:
        num = int(input("Número do produtor a excluir: "))
        if num < 1:
            raise IndexError
        removido = produtores.pop(num - 1)
    except ValueError:
        print("Digite apenas números.")
        return
    except IndexError:
        print("Produtor não encontrado.")
        return
    salvar(produtores)
    print(f"{removido['nome']} foi excluído!")

def menu_produtores():
    while True:
        print("\n--- MENU DE PRODUTORES ---")
        print("1 - Cadastrar produtor")
        print("2 - Listar produtores")
        print("3 - Editar produtor")
        print("4 - Excluir produtor")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ").strip()

        match opcao:
            case "1":
                cadastrar_produtor()
            case "2":
                listar_produtores()
            case "3":
                editar_produtor()
            case "4":
                excluir_produtor()
            case "0":
                break
            case _:
                print("Opção inválida.")

menu_produtores()