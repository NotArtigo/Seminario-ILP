import sqlite3 as sqlite
from Util import clear
def criar_conta():
    
    
    con = sqlite.connect("MIA.bd")
    cursor = con.cursor()

    while(True):
        
        print("=== CRIAR CONTA ===")
        dev = input("Você é um desenvolvedor? (s/n): ")
        if dev.lower() == "s":
            chave = input("Digite a chave de desenvolvedor (por teste a chave é freekey): ")
            if chave != "freekey":
                print("Chave de desenvolvedor inválida.")
                continue
            else:
                desenvolvedor = True

        elif dev.lower() == "n":
            desenvolvedor = False
        else:
            clear()
            print("Opção inválida.")
            continue
        clear()
        while(True):
            nome = input("Qual nome você deseja dar a sua conta? ")
            
            if nome == "":
                clear()
                print("O nome não pode ser vazio. Por favor, escolha um nome válido.")
                continue
            if len(nome) > 16:
                clear()
                print("Nome de usuário muito longo. Por favor, escolha um nome com no máximo 16 caracteres.")
                continue

            cursor.execute("SELECT id FROM contas WHERE LOWER(nome) = ?", (nome.lower(),))
            if cursor.fetchone() is not None:
                clear()
                print("Nome de usuário já existente. Por favor, escolha outro nome.")
                continue
            break
        clear()
        while(True):
            
            senha = input("Escolha uma senha para sua conta: ")
            if senha == "":
                clear()
                print("Senha não pode ser vazia. Por favor, escolha uma senha.")
                continue
            elif len(senha) < 6:
                clear()
                print("Senha muito curta. Por favor, escolha uma senha com pelo menos 6 caracteres.")
                continue
            elif len(senha) > 30:
                clear()
                print("Senha muito longa. Por favor, escolha uma senha com no máximo 30 caracteres.")
                continue
            break

        clear()
        print("Conta criada com sucesso!")
        con.execute("INSERT INTO contas(nome, senha, desenvolvedor) VALUES(?, ?, ?)", (nome, senha, desenvolvedor))
        con.commit()
        con.close()
        break

def login():
    con = sqlite.connect("MIA.bd")
    cursor = con.cursor()
    while(True):

        nome = input("Insira o seu nome de usuário: ")
        senha = input("Insira sua senha: ")

        cursor.execute("SELECT senha, id FROM contas WHERE LOWER(nome) = ?", (nome.lower(),))
        senhatable = cursor.fetchone()

        if senhatable is not None and senha == senhatable[0]:
            clear()
            print(f"Você entrou com sucesso, seja bem vindo {nome}!")
            break
        else:
            print("Não há um usuário com este nome ou a senha está incorreta, tente novamente.")
            back = input("Gostaria de voltar ao menu principal? (S/N): ")
            if back.lower() == "s":
                con.close()
                clear()
                return None
            else:
                clear()
                continue

    usuario_id = senhatable[1]
    con.close()
    return usuario_id
