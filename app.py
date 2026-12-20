import hashlib
import hmac
import os
import secrets
import sqlite3

# Banco de dados em memória, só para o laboratório
conexao = sqlite3.connect(":memory:")
cursor = conexao.cursor()


def criar_hash_senha(senha):
    salt = secrets.token_bytes(16)
    hash_senha = hashlib.scrypt(
        senha.encode("utf-8"), salt=salt, n=2**14, r=8, p=1, dklen=32
    )
    return salt, hash_senha


def verificar_senha(senha, salt, hash_armazenado):
    hash_fornecido = hashlib.scrypt(
        senha.encode("utf-8"), salt=salt, n=2**14, r=8, p=1, dklen=32
    )
    return hmac.compare_digest(hash_fornecido, hash_armazenado)


cursor.execute(
    "CREATE TABLE usuarios "
    "(usuario TEXT PRIMARY KEY, senha_salt BLOB NOT NULL, senha_hash BLOB NOT NULL)"
)


def cadastrar_usuario(usuario, senha):
    salt, hash_senha = criar_hash_senha(senha)
    cursor.execute(
        "INSERT INTO usuarios (usuario, senha_salt, senha_hash) VALUES (?, ?, ?)",
        (usuario, salt, hash_senha),
    )
    conexao.commit()

def login(usuario, senha):
    cursor.execute(
        "SELECT senha_salt, senha_hash FROM usuarios WHERE usuario = ? LIMIT 1",
        (usuario,),
    )
    credenciais = cursor.fetchone()
    if credenciais is None:
        return False

    salt, hash_armazenado = credenciais
    return verificar_senha(senha, salt, hash_armazenado)

def main():
    senha_admin = os.environ.get("DIO_ADMIN_PASSWORD")
    if not senha_admin:
        print("Defina DIO_ADMIN_PASSWORD para criar o usuário de demonstração.")
        return

    cadastrar_usuario("admin", senha_admin)
    print("Login correto:", login("admin", senha_admin))
    print("Login errado:", login("admin", senha_admin + "-incorreta"))
    print(
        "Tentativa de injeção bloqueada:",
        login("' OR '1'='1' -- ", senha_admin),
    )


if __name__ == "__main__":
    main()
