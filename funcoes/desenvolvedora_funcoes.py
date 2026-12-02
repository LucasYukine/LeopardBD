from config.db import conexao

def listar_desenvolvedoras():
    con = conexao()
    cursor = con.cursor()
    cursor.execute("select * from desenvolvedora order by id_desenvolvedora")
    desenvolvedoras = cursor.fetchall()
    con.close()
    return desenvolvedoras

def buscar_desenvolvedoras(termo):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select * from desenvolvedora where nome ilike %s or pais ilike %s order by id_desenvolvedora",
        (f"%{termo}%", f"%{termo}%")
    )
    desenvolvedoras = cursor.fetchall()
    con.close()
    return desenvolvedoras

def inserir_desenvolvedora(nome, site, email, pais, data_fundacao):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "insert into desenvolvedora (nome, site, email, pais, data_fundacao) values (%s, %s, %s, %s, %s)",
        (nome, site, email, pais, data_fundacao or None)
    )
    con.commit()
    con.close()

def atualizar_desenvolvedora(id, nome, site, email, pais, data_fundacao):
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "update desenvolvedora set nome = %s, site = %s, email = %s, pais = %s, data_fundacao = %s "
        "where id_desenvolvedora = %s",
        (nome, site, email, pais, data_fundacao or None, id)
    )
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0

def excluir_desenvolvedora(id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute("delete from desenvolvedora where id_desenvolvedora = %s", (id,))
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0
