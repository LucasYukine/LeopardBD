from config.db import conexao

def listar_jogo_promocao():
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select j.id_jogo, j.nome, x.id_promocao, x.nome "
        "from jogo_promocao v "
        "inner join jogo j on j.id_jogo = v.id_jogo "
        "inner join promocao x on x.id_promocao = v.id_promocao "
        "order by j.nome, x.nome"
    )
    vinculos = cursor.fetchall()
    con.close()
    return vinculos

def listar_promocoes_do_jogo(jogo_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select x.id_promocao, x.nome "
        "from jogo_promocao v "
        "inner join promocao x on x.id_promocao = v.id_promocao "
        "where v.id_jogo = %s order by x.nome",
        (jogo_id,)
    )
    registros = cursor.fetchall()
    con.close()
    return registros

def inserir_jogo_promocao(jogo_id, promocao_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "insert into jogo_promocao (id_jogo, id_promocao) values (%s, %s)",
        (jogo_id, promocao_id)
    )
    con.commit()
    con.close()

def excluir_jogo_promocao(jogo_id, promocao_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "delete from jogo_promocao where id_jogo = %s and id_promocao = %s",
        (jogo_id, promocao_id)
    )
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0
