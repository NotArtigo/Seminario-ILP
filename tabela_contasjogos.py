import sqlite3 as sqlite

conn = sqlite.connect("MIA.bd")

conn.execute("DROP TABLE IF EXISTS contasjogos")

conn.execute("CREATE TABLE contasjogos(conta_id INTEGER REFERENCES contas(id), jogo_id INTEGER REFERENCES jogos(id), PRIMARY KEY (conta_id, jogo_id))")

conn.executemany("INSERT INTO contasjogos(conta_id, jogo_id) VALUES(?, ?)", [("1", "2"), ("2", "1"), ("1", "3")])

conn.commit()