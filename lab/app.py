"""LABORATÓRIO: código propositalmente inseguro. Não use em produção."""
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users (username TEXT, password TEXT)")
db.execute("INSERT INTO users VALUES ('admin', 'senha-falsa-123')")


def login(username, password):
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    return db.execute(query, (username, password)).fetchone() is not None


if __name__ == "__main__":
    user = input("Usuário: ")
    pwd = input("Senha: ")
    print("Acesso liberado" if login(user, pwd) else "Acesso negado")
