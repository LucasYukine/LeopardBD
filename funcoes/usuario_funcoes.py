from config.db import conexao
from config.crypt import criptografar, checar_senha

def listar_usuarios():
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select id_usuario, nome_usuario, email, pais, data_nascimento, data_cadastro "
        "from usuario order by id_usuario"
    )
    usuarios = cursor.fetchall()
    con.close()
    return usuarios

def buscar_usuarios(termo):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select id_usuario, nome_usuario, email, pais, data_nascimento, data_cadastro "
        "from usuario where nome_usuario ilike %s or email ilike %s order by id_usuario",
        (f"%{termo}%", f"%{termo}%")
    )
    usuarios = cursor.fetchall()
    con.close()
    return usuarios

def inserir_usuario(nome, email, senha, pais, data_nascimento):
    # grava o usuário (senha com bcrypt) e já cria a biblioteca dele (1 usuário = 1 biblioteca)
    con = conexao()
    cursor = con.cursor()
    try:
        cursor.execute(
            "insert into usuario (nome_usuario, email, senha_hash, pais, data_nascimento, data_cadastro) "
            "values (%s, %s, %s, %s, %s, current_date) returning id_usuario",
            (nome, email, criptografar(senha), pais, data_nascimento or None)
        )
        id_usuario = cursor.fetchone()[0]
        cursor.execute(
            "insert into biblioteca (id_usuario, data_criacao) values (%s, current_date)",
            (id_usuario,)
        )
        con.commit()
        return id_usuario
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()

def atualizar_usuario(id, nome, email, pais, data_nascimento):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "update usuario set nome_usuario = %s, email = %s, pais = %s, data_nascimento = %s "
        "where id_usuario = %s",
        (nome, email, pais, data_nascimento or None, id)
    )
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0

def atualizar_senha(id, senha):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "update usuario set senha_hash = %s where id_usuario = %s",
        (criptografar(senha), id)
    )
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0

def excluir_usuario(id):
    # só exclui se não houver compras/avaliações/jogos na biblioteca (senão o banco recusa)
    con = conexao()
    cursor = con.cursor()
    try:
        cursor.execute("delete from biblioteca where id_usuario = %s", (id,))
        cursor.execute("delete from usuario where id_usuario = %s", (id,))
        linhas_afetadas = cursor.rowcount
        con.commit()
        return linhas_afetadas > 0
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()

def login(email, senha):
    con = conexao()
    cursor = con.cursor()
    cursor.execute("select * from usuario where email = %s", (email,))
    usuario = cursor.fetchone()
    con.close()
    # colunas: 0=id, 1=nome, 2=email, 3=senha_hash, 4=pais, 5=nascimento, 6=cadastro
    if usuario and checar_senha(senha, usuario[3]):
        return usuario
    return None
