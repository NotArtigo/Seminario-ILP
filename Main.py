import sqlite3 as sqlite
from Acesso import criar_conta

conn = sqlite.connect('rpg.bd')
conn.row_factory = sqlite.Row

usuarios = {"nomes": ["Cremilson", "Rogério"], 
            "senhas": ["66312", "Tech3321"], 
            "desenvolvedor": [True, False]}
opt = input("O que voce deseja fazer?\n(1) Criar conta\n(2) Login\n(0) Sair\nDigite a opção desejada: ")
if opt == "1":
    criar_conta(usuarios["nomes"], usuarios["senhas"], usuarios["desenvolvedor"])
elif opt == "2":
    pass
print(usuarios)