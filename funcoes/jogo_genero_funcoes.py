from config.db import conexao

def listar_jogo_genero():
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select j.id_jogo, j.nome, x.id_genero, x.nome "
        "from jogo_genero v "
        "inner join jogo j on j.id_jogo = v.id_jogo "
        "inner join genero x on x.id_genero = v.id_genero "
        "order by j.nome, x.nome"
    )
    vinculos = cursor.fetchall()
    con.close()
    return vinculos

def listar_generos_do_jogo(jogo_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select x.id_genero, x.nome "
        "from jogo_genero v "
        "inner join genero x on x.id_genero = v.id_genero "
        "where v.id_jogo = %s order by x.nome",
        (jogo_id,)
    )
    registros = cursor.fetchall()
    con.close()
    return registros

def inserir_jogo_genero(jogo_id, genero_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "insert into jogo_genero (id_jogo, id_genero) values (%s, %s)",
        (jogo_id, genero_id)
    )
    con.commit()
    con.close()

def excluir_jogo_genero(jogo_id, genero_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "delete from jogo_genero where id_jogo = %s and id_genero = %s",
        (jogo_id, genero_id)
    )
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0
