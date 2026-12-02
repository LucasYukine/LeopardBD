from config.db import conexao

def listar_itens_compra(compra_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select ic.id_jogo, j.nome, ic.preco_pago "
        "from item_compra ic "
        "inner join jogo j on j.id_jogo = ic.id_jogo "
        "where ic.id_compra = %s "
        "order by j.nome",
        (compra_id,)
    )
    itens = cursor.fetchall()
    con.close()
    return itens

def inserir_item_compra(compra_id, jogo_id, preco_pago):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "insert into item_compra (id_compra, id_jogo, preco_pago) values (%s, %s, %s)",
        (compra_id, jogo_id, preco_pago)
    )
    con.commit()
    con.close()

def atualizar_item_compra(compra_id, jogo_id, preco_pago):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "update item_compra set preco_pago = %s where id_compra = %s and id_jogo = %s",
        (preco_pago, compra_id, jogo_id)
    )
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0

def excluir_item_compra(compra_id, jogo_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "delete from item_compra where id_compra = %s and id_jogo = %s",
        (compra_id, jogo_id)
    )
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0
