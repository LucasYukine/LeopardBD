import bcrypt

def criptografar(senha):
    senha_bytes = senha.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(senha_bytes, salt)
    # guardado como texto, pois a coluna senha_hash é VARCHAR
    return hashed.decode("utf-8")

def checar_senha(senha, hashed):
    return bcrypt.checkpw(senha.encode("utf-8"), hashed.encode("utf-8"))
