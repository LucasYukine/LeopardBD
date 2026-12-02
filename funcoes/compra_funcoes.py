import uuid
from decimal import Decimal
from config.db import conexao

def comprar(usuario_id, forma_pagamento, jogos_ids):
    # Tudo numa transação só: se algo falhar, nada é gravado.
    # 1) calcula o preço (maior promoção ativa)  2) cria compra + itens  3) coloca na biblioteca
    con = conexao()
    cursor = con.cursor()
    try:
        cursor.execute("select id_biblioteca from biblioteca where id_usuario = %s", (usuario_id,))
        biblioteca = cursor.fetchone()
        if not biblioteca:
            raise Exception("Usuário não possui biblioteca!")
        biblioteca_id = biblioteca[0]

        itens = []
        total = Decimal("0.00")
        for jogo_id in dict.fromkeys(jogos_ids):
            cursor.execute(
                "select j.preco, coalesce(max(p.desconto), 0) "
                "from jogo j "
                "left join jogo_promocao jp on jp.id_jogo = j.id_jogo "
                "left join promocao p on p.id_promocao = jp.id_promocao "
                "and current_date between p.data_inicio and p.data_fim "
                "where j.id_jogo = %s "
                "group by j.preco",
                (jogo_id,)
            )
            linha = cursor.fetchone()
            if not linha:
                raise Exception(f"Jogo {jogo_id} não existe!")

            cursor.execute(
                "select 1 from biblioteca_jogo where id_biblioteca = %s and id_jogo = %s",
                (biblioteca_id, jogo_id)
            )
            if cursor.fetchone():
                raise Exception(f"O jogo {jogo_id} já está na sua biblioteca!")

            preco, desconto = linha
            preco_pago = (preco * (Decimal("100") - desconto) / Decimal("100")).quantize(Decimal("0.01"))
            itens.append((jogo_id, preco_pago))
            total += preco_pago

        cursor.execute(
            "insert into compra (id_usuario, data_compra, forma_pagamento, valor_total, codigo_transacao, status_pagamento) "
            "values (%s, current_timestamp, %s, %s, %s, %s) returning id_compra",
            (usuario_id, forma_pagamento, total, str(uuid.uuid4()), "Aprovado")
        )
        compra_id = cursor.fetchone()[0]

        for jogo_id, preco_pago in itens:
            cursor.execute(
                "insert into item_compra (id_compra, id_jogo, preco_pago) values (%s, %s, %s)",
                (compra_id, jogo_id, preco_pago)
            )
            cursor.execute(
                "insert into biblioteca_jogo (id_biblioteca, id_jogo, data_adicao, horas_jogadas) "
                "values (%s, %s, current_date, 0)",
                (biblioteca_id, jogo_id)
            )

        con.commit()
        return total
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()

def listar_compras(usuario_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select id_compra, data_compra, forma_pagamento, valor_total, codigo_transacao, status_pagamento "
        "from compra where id_usuario = %s order by data_compra desc",
        (usuario_id,)
    )
    compras = cursor.fetchall()
    con.close()
    return compras

def buscar_compras(usuario_id, termo):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select id_compra, data_compra, forma_pagamento, valor_total, codigo_transacao, status_pagamento "
        "from compra where id_usuario = %s and (forma_pagamento ilike %s or status_pagamento ilike %s) "
        "order by data_compra desc",
        (usuario_id, f"%{termo}%", f"%{termo}%")
    )
    compras = cursor.fetchall()
    con.close()
    return compras

def atualizar_status(id, status):
    con = conexao()
    cursor = con.cursor()
    cursor.execute("update compra set status_pagamento = %s where id_compra = %s", (status, id))
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0

def excluir_compra(id):
    # remove a compra e os itens dela (a biblioteca do usuário não muda)
    con = conexao()
    cursor = con.cursor()
    try:
        cursor.execute("delete from item_compra where id_compra = %s", (id,))
        cursor.execute("delete from compra where id_compra = %s", (id,))
        linhas_afetadas = cursor.rowcount
        con.commit()
        return linhas_afetadas > 0
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()
