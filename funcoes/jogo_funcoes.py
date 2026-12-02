from config.db import conexao

# lista o jogo junto com seus gêneros e desenvolvedoras (left join: jogo sem vínculo também aparece)
SQL_LISTAGEM = (
    "select j.id_jogo, j.nome, j.descricao, j.preco, j.modo_jogo, j.tamanho_gb, "
    "j.classificacao_indicativa, j.data_lancamento, "
    "string_agg(distinct g.nome, ', ') as generos, "
    "string_agg(distinct d.nome, ', ') as desenvolvedoras "
    "from jogo j "
    "left join jogo_genero jg on jg.id_jogo = j.id_jogo "
    "left join genero g on g.id_genero = jg.id_genero "
    "left join jogo_desenvolvedora jd on jd.id_jogo = j.id_jogo "
    "left join desenvolvedora d on d.id_desenvolvedora = jd.id_desenvolvedora "
)

def listar_jogos():
    con = conexao()
    cursor = con.cursor()
    cursor.execute(SQL_LISTAGEM + "group by j.id_jogo order by j.id_jogo")
    jogos = cursor.fetchall()
    con.close()
    return jogos

def buscar_jogos(termo):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        SQL_LISTAGEM +
        "where j.nome ilike %s or j.descricao ilike %s or g.nome ilike %s or d.nome ilike %s "
        "group by j.id_jogo order by j.id_jogo",
        (f"%{termo}%", f"%{termo}%", f"%{termo}%", f"%{termo}%")
    )
    jogos = cursor.fetchall()
    con.close()
    return jogos

def inserir_jogo(nome, descricao, preco, modo_jogo, tamanho_gb, classificacao, data_lancamento):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "insert into jogo (nome, descricao, preco, modo_jogo, tamanho_gb, classificacao_indicativa, data_lancamento) "
        "values (%s, %s, %s, %s, %s, %s, %s)",
        (nome, descricao, preco, modo_jogo, tamanho_gb or None, classificacao, data_lancamento or None)
    )
    con.commit()
    con.close()

def atualizar_jogo(id, nome, descricao, preco, modo_jogo, tamanho_gb, classificacao, data_lancamento):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "update jogo set nome = %s, descricao = %s, preco = %s, modo_jogo = %s, tamanho_gb = %s, "
        "classificacao_indicativa = %s, data_lancamento = %s where id_jogo = %s",
        (nome, descricao, preco, modo_jogo, tamanho_gb or None, classificacao, data_lancamento or None, id)
    )
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0

def excluir_jogo(id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute("delete from jogo where id_jogo = %s", (id,))
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0
