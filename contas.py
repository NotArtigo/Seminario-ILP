def criar_conta(con, usuarios):
    
    print("=== CRIAR CONTA ===")
    while(True):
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
            print("Opção inválida.")
            continue
        while(True):
            nome = input("Qual nome você deseja dar a sua conta? ")
            nome_existente = False
            for i in usuarios:
                if i == nome:
                    nome_existente = True
            if nome_existente == True:
                print("Nome de usuário já existente. Por favor, escolha outro nome.")
                continue
            if nome == "":
                print("O nome não pode ser vazio. Por favor, escolha um nome válido.")
                continue
            if len(nome) > 16:
                print("Nome de usuário muito longo. Por favor, escolha um nome com no máximo 16 caracteres.")
                continue
            if nome == "":
                print("Por favor, coloque um nome.")
                continue
            break

        while(True):
            senha = input("Escolha uma senha para sua conta: ")
            if senha == "":
                print("Senha não pode ser vazia. Por favor, escolha uma senha.")
                continue
            elif len(senha) < 6:
                print("Senha muito curta. Por favor, escolha uma senha com pelo menos 6 caracteres.")
                continue
            elif len(senha) > 30:
                print("Senha muito longa. Por favor, escolha uma senha com no máximo 30 caracteres.")
                continue
            break

        con.execute("INSERT INTO contas(nome, senha, desenvolvedor) VALUES(?, ?, ?)", (nome, senha, desenvolvedor))
        break

def login(nome, senha):
    pass