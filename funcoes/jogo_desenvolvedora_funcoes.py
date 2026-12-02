from config.db import conexao

def listar_jogo_desenvolvedora():
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select j.id_jogo, j.nome, x.id_desenvolvedora, x.nome "
        "from jogo_desenvolvedora v "
        "inner join jogo j on j.id_jogo = v.id_jogo "
        "inner join desenvolvedora x on x.id_desenvolvedora = v.id_desenvolvedora "
        "order by j.nome, x.nome"
    )
    vinculos = cursor.fetchall()
    con.close()
    return vinculos

def listar_desenvolvedoras_do_jogo(jogo_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select x.id_desenvolvedora, x.nome "
        "from jogo_desenvolvedora v "
        "inner join desenvolvedora x on x.id_desenvolvedora = v.id_desenvolvedora "
        "where v.id_jogo = %s order by x.nome",
        (jogo_id,)
    )
    registros = cursor.fetchall()
    con.close()
    return registros

def inserir_jogo_desenvolvedora(jogo_id, desenvolvedora_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "insert into jogo_desenvolvedora (id_jogo, id_desenvolvedora) values (%s, %s)",
        (jogo_id, desenvolvedora_id)
    )
    con.commit()
    con.close()

def excluir_jogo_desenvolvedora(jogo_id, desenvolvedora_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "delete from jogo_desenvolvedora where id_jogo = %s and id_desenvolvedora = %s",
        (jogo_id, desenvolvedora_id)
    )
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0
