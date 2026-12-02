from config.db import conexao

def listar_bibliotecas():
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "select b.id_biblioteca, u.nome_usuario, b.data_criacao "
        "from biblioteca b "
        "inner join usuario u on u.id_usuario = b.id_usuario "
        "order by b.id_biblioteca"
    )
    bibliotecas = cursor.fetchall()
    con.close()
    return bibliotecas

def buscar_biblioteca_usuario(usuario_id):
    con = conexao()
    cursor = con.cursor()
    cursor.execute("select * from biblioteca where id_usuario = %s", (usuario_id,))
    biblioteca = cursor.fetchone()
    con.close()
    return biblioteca

def inserir_biblioteca(usuario_id):
    # normalmente a biblioteca já nasce junto com o usuário (inserir_usuario)
    con = conexao()
    cursor = con.cursor()
    cursor.execute(
        "insert into biblioteca (id_usuario, data_criacao) values (%s, current_date)",
        (usuario_id,)
    )
    con.commit()
    con.close()

def excluir_biblioteca(id):
    # só exclui se estiver vazia (sem jogos)
    con = conexao()
    cursor = con.cursor()
    cursor.execute("delete from biblioteca where id_biblioteca = %s", (id,))
    linhas_afetadas = cursor.rowcount
    con.commit()
    con.close()
    return linhas_afetadas > 0
