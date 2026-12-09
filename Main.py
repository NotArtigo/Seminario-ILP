import sqlite3 as sqlite
from contas import criar_conta, login
from Util import clear
from funcoes import biblioteca, criar_jogo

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
    
    if logged == True:

        dev = cursor.execute("SELECT desenvolvedor FROM contas WHERE id = ?", (user_id,)).fetchone()[0]
        while (True):
            if dev == 0:
                opt = input("O que voce deseja fazer?\n(1) Ver biblioteca\n(0) Logout\nDigite a opção desejada: ")

            elif dev == 1:
                opt = input("O que voce deseja fazer?\n(1) Ver biblioteca\n(2) Adicionar jogo\n(0) Logout\nDigite a opção desejada: ")
                if opt == "2":
                    criar_jogo(user_id)

    elif opt == "0":
        break
