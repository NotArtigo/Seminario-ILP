import sqlite3 as sqlite
from contas import criar_conta, login
from Util import clear
from funcoes import biblioteca, criar_jogo, carrinho, recomendados, pesquisar_jogo_loja, exibir_all

conn = sqlite.connect('MIA.bd')
conn.row_factory = sqlite.Row
cursor = conn.cursor()
logged = False

while (True):
    logout = False

    while (True):
        opt = input("O que voce deseja fazer?\n(1) Criar conta\n(2) Login\n(0) Sair\nDigite a opção desejada: ")
        if opt == "1":
            clear()
            criar_conta()

        elif opt == "2":
            user_id = login()
            if user_id is not None:
                logged = True
                break
            else:
                continue

        elif opt == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida. Por favor, escolha uma opção válida.")
            continue




            #DEPOIS DE LOGAR
    
    if logged == True:

        dev = cursor.execute("SELECT desenvolvedor FROM contas WHERE id = ?", (user_id,)).fetchone()[0]
        while (True):
            if dev == 0:
                opt = input("O que voce deseja fazer?\n(1) Acesar aba de jogos\n(2) Financeiro\n(3) Gerenciar conta\nDigite a opção desejada: ")

            elif dev == 1:
                opt = input("O que voce deseja fazer?\n(1) Acessar aba de jogos (2) Financeiro\n(3) Gerenciar conta      (4) Ferramenta de desenvolvedor\nDigite a opção desejada: ")
                clear()
                while(True):                   
                    if opt == "1":
                        print("Seja bem vindo a aba de jogos!")

                        opt1 = input("(1) Acessar biblioteca      (2) Pesquisar jogo\n(3) Pesquisar desenvolvedor (4) Jogos recomendados\n(5) Mostrar todos os jogos  (0) Voltar\nDigite a opção desejada: ")
                        if opt1 == "0":
                            break

                        elif opt1 == "1":
                            clear()
                            biblioteca(user_id)

                        elif opt1 == "2":
                            pesquisar_jogo_loja()

                        elif opt1 == "3":
                            pass

                        elif opt1 == "4":
                            recomendados(user_id)

                        elif opt1 == "5":
                            exibir_all()

                        else:
                            print("Opção inválida. Por favor, escolha uma opção válida.")
                            continue
                    elif opt == "2":
                        print(f"Gerencie aqui seus créditos! Você tem R${round(float(cursor.execute("SELECT saldo FROM contas WHERE id = ?", (user_id,)).fetchone()[0]), 3)} em sua conta.")
                        opt1 = input("(1) Adicionar créditos (2) Carrinho\n(3) Valor da conta     (0) Voltar\nDigite a opção desejada: ")

    elif opt == "0":
        break
