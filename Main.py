import sqlite3 as sqlite
from contas import criar_conta, login

conn = sqlite.connect('MIA.bd')
conn.row_factory = sqlite.Row
cursor = conn.cursor()

opt = input("O que voce deseja fazer?\n(1) Criar conta\n(2) Login\n(0) Sair\nDigite a opção desejada: ")
if opt == "1":
    criar_conta()

elif opt == "2":
    print(login())

elif opt == "0":
    print("Saindo...")
