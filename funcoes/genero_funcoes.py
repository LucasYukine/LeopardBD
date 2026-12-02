from config.db import conexao

def listar_generos():
    con = conexao()
    cursor = con.cursor()
    cursor.execute("select id_genero, nome, descricao from genero order by id_genero")
    generos = cursor.fetchall()
    con.close()
    return generos

def buscar_generos(termo):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select id_genero, nome, descricao from genero where nome ilike %s order by id_genero",
        (f"%{termo}%",)
    )
    generos = cursor.fetchall()
    con.close()
    return generos

def inserir_genero(nome, descricao):
    con = conexao()
    cursor = con.cursor()
    cursor.execute("insert into genero (nome, descricao) values (%s, %s)", (nome, descricao))
    con.commit()
    con.close()

def atualizar_genero(id, nome, descricao):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "update genero set nome = %s, descricao = %s where id_genero = %s",
        (nome, descricao, id)
    )
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0

def excluir_genero(id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute("delete from genero where id_genero = %s", (id,))
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0
