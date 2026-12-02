from config.db import conexao

def listar_biblioteca_jogos(biblioteca_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select j.id_jogo, j.nome, bj.data_adicao, bj.horas_jogadas, bj.ultimo_acesso "
        "from biblioteca_jogo bj "
        "inner join jogo j on j.id_jogo = bj.id_jogo "
        "where bj.id_biblioteca = %s "
        "order by j.nome",
        (biblioteca_id,)
    )
    jogos = cursor.fetchall()
    con.close()
    return jogos

def buscar_biblioteca_jogos(biblioteca_id, termo):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select j.id_jogo, j.nome, bj.data_adicao, bj.horas_jogadas, bj.ultimo_acesso "
        "from biblioteca_jogo bj "
        "inner join jogo j on j.id_jogo = bj.id_jogo "
        "where bj.id_biblioteca = %s and j.nome ilike %s "
        "order by j.nome",
        (biblioteca_id, f"%{termo}%")
    )
    jogos = cursor.fetchall()
    con.close()
    return jogos

def inserir_biblioteca_jogo(biblioteca_id, jogo_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "insert into biblioteca_jogo (id_biblioteca, id_jogo, data_adicao, horas_jogadas) "
        "values (%s, %s, current_date, 0)",
        (biblioteca_id, jogo_id)
    )
    con.commit()
    con.close()

def registrar_horas(biblioteca_id, jogo_id, horas):
    # soma as horas jogadas e atualiza o último acesso
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "update biblioteca_jogo set horas_jogadas = horas_jogadas + %s, ultimo_acesso = current_timestamp "
        "where id_biblioteca = %s and id_jogo = %s",
        (horas, biblioteca_id, jogo_id)
    )
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0

def excluir_biblioteca_jogo(biblioteca_id, jogo_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "delete from biblioteca_jogo where id_biblioteca = %s and id_jogo = %s",
        (biblioteca_id, jogo_id)
    )
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0
