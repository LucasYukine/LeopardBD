import getpass
from funcoes.usuario_funcoes import (
    listar_usuarios, buscar_usuarios, inserir_usuario, atualizar_usuario,
    atualizar_senha, excluir_usuario, login
)
from funcoes.jogo_funcoes import (
    listar_jogos, buscar_jogos, inserir_jogo, atualizar_jogo, excluir_jogo
)
from funcoes.desenvolvedora_funcoes import (
    listar_desenvolvedoras, buscar_desenvolvedoras, inserir_desenvolvedora,
    atualizar_desenvolvedora, excluir_desenvolvedora
)
from funcoes.genero_funcoes import (
    listar_generos, buscar_generos, inserir_genero, atualizar_genero, excluir_genero
)
from funcoes.promocao_funcoes import (
    listar_promocoes, buscar_promocoes, inserir_promocao, atualizar_promocao, excluir_promocao
)
from funcoes.biblioteca_funcoes import buscar_biblioteca_usuario
from funcoes.biblioteca_jogo_funcoes import (
    listar_biblioteca_jogos, buscar_biblioteca_jogos, registrar_horas, excluir_biblioteca_jogo
)
from funcoes.compra_funcoes import (
    comprar, listar_compras, buscar_compras, atualizar_status, excluir_compra
)
from funcoes.item_compra_funcoes import listar_itens_compra
from funcoes.avaliacao_funcoes import (
    listar_avaliacoes_usuario, listar_avaliacoes_jogo, buscar_avaliacoes,
    inserir_avaliacao, atualizar_avaliacao, excluir_avaliacao
)
from funcoes.jogo_desenvolvedora_funcoes import (
    listar_jogo_desenvolvedora, inserir_jogo_desenvolvedora, excluir_jogo_desenvolvedora
)
from funcoes.jogo_genero_funcoes import (
    listar_jogo_genero, inserir_jogo_genero, excluir_jogo_genero
)
from funcoes.jogo_promocao_funcoes import (
    listar_jogo_promocao, inserir_jogo_promocao, excluir_jogo_promocao
)


def mostrar(registros):
    if not registros:
        print("Nenhum registro encontrado.")
    for registro in registros:
        print(registro)


def submenu_biblioteca(usuario):
    biblioteca = buscar_biblioteca_usuario(usuario[0])
    if not biblioteca:
        print("Você ainda não possui biblioteca!")
        return
    biblioteca_id = biblioteca[0]

    menu = "\n" \
    "--- Minha Biblioteca ---\n" \
    "1 - Listar Jogos\n" \
    "2 - Buscar Jogo\n" \
    "3 - Registrar Horas Jogadas\n" \
    "4 - Remover Jogo da Biblioteca\n" \
    "5 - Voltar\n" \
    "Opção: "

    while(True):
        opc = input(menu)
        try:
            if opc == "1":
                mostrar(listar_biblioteca_jogos(biblioteca_id))
            elif opc == "2":
                termo = input("Buscar por (nome do jogo): ")
                mostrar(buscar_biblioteca_jogos(biblioteca_id, termo))
            elif opc == "3":
                mostrar(listar_biblioteca_jogos(biblioteca_id))
                jogo_id = input("ID do jogo: ")
                horas = input("Horas jogadas: ").replace(",", ".")
                if registrar_horas(biblioteca_id, jogo_id, horas):
                    print("Horas registradas com sucesso!")
                else:
                    print("Jogo não encontrado na biblioteca!")
            elif opc == "4":
                jogo_id = input("ID do jogo: ")
                if excluir_biblioteca_jogo(biblioteca_id, jogo_id):
                    print("Jogo removido com sucesso!")
                else:
                    print("Jogo não encontrado na biblioteca!")
            elif opc == "5":
                break
            else:
                print("Digite uma opc válida!")
        except Exception as e:
            print("Erro:", e)


def submenu_loja(usuario):
    menu = "\n" \
    "--- Loja ---\n" \
    "1 - Listar Jogos\n" \
    "2 - Buscar Jogo\n" \
    "3 - Comprar Jogos\n" \
    "4 - Voltar\n" \
    "Opção: "

    while(True):
        opc = input(menu)
        try:
            if opc == "1":
                mostrar(listar_jogos())
            elif opc == "2":
                termo = input("Buscar por (nome, descrição, gênero ou desenvolvedora): ")
                mostrar(buscar_jogos(termo))
            elif opc == "3":
                mostrar(listar_jogos())
                ids = input("IDs dos jogos separados por vírgula: ")
                jogos_ids = [int(i) for i in ids.split(",")]
                forma = input("Forma de pagamento (Pix, Cartão, Boleto): ")
                total = comprar(usuario[0], forma, jogos_ids)
                print(f"Compra realizada com sucesso! Total: R$ {total}")
            elif opc == "4":
                break
            else:
                print("Digite uma opc válida!")
        except Exception as e:
            print("Erro:", e)


def submenu_compras(usuario):
    menu = "\n" \
    "--- Minhas Compras ---\n" \
    "1 - Listar Compras\n" \
    "2 - Buscar Compra\n" \
    "3 - Ver Itens de uma Compra\n" \
    "4 - Atualizar Status do Pagamento\n" \
    "5 - Excluir Compra\n" \
    "6 - Voltar\n" \
    "Opção: "

    while(True):
        opc = input(menu)
        try:
            if opc == "1":
                mostrar(listar_compras(usuario[0]))
            elif opc == "2":
                termo = input("Buscar por (forma de pagamento ou status): ")
                mostrar(buscar_compras(usuario[0], termo))
            elif opc == "3":
                compra_id = input("ID da compra: ")
                mostrar(listar_itens_compra(compra_id))
            elif opc == "4":
                compra_id = input("ID da compra: ")
                status = input("Novo status (Aprovado, Pendente, Cancelado): ")
                if atualizar_status(compra_id, status):
                    print("Status atualizado com sucesso!")
                else:
                    print("Compra não encontrada!")
            elif opc == "5":
                compra_id = input("ID da compra: ")
                if excluir_compra(compra_id):
                    print("Compra excluída com sucesso!")
                else:
                    print("Compra não encontrada!")
            elif opc == "6":
                break
            else:
                print("Digite uma opc válida!")
        except Exception as e:
            print("Erro:", e)


def submenu_avaliacoes(usuario):
    menu = "\n" \
    "--- Avaliações ---\n" \
    "1 - Minhas Avaliações\n" \
    "2 - Avaliações de um Jogo\n" \
    "3 - Buscar Avaliação\n" \
    "4 - Avaliar Jogo\n" \
    "5 - Atualizar Avaliação\n" \
    "6 - Excluir Avaliação\n" \
    "7 - Voltar\n" \
    "Opção: "

    while(True):
        opc = input(menu)
        try:
            if opc == "1":
                mostrar(listar_avaliacoes_usuario(usuario[0]))
            elif opc == "2":
                jogo_id = input("ID do jogo: ")
                mostrar(listar_avaliacoes_jogo(jogo_id))
            elif opc == "3":
                termo = input("Buscar por (jogo ou comentário): ")
                mostrar(buscar_avaliacoes(termo))
            elif opc == "4":
                mostrar(listar_jogos())
                jogo_id = input("ID do jogo: ")
                nota = input("Nota (0 a 10): ").replace(",", ".")
                comentario = input("Comentário: ")
                recomenda = input("Recomenda? (s/n): ").lower() == "s"
                inserir_avaliacao(usuario[0], jogo_id, nota, comentario, recomenda)
                print("Avaliação inserida com sucesso!")
            elif opc == "5":
                id = input("ID da avaliação: ")
                nota = input("Nova nota (0 a 10): ").replace(",", ".")
                comentario = input("Novo comentário: ")
                recomenda = input("Recomenda? (s/n): ").lower() == "s"
                if atualizar_avaliacao(usuario[0], id, nota, comentario, recomenda):
                    print("Avaliação atualizada com sucesso!")
                else:
                    print("Avaliação não encontrada!")
            elif opc == "6":
                id = input("ID da avaliação: ")
                if excluir_avaliacao(usuario[0], id):
                    print("Avaliação excluída com sucesso!")
                else:
                    print("Avaliação não encontrada!")
            elif opc == "7":
                break
            else:
                print("Digite uma opc válida!")
        except Exception as e:
            print("Erro:", e)


def submenu_jogos():
    menu = "\n" \
    "--- Jogos ---\n" \
    "1 - Listar Jogos\n" \
    "2 - Buscar Jogo\n" \
    "3 - Inserir Jogo\n" \
    "4 - Atualizar Jogo\n" \
    "5 - Excluir Jogo\n" \
    "6 - Voltar\n" \
    "Opção: "

    while(True):
        opc = input(menu)
        try:
            if opc == "1":
                mostrar(listar_jogos())
            elif opc == "2":
                termo = input("Buscar por (nome, descrição, gênero ou desenvolvedora): ")
                mostrar(buscar_jogos(termo))
            elif opc == "3":
                nome = input("Nome: ")
                descricao = input("Descrição: ")
                preco = input("Preço: ").replace(",", ".")
                modo = input("Modo de jogo (Singleplayer, Multiplayer, Co-op): ")
                tamanho = input("Tamanho (GB): ").replace(",", ".")
                classificacao = input("Classificação indicativa (Livre, 10, 12, 14, 16, 18): ")
                lancamento = input("Data de lançamento (AAAA-MM-DD): ")
                inserir_jogo(nome, descricao, preco, modo, tamanho, classificacao, lancamento)
                print("Jogo inserido com sucesso!")
            elif opc == "4":
                id = input("ID do jogo: ")
                nome = input("Novo nome: ")
                descricao = input("Nova descrição: ")
                preco = input("Novo preço: ").replace(",", ".")
                modo = input("Novo modo de jogo: ")
                tamanho = input("Novo tamanho (GB): ").replace(",", ".")
                classificacao = input("Nova classificação indicativa: ")
                lancamento = input("Nova data de lançamento (AAAA-MM-DD): ")
                if atualizar_jogo(id, nome, descricao, preco, modo, tamanho, classificacao, lancamento):
                    print("Jogo atualizado com sucesso!")
                else:
                    print("Jogo não encontrado!")
            elif opc == "5":
                id = input("ID do jogo: ")
                if excluir_jogo(id):
                    print("Jogo excluído com sucesso!")
                else:
                    print("Jogo não encontrado!")
            elif opc == "6":
                break
            else:
                print("Digite uma opc válida!")
        except Exception as e:
            print("Erro:", e)


def submenu_desenvolvedoras():
    menu = "\n" \
    "--- Desenvolvedoras ---\n" \
    "1 - Listar Desenvolvedoras\n" \
    "2 - Buscar Desenvolvedora\n" \
    "3 - Inserir Desenvolvedora\n" \
    "4 - Atualizar Desenvolvedora\n" \
    "5 - Excluir Desenvolvedora\n" \
    "6 - Voltar\n" \
    "Opção: "

    while(True):
        opc = input(menu)
        try:
            if opc == "1":
                mostrar(listar_desenvolvedoras())
            elif opc == "2":
                termo = input("Buscar por (nome ou país): ")
                mostrar(buscar_desenvolvedoras(termo))
            elif opc == "3":
                nome = input("Nome: ")
                site = input("Site: ")
                email = input("Email: ")
                pais = input("País: ")
                fundacao = input("Data de fundação (AAAA-MM-DD): ")
                inserir_desenvolvedora(nome, site, email, pais, fundacao)
                print("Desenvolvedora inserida com sucesso!")
            elif opc == "4":
                id = input("ID da desenvolvedora: ")
                nome = input("Novo nome: ")
                site = input("Novo site: ")
                email = input("Novo email: ")
                pais = input("Novo país: ")
                fundacao = input("Nova data de fundação (AAAA-MM-DD): ")
                if atualizar_desenvolvedora(id, nome, site, email, pais, fundacao):
                    print("Desenvolvedora atualizada com sucesso!")
                else:
                    print("Desenvolvedora não encontrada!")
            elif opc == "5":
                id = input("ID da desenvolvedora: ")
                if excluir_desenvolvedora(id):
                    print("Desenvolvedora excluída com sucesso!")
                else:
                    print("Desenvolvedora não encontrada!")
            elif opc == "6":
                break
            else:
                print("Digite uma opc válida!")
        except Exception as e:
            print("Erro:", e)


def submenu_generos():
    menu = "\n" \
    "--- Gêneros ---\n" \
    "1 - Listar Gêneros\n" \
    "2 - Buscar Gênero\n" \
    "3 - Inserir Gênero\n" \
    "4 - Atualizar Gênero\n" \
    "5 - Excluir Gênero\n" \
    "6 - Voltar\n" \
    "Opção: "

    while(True):
        opc = input(menu)
        try:
            if opc == "1":
                mostrar(listar_generos())
            elif opc == "2":
                termo = input("Buscar por: ")
                mostrar(buscar_generos(termo))
            elif opc == "3":
                nome = input("Nome: ")
                descricao = input("Descrição: ")
                inserir_genero(nome, descricao)
                print("Gênero inserido com sucesso!")
            elif opc == "4":
                id = input("ID do gênero: ")
                nome = input("Novo nome: ")
                descricao = input("Nova descrição: ")
                if atualizar_genero(id, nome, descricao):
                    print("Gênero atualizado com sucesso!")
                else:
                    print("Gênero não encontrado!")
            elif opc == "5":
                id = input("ID do gênero: ")
                if excluir_genero(id):
                    print("Gênero excluído com sucesso!")
                else:
                    print("Gênero não encontrado!")
            elif opc == "6":
                break
            else:
                print("Digite uma opc válida!")
        except Exception as e:
            print("Erro:", e)


def submenu_promocoes():
    menu = "\n" \
    "--- Promoções ---\n" \
    "1 - Listar Promoções\n" \
    "2 - Buscar Promoção\n" \
    "3 - Inserir Promoção\n" \
    "4 - Atualizar Promoção\n" \
    "5 - Excluir Promoção\n" \
    "6 - Voltar\n" \
    "Opção: "

    while(True):
        opc = input(menu)
        try:
            if opc == "1":
                mostrar(listar_promocoes())
            elif opc == "2":
                termo = input("Buscar por: ")
                mostrar(buscar_promocoes(termo))
            elif opc == "3":
                nome = input("Nome: ")
                desconto = input("Desconto (%): ").replace(",", ".")
                inicio = input("Data de início (AAAA-MM-DD): ")
                fim = input("Data de fim (AAAA-MM-DD): ")
                inserir_promocao(nome, desconto, inicio, fim)
                print("Promoção inserida com sucesso!")
            elif opc == "4":
                id = input("ID da promoção: ")
                nome = input("Novo nome: ")
                desconto = input("Novo desconto (%): ").replace(",", ".")
                inicio = input("Nova data de início (AAAA-MM-DD): ")
                fim = input("Nova data de fim (AAAA-MM-DD): ")
                if atualizar_promocao(id, nome, desconto, inicio, fim):
                    print("Promoção atualizada com sucesso!")
                else:
                    print("Promoção não encontrada!")
            elif opc == "5":
                id = input("ID da promoção: ")
                if excluir_promocao(id):
                    print("Promoção excluída com sucesso!")
                else:
                    print("Promoção não encontrada!")
            elif opc == "6":
                break
            else:
                print("Digite uma opc válida!")
        except Exception as e:
            print("Erro:", e)


def submenu_vinculos():
    menu = "\n" \
    "--- Vínculos do Jogo ---\n" \
    "1 - Listar Jogo x Desenvolvedora\n" \
    "2 - Listar Jogo x Gênero\n" \
    "3 - Listar Jogo x Promoção\n" \
    "4 - Vincular Desenvolvedora\n" \
    "5 - Vincular Gênero\n" \
    "6 - Vincular Promoção\n" \
    "7 - Remover Vínculo de Desenvolvedora\n" \
    "8 - Remover Vínculo de Gênero\n" \
    "9 - Remover Vínculo de Promoção\n" \
    "10 - Voltar\n" \
    "Opção: "

    while(True):
        opc = input(menu)
        try:
            if opc == "1":
                mostrar(listar_jogo_desenvolvedora())
            elif opc == "2":
                mostrar(listar_jogo_genero())
            elif opc == "3":
                mostrar(listar_jogo_promocao())
            elif opc == "4":
                mostrar(listar_jogos())
                jogo_id = input("ID do jogo: ")
                mostrar(listar_desenvolvedoras())
                desenvolvedora_id = input("ID da desenvolvedora: ")
                inserir_jogo_desenvolvedora(jogo_id, desenvolvedora_id)
                print("Vínculo criado com sucesso!")
            elif opc == "5":
                mostrar(listar_jogos())
                jogo_id = input("ID do jogo: ")
                mostrar(listar_generos())
                genero_id = input("ID do gênero: ")
                inserir_jogo_genero(jogo_id, genero_id)
                print("Vínculo criado com sucesso!")
            elif opc == "6":
                mostrar(listar_jogos())
                jogo_id = input("ID do jogo: ")
                mostrar(listar_promocoes())
                promocao_id = input("ID da promoção: ")
                inserir_jogo_promocao(jogo_id, promocao_id)
                print("Vínculo criado com sucesso!")
            elif opc == "7":
                jogo_id = input("ID do jogo: ")
                desenvolvedora_id = input("ID da desenvolvedora: ")
                if excluir_jogo_desenvolvedora(jogo_id, desenvolvedora_id):
                    print("Vínculo removido com sucesso!")
                else:
                    print("Vínculo não encontrado!")
            elif opc == "8":
                jogo_id = input("ID do jogo: ")
                genero_id = input("ID do gênero: ")
                if excluir_jogo_genero(jogo_id, genero_id):
                    print("Vínculo removido com sucesso!")
                else:
                    print("Vínculo não encontrado!")
            elif opc == "9":
                jogo_id = input("ID do jogo: ")
                promocao_id = input("ID da promoção: ")
                if excluir_jogo_promocao(jogo_id, promocao_id):
                    print("Vínculo removido com sucesso!")
                else:
                    print("Vínculo não encontrado!")
            elif opc == "10":
                break
            else:
                print("Digite uma opc válida!")
        except Exception as e:
            print("Erro:", e)


def submenu_usuarios(usuario):
    menu = "\n" \
    "--- Usuários ---\n" \
    "1 - Listar Usuários\n" \
    "2 - Buscar Usuário\n" \
    "3 - Atualizar Meus Dados\n" \
    "4 - Alterar Minha Senha\n" \
    "5 - Excluir Minha Conta\n" \
    "6 - Voltar\n" \
    "Opção: "

    while(True):
        opc = input(menu)
        try:
            if opc == "1":
                mostrar(listar_usuarios())
            elif opc == "2":
                termo = input("Buscar por (nome ou email): ")
                mostrar(buscar_usuarios(termo))
            elif opc == "3":
                nome = input("Novo nome: ")
                email = input("Novo email: ")
                pais = input("Novo país: ")
                nascimento = input("Nova data de nascimento (AAAA-MM-DD): ")
                if atualizar_usuario(usuario[0], nome, email, pais, nascimento):
                    print("Dados atualizados com sucesso!")
                else:
                    print("Usuário não encontrado!")
            elif opc == "4":
                senha = getpass.getpass("Nova senha: ")
                if atualizar_senha(usuario[0], senha):
                    print("Senha alterada com sucesso!")
                else:
                    print("Usuário não encontrado!")
            elif opc == "5":
                if input("Digite SIM para confirmar: ") == "SIM":
                    if excluir_usuario(usuario[0]):
                        print("Conta excluída com sucesso!")
                        return True
                    else:
                        print("Usuário não encontrado!")
            elif opc == "6":
                break
            else:
                print("Digite uma opc válida!")
        except Exception as e:
            print("Erro:", e)
    return False


print("--- Leopard ---")
usuario = None
while(usuario is None):
    opc = input("\n1 - Entrar\n2 - Criar Conta\n3 - Sair\nOpção: ")
    try:
        if opc == "1":
            email = input("Email: ")
            senha = getpass.getpass("Senha: ")
            usuario = login(email, senha)
            if usuario:
                print(f"Bem-vindo, {usuario[1]}!")
            else:
                print("Email ou senha inválidos! Tente novamente.")
        elif opc == "2":
            nome = input("Nome: ")
            email = input("Email: ")
            senha = getpass.getpass("Senha: ")
            pais = input("País: ")
            nascimento = input("Data de nascimento (AAAA-MM-DD): ")
            inserir_usuario(nome, email, senha, pais, nascimento)
            print("Usuário inserido com sucesso! Agora entre com ele.")
        elif opc == "3":
            raise SystemExit
        else:
            print("Digite uma opc válida!")
    except Exception as e:
        print("Erro:", e)


menu = "\n" \
"1 - Minha Biblioteca\n" \
"2 - Loja\n" \
"3 - Minhas Compras\n" \
"4 - Avaliações\n" \
"5 - Jogos\n" \
"6 - Desenvolvedoras\n" \
"7 - Gêneros\n" \
"8 - Promoções\n" \
"9 - Vínculos do Jogo\n" \
"10 - Usuários\n" \
"11 - Sair\n" \
"Opção: "

while(True):

    opc = input(menu)
    if opc == "1":
        submenu_biblioteca(usuario)
    elif opc == "2":
        submenu_loja(usuario)
    elif opc == "3":
        submenu_compras(usuario)
    elif opc == "4":
        submenu_avaliacoes(usuario)
    elif opc == "5":
        submenu_jogos()
    elif opc == "6":
        submenu_desenvolvedoras()
    elif opc == "7":
        submenu_generos()
    elif opc == "8":
        submenu_promocoes()
    elif opc == "9":
        submenu_vinculos()
    elif opc == "10":
        if submenu_usuarios(usuario):
            break
    elif opc == "11":
        break
    else:
        print("Digite uma opc válida!")
