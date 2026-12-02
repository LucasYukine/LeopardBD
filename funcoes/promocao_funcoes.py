from config.db import conexao

def listar_promocoes():
    con = conexao()
    cursor = con.cursor()
    cursor.execute("select * from promocao order by id_promocao")
    promocoes = cursor.fetchall()
    con.close()
    return promocoes

def buscar_promocoes(termo):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select * from promocao where nome ilike %s order by id_promocao",
        (f"%{termo}%",)
    )
    promocoes = cursor.fetchall()
    con.close()
    return promocoes

def inserir_promocao(nome, desconto, data_inicio, data_fim):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "insert into promocao (nome, desconto, data_inicio, data_fim) values (%s, %s, %s, %s)",
        (nome, desconto, data_inicio, data_fim)
    )
    con.commit()
    con.close()

def atualizar_promocao(id, nome, desconto, data_inicio, data_fim):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "update promocao set nome = %s, desconto = %s, data_inicio = %s, data_fim = %s "
        "where id_promocao = %s",
        (nome, desconto, data_inicio, data_fim, id)
    )
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0

def excluir_promocao(id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute("delete from promocao where id_promocao = %s", (id,))
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0
