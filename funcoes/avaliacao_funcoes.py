from config.db import conexao

def listar_avaliacoes_usuario(usuario_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select a.id_avaliacao, j.nome, a.nota, a.comentario, a.recomenda, a.data_avaliacao "
        "from avaliacao a "
        "inner join jogo j on j.id_jogo = a.id_jogo "
        "where a.id_usuario = %s order by a.id_avaliacao",
        (usuario_id,)
    )
    avaliacoes = cursor.fetchall()
    con.close()
    return avaliacoes

def listar_avaliacoes_jogo(jogo_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select a.id_avaliacao, u.nome_usuario, a.nota, a.comentario, a.recomenda, a.data_avaliacao "
        "from avaliacao a "
        "inner join usuario u on u.id_usuario = a.id_usuario "
        "where a.id_jogo = %s order by a.id_avaliacao",
        (jogo_id,)
    )
    avaliacoes = cursor.fetchall()
    con.close()
    return avaliacoes

def buscar_avaliacoes(termo):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select a.id_avaliacao, u.nome_usuario, j.nome, a.nota, a.comentario, a.recomenda, a.data_avaliacao "
        "from avaliacao a "
        "inner join usuario u on u.id_usuario = a.id_usuario "
        "inner join jogo j on j.id_jogo = a.id_jogo "
        "where j.nome ilike %s or a.comentario ilike %s "
        "order by a.id_avaliacao",
        (f"%{termo}%", f"%{termo}%")
    )
    avaliacoes = cursor.fetchall()
    con.close()
    return avaliacoes

def inserir_avaliacao(usuario_id, jogo_id, nota, comentario, recomenda):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "insert into avaliacao (id_usuario, id_jogo, nota, comentario, recomenda, data_avaliacao) "
        "values (%s, %s, %s, %s, %s, current_date)",
        (usuario_id, jogo_id, nota, comentario, recomenda)
    )
    con.commit()
    con.close()

def atualizar_avaliacao(usuario_id, id, nota, comentario, recomenda):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "update avaliacao set nota = %s, comentario = %s, recomenda = %s, data_avaliacao = current_date "
        "where id_avaliacao = %s and id_usuario = %s",
        (nota, comentario, recomenda, id, usuario_id)
    )
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0

def excluir_avaliacao(usuario_id, id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "delete from avaliacao where id_avaliacao = %s and id_usuario = %s",
        (id, usuario_id)
    )
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0
