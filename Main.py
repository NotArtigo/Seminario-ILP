import sqlite3 as sqlite
from contas import criar_conta, login
from Util import clear
from funcoes import biblioteca, criar_jogo, carrinho, recomendados, pesquisar_jogo_loja, exibir_all, adicionar_saldo, pesquisar_dev_loja, valor_biblioteca, troca_nome, troca_senha, jogos_do_desenvolvedor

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
            logged = False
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
                if logout == True:
                    break
                while(True): 
                    if logout == True:
                        break  
                    opt = input("O que voce deseja fazer?\n(1) Acessar aba de jogos\n(2) Financeiro\n(3) Gerenciar conta\nDigite a opção desejada: ")
                    clear()
                    if logout == True:
                        break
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
                            pesquisar_dev_loja()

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
                        if opt1 == "0":
                            break

                        elif opt1 == "1":
                            adicionar_saldo(user_id)

                        elif opt1 == "2":


                            while (True):
                                print("Jogos no carrinho:")
                                total = 0
                                cursor.execute("SELECT id, nome, preco FROM jogos WHERE id IN (SELECT jogo_id FROM carrinho WHERE conta_id = ?)", (user_id,))
                                for row in cursor.fetchall():
                                    print(f"ID: {row[0]}  Nome: {row[1]}  Preço: {row[2]}")
                                    total += row[2]
                                    print(f"Total: {total}")
                                c = input("Deseja adicionar algum jogo ao carrinho? (S/N): ").strip().lower()
                                if c == "s":
                                    while(True):
                                        c1 = input("Gostaria de pesquisar pelo nome? (S/N): ").strip().lower()
                                        if c1 == "s":
                                            pesquisar_jogo_loja()
                                            id_insert = input("Digite o ID do jogo que deseja adicionar ao carrinho: ")
                                            cursor.execute("INSERT INTO carrinho (conta_id, jogo_id) VALUES (?, ?)", (user_id, id_insert))
                                            conn.commit()
                                            carrinho(user_id)
                                            break
                                        elif c1 == "n":
                                            id_insert = input("Digite o ID do jogo que deseja adicionar ao carrinho: ")
                                            cursor.execute("INSERT INTO carrinho (conta_id, jogo_id) VALUES (?, ?)", (user_id, id_insert))
                                            conn.commit()
                                            carrinho(user_id)
                                            break
                                        else:
                                            clear()
                                            print("Opção inválida. Por favor, escolha uma opção válida.")
                                            continue
                                elif c == "n":
                                    carrinho(user_id)
                                    break

                                else:
                                    clear()
                                    print("Opção inválida. Por favor, escolha uma opção válida.")
                                    continue
                                break
                        elif opt1 == "3":
                            valor_biblioteca(user_id)

                        else:
                            clear()
                            print("Opção inválida. Por favor, escolha uma opção válida.")
                            continue
                    elif opt == "3": 
                        while(True):
                            print("Gerencie aqui sua conta!")
                            opt1 = input("(1) Alterar nome (2) Alterar senha\n(3) Deslogar     (0) Voltar\nDigite a opção desejada: ")
                            if opt1 == "0":
                                break

                            elif opt1 == "1":
                                troca_nome(user_id)

                            elif opt1 == "2":
                                troca_senha(user_id)

                            elif opt1 == "3":
                                print("Deslogando...")
                                logout = True
                                user_id = None
                                break
                            else:
                                clear()
                                print("Opção inválida. Por favor, escolha uma opção válida.")
                                continue
                    else:
                        clear()
                        print("Opção inválida. Por favor, escolha uma opção válida.")
                        continue
                    
            elif dev == 1:
                if logout == True:
                    break

                while(True): 
                    if logout == True:
                        break  
                    opt = input("O que voce deseja fazer?\n(1) Acessar aba de jogos (2) Financeiro\n(3) Gerenciar conta      (4) Ferramenta de desenvolvedor\nDigite a opção desejada: ")
                    clear()
                    if logout == True:
                        break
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
                            pesquisar_dev_loja()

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
                        if opt1 == "0":
                            break

                        elif opt1 == "1":
                            adicionar_saldo(user_id)

                        elif opt1 == "2":


                            while (True):
                                print("Jogos no carrinho:")
                                total = 0
                                cursor.execute("SELECT id, nome, preco FROM jogos WHERE id IN (SELECT jogo_id FROM carrinho WHERE conta_id = ?)", (user_id,))
                                for row in cursor.fetchall():
                                    print(f"ID: {row[0]}  Nome: {row[1]}  Preço: {row[2]}")
                                    total += row[2]
                                    print(f"Total: {total}")
                                c = input("Deseja adicionar algum jogo ao carrinho? (S/N): ").strip().lower()
                                if c == "s":
                                    while(True):
                                        c1 = input("Gostaria de pesquisar pelo nome? (S/N): ").strip().lower()
                                        if c1 == "s":
                                            pesquisar_jogo_loja()
                                            id_insert = input("Digite o ID do jogo que deseja adicionar ao carrinho: ")
                                            cursor.execute("INSERT INTO carrinho (conta_id, jogo_id) VALUES (?, ?)", (user_id, id_insert))
                                            conn.commit()
                                            carrinho(user_id)
                                            break
                                        elif c1 == "n":
                                            id_insert = input("Digite o ID do jogo que deseja adicionar ao carrinho: ")
                                            cursor.execute("INSERT INTO carrinho (conta_id, jogo_id) VALUES (?, ?)", (user_id, id_insert))
                                            conn.commit()
                                            carrinho(user_id)
                                            break
                                        else:
                                            clear()
                                            print("Opção inválida. Por favor, escolha uma opção válida.")
                                            continue
                                elif c == "n":
                                    carrinho(user_id)
                                    break

                                else:
                                    clear()
                                    print("Opção inválida. Por favor, escolha uma opção válida.")
                                    continue
                                break
                        elif opt1 == "3":
                            valor_biblioteca(user_id)

                        else:
                            clear()
                            print("Opção inválida. Por favor, escolha uma opção válida.")
                            continue
                    elif opt == "3": 
                        while(True):
                            print("Gerencie aqui sua conta!")
                            opt1 = input("(1) Alterar nome (2) Alterar senha\n(3) Deslogar     (0) Voltar\nDigite a opção desejada: ")
                            if opt1 == "0":
                                break

                            elif opt1 == "1":
                                troca_nome(user_id)

                            elif opt1 == "2":
                                troca_senha(user_id)

                            elif opt1 == "3":
                                print("Deslogando...")
                                logout = True
                                user_id = None
                                break
                            else:
                                clear()
                                print("Opção inválida. Por favor, escolha uma opção válida.")
                                continue
                    elif opt == "4":
                        print("Usufrua do seu acesso à ferramenta de desenvolvedor!")
                        opt1 = input("(1) Criar jogo (2) Meus jogos\n(0) Voltar\nDigite a opção desejada: ")
                        if opt1 == "0":
                            break  

                        elif opt1 == "1":
                            criar_jogo(user_id)

                        elif opt1 == "2":
                            jogos_do_desenvolvedor(user_id)

                        else:
                            clear()
                            print("Opção inválida. Por favor, escolha uma opção válida.")
                            continue
                    else:
                        clear()
                        print("Opção inválida. Por favor, escolha uma opção válida.")
                        continue

                            
            
    elif opt == "0":
         break


