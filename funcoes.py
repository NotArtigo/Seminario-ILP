import sqlite3
from datetime import date
con = sqlite3.connect("MIA.bd")
cursor = con.cursor()

def biblioteca(usuario_id):
 
 cursor.execute("SELECT nome, preco FROM jogos WHERE id IN (SELECT jogo_id FROM contasjogos WHERE conta_id = ?)", (usuario_id,))
 for row in cursor.fetchall():
    print(f"Nome: {row[0]}, Preço: {row[1]}")

def criar_jogo(usuario_id):
    hoje = date.today()
    data_lancamento = hoje.strftime("%Y/%m/%d")
    nome = input("Digite o nome do jogo: ")
    preco = round(float(input("Digite o preço do jogo: ")), 2)
    opt = input("Escolha o gênero do jogo: \n(1) Aventura      (2) RPG\n(3) Mundo aberto  (4) Sandbox\n(5) TPS           (6) FPS\n(7) Estratégia    (8) Plataforma\n(9) Point & Click (0) Outros\nInsira aqui: ")
    descricao = input("Digite a descrição do jogo: ")
    distribuidoras = input("Digite as distribuidoras do jogo: ")
    desenvolvedor = usuario_id
    if opt == "1":
        genero = "Aventura"
    elif opt == "2":
        genero = "RPG"
    elif opt == "3":
        genero = "Mundo aberto"
    elif opt == "4":
        genero = "Sandbox"
    elif opt == "5":
        genero = "TPS"
    elif opt == "6":
        genero = "FPS"
    elif opt == "7":
        genero = "Estratégia"
    elif opt == "8":
        genero = "Plataforma"
    elif opt == "9":
        genero = "Point & Click"
    elif opt == "0":
        genero = "Outros"


    cursor.execute("INSERT INTO jogos (nome, genero, descricao, data_lancamento, preco, distribuidoras, desenvolvedor) VALUES (?, ?, ?, ?, ?, ?, ?)", (nome, genero, descricao, data_lancamento, preco, distribuidoras, desenvolvedor))
    con.commit()
    print(f"Jogo '{nome}' criado com sucesso!")