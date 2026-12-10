import sqlite3 as sqlite

conn = sqlite.connect("MIA.bd")

conn.execute("DROP TABLE IF EXISTS contas")

conn.execute("CREATE TABLE contas(id INTEGER PRIMARY KEY AUTOINCREMENT, nome VARCHAR(16) NOT NULL, senha VARCHAR(30) NOT NULL,saldo FLOAT NOT NULL DEFAULT 0 , desenvolvedor BOOLEAN NOT NULL DEFAULT 0 CHECK (desenvolvedor IN(0,1)))")

conn.executemany("INSERT INTO contas(nome, senha, desenvolvedor) VALUES(?, ?, ?)", [("Karl Marx", "luta&classes1848", "1"), ("Edmund McMillen", "thesaacd6", "1"), ("Come_graxa6", "amocomergraxa", "1"), ("Hideo Kojima", "olhaessageometria", "1"), ("Shigeru Myamoto", "mamammiaarroula", "1")])

conn.commit()