import sqlite3 as sqlite

conn = sqlite.connect("MIA.bd")

conn.execute("DROP TABLE IF EXISTS jogos")

conn.execute("CREATE TABLE jogos(id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, genero TEXT NOT NULL, descricao TEXT NOT NULL, data_lancamento DATE NOT NULL, preco FLOAT NOT NULL, distribuidoras TEXT, desenvolvedor INTEGER NOT NULL)")

conn.executemany("INSERT INTO jogos(nome, genero, descricao, data_lancamento, preco, distribuidoras, desenvolvedor) VALUES(?, ?, ?, ?, ?, ?, ?)", [("Blue Alive Condemnation II", "Mundo aberto", "Um jogo q vai te fazer se sentir um verdadeiro cowboy", "2018/10/26", 229.90, "Take-One Interactive", 3), ("Abovenautica", "Mundo aberto", "Um jogo de terror sobre a terra sem nehuma água a vista", "2014/11/03", 79.90, "Well Explored Wolrds", 2), ("Techbully 2017", "RPG", "Sinta-se na pele de um verdadeiro bully de 2017", "2022/12/25", 649.99, "DVD project blue", 1), ("The Balad Of Zorda: A Connect To The Past", "Aventura", "Salve o reino de HIGHRULE", "1991/01/12", 200.00, "Intendo", 5), ("Vegetals Againts Undead Backyard Rumble 2 ", "TPS", "Defenda seus míolos das hordas de mortos vivos ", "2016/02/11", 30.00, "fizzlecap", 1), ("Minecat", "Sandbox", "Explore o vasto mundo de minecat com um gato travesso que adora quebrar blocos", "2011/09/21", 129.99, "Lojang", 3)])

conn.commit()