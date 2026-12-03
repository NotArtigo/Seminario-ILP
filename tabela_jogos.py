import sqlite3 as sqlite

conn = sqlite.connect("MIA.bd")

conn.execute("DROP TABLE IF EXISTS jogos")

conn.execute("CREATE TABLE jogos(id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, genero TEXT NOT NULL, descricao TEXT NOT NULL, data_lancamento DATE NOT NULL, preco FLOAT NOT NULL, distribuidoras TEXT)")

conn.executemany("INSERT INTO jogos(nome, genero, descricao, data_lancamento, preco, distribuidoras) VALUES(?, ?, ?, ?, ?, ?)", [("Blue Alive Condemnation II", "História e Mundo aberto", "Um jogo q vai te fazer se sentir um verdadeiro cowboy", "2018/10/26", 229.90, "Take-One Interactive"), ("abovenautica", "História,sandbox e Mundo aberto", "um jogo de terror sobre a terra sem nehuma água a vista", "2014/11/03", 79.90, "well explored wolrds"), ("techbully 2017", "RPG e mundo aberto", "sinta-se na pele de um verdadeiro bully de 2017", "2022/12/25", 644.99, "dvd project blue"), ("The Balad Of Zorda: A Connect To The Past", "Ação e Aventura", "Salve o reino de HIGHRULE", "1991/01/12", 200.00, "Intendo"), ("Vegatls Againts Undead Backward Rumble 2 ", "Tower Defense", "Defenda seus míolos das hordas de mortos vivos ", "2009/02/11", 30.00, "fizzlecap"), ("minecat", "Aventura e Mundo aberto", "Explore o vasto mundo de minecat com um gato travesso que adora quebrar blocos", "2011/09/21", 129.99, "lojang")])

conn.commit()