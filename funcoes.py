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
    preco = round(float(input("Digite o preço do jogo: ")), 3)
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

def carrinho(usuario_id):
    while True:
        opt = input("[1] Ver  [2] Adicionar  [3] Remover  [0] Voltar: ")
        if opt == "1":
            total = 0
            cursor.execute("SELECT id, nome, preco FROM jogos WHERE id IN (SELECT jogo_id FROM carrinho WHERE conta_id = ?)", (usuario_id,))
            for row in cursor.fetchall():
                print(f"ID: {row[0]}  Nome: {row[1]}  Preço: {row[2]}")
                total += row[2]
            print(f"Total: {total}")
        elif opt == "2":
            cursor.execute("INSERT INTO carrinho (conta_id, jogo_id) VALUES (?, ?)", (usuario_id, int(input("ID do jogo: "))))
            con.commit()
        elif opt == "3":
            cursor.execute("SELECT id, nome, preco FROM jogos WHERE id IN (SELECT jogo_id FROM carrinho WHERE conta_id = ?)", (usuario_id,))
            for row in cursor.fetchall():
                print(f"ID: {row[0]} | Nome: {row[1]} | Preço: {row[2]}")
            cursor.execute("DELETE FROM carrinho WHERE conta_id = ? AND jogo_id = ?", (usuario_id, int(input("ID do jogo: "))))
            con.commit()
        elif opt == "0":
            break

from collections import Counter


def recomendados(usuario_id):
  cursor.execute(
      """SELECT genero, preco FROM jogos WHERE id IN (SELECT jogo_id FROM contasjogos WHERE conta_id = ?)""",
      (usuario_id,),
  )
  jogos_usuario = cursor.fetchall()

  if not jogos_usuario:
    print("Você não possui jogos na sua biblioteca para recomendar.")
    return

  generos = [row[0] for row in jogos_usuario]
  top_2_generos = [genero for genero, _ in Counter(generos).most_common(2)]

  precos = [row[1] for row in jogos_usuario]
  media_preco = sum(precos) / len(precos)

  placeholders = ",".join(["?"] * len(top_2_generos))
  query = f"""
        SELECT nome, preco 
        FROM jogos 
        WHERE genero IN ({placeholders}) 
          AND id NOT IN (SELECT jogo_id FROM contasjogos WHERE conta_id = ?)
        ORDER BY ABS(preco - ?) ASC
        LIMIT 10
    """

  parametros = (*top_2_generos, usuario_id, media_preco)
  cursor.execute(query, parametros)
  lista_recomendados = cursor.fetchall()

  if lista_recomendados:
    print("Jogos recomendados com base nos seus interesses:")
    for i, (nome, preco) in enumerate(lista_recomendados, start=1):
      print(f"Nome: {nome} | Preço: R$ {preco:.2f}")
  else:
    print("Não há recomendações disponíveis no momento.")


def pesquisar_jogo_loja():
    termo = input("Digite parte do nome do jogo: ")
    if not termo:
        print("Digite um termo para pesquisar.")
        return

    cursor.execute(
        "SELECT id, nome, preco FROM jogos WHERE LOWER(nome) LIKE ?",
        (f"%{termo.lower()}%",),
    )
    jogos = cursor.fetchall()

    if not jogos:
        print("Nenhum jogo encontrado com esse nome.")
        return

    for row in jogos:
        print(f"ID: {row[0]} | Nome: {row[1]} | Preço: {row[2]}")
def exibir_all():
    cursor.execute("SELECT id, nome, preco FROM jogos")
    for row in cursor.fetchall():
        print(f"ID: {row[0]} | Nome: {row[1]} | Preço: {row[2]}")