# SISTEMA DE GERENCIAMENTO DE BIBLIOTECA
# ARQUIVO PRINCIPAL: MAIN.PY

# IMPORTACOES DOS MODULOS DO PROJETO

# Importa as funcoes carregar e salvar do arquivo arquivos.py.
# carregar() serve para ler os dados que estao salvos nos arquivos TXT.
# salvar() serve para gravar os dados nos arquivos TXT.
from arquivos import carregar, salvar


# Importa as funcoes relacionadas aos livros.
# cadastrar_livro() permite cadastrar um novo livro.
# listar_livros() mostra todos os livros cadastrados.
from livros import cadastrar_livro, listar_livros


# Importa as funcoes relacionadas aos usuarios.
# cadastrar_usuario() permite cadastrar um novo usuario.
# listar_usuarios() mostra os usuarios cadastrados.
from usuarios import cadastrar_usuario, listar_usuarios


# Importa as funcoes relacionadas aos emprestimos.
# emprestar_livro() registra o emprestimo de um livro.
# devolver_livro() registra a devolucao de um livro.
from emprestimos import emprestar_livro, devolver_livro


# Importa as funcoes responsaveis pelos relatorios.
# Essas funcoes recebem dados no formato de dicionarios.
from relatorios import (
    relatorio_disponiveis,
    relatorio_emprestados,
    relatorio_usuarios
)

# FUNCAO: MOSTRAR_MENU

def mostrar_menu():

    # A funcao print() exibe informacoes na tela.
    # O \n cria uma quebra de linha antes do titulo.
    print("\n========== BIBLIOTECA ==========")

    # Cada print apresenta uma opcao para o usuario.
    print("1 - Cadastrar livro")
    print("2 - Cadastrar usuario")
    print("3 - Emprestar livro")
    print("4 - Devolver livro")
    print("5 - Listar livros")
    print("6 - Listar usuarios")
    print("7 - Relatorios")
    print("0 - Sair")

    # Exibe a linha de fechamento do menu.
    print("================================")


# FUNCAO: MENU_RELATORIOS

# Recebe tres parametros:
# livros: lista contendo os livros cadastrados.
# emprestimos: lista contendo os emprestimos realizados.
# usuarios: lista contendo os usuarios cadastrados.
def menu_relatorios(livros, emprestimos, usuarios):


    # CONVERSAO DOS LIVROS DE LISTAS PARA DICIONARIOS

    # Cria uma lista vazia.
    # Ela recebera os livros convertidos para dicionarios.
    livros_relatorio = []

    # O for percorre todos os livros existentes na lista.
    # A variavel livro representa um registro por vez.
    for livro in livros:

        # append() adiciona um novo elemento ao final da lista.
        # Aqui adicionamos um dicionario contendo os dados do livro.
        livros_relatorio.append({

            # A chave "id" recebe o codigo do livro.
            # livro[0] representa a primeira posicao da lista.

            "id": livro[0],

            # A chave "titulo" recebe o titulo do livro.
            # livro[1] representa a segunda posicao.

            "titulo": livro[1],

            # A chave "autor" recebe o nome do autor.
            # livro[2] representa a terceira posicao.

            "autor": livro[2],

            # A chave "status" recebe a situacao do livro.
            # livro[5] representa a sexta posicao da lista.

            "status": livro[5]

        })

    # CONVERSAO DOS USUARIOS DE LISTAS PARA DICIONARIOS


    # Cria uma lista vazia para armazenar os usuarios convertidos.
    usuarios_relatorio = []

    # Percorre todos os usuarios cadastrados.
    for usuario in usuarios:

        # Cria um dicionario para cada usuario.
        usuarios_relatorio.append({

            # A chave "id" recebe a matricula do usuario.
            # usuario[0] representa a primeira posicao.

            "id": usuario[0],

            # A chave "nome" recebe o nome do usuario.
            # usuario[1] representa a segunda posicao.

            "nome": usuario[1]

        })

    # CONVERSAO DOS EMPRESTIMOS DE LISTAS PARA DICIONARIOS


    # Cria uma lista vazia para armazenar os emprestimos convertidos.
    emprestimos_relatorio = []

    # Percorre todos os emprestimos registrados.
    for emprestimo in emprestimos:

        # Adiciona um dicionario para cada emprestimo.
        emprestimos_relatorio.append({

            # Codigo do livro que foi emprestado.
            # emprestimo[0] representa a primeira posicao.

            "id_livro": emprestimo[0],

            # Matricula do usuario que pegou o livro.
            # emprestimo[1] representa a segunda posicao.

            "id_usuario": emprestimo[1],

            # Data em que o emprestimo foi realizado.
            # emprestimo[2] representa a terceira posicao.

            "data_emprestimo": emprestimo[2],

            # Data em que o livro foi devolvido.
            # emprestimo[3] representa a quarta posicao.
            # Se estiver vazia, significa que o livro continua emprestado.

            "data_devolucao": emprestimo[3]

        })

    # MENU DE ESCOLHA DOS RELATORIOS


    # Exibe o titulo do menu de relatorios.
    print("\n---------- RELATORIOS ----------")

    # Apresenta as opcoes disponiveis.
    print("1 - Livros disponiveis")
    print("2 - Livros emprestados")
    print("3 - Usuarios cadastrados")

    # input() permite que o usuario digite uma opcao.
    # O resultado e armazenado na variavel opcao.
    # strip() remove espacos desnecessarios no inicio e no final.
    opcao = input("Escolha um relatorio: ").strip()

    # VERIFICACAO DA OPCAO ESCOLHIDA

    # Se o usuario digitar 1, executa o relatorio de livros disponiveis.
    # Envia a lista de livros convertida para dicionarios.
    if opcao == "1":

        relatorio_disponiveis(livros_relatorio)

    # Se o usuario digitar 2, executa o relatorio de emprestimos.
    # Envia as tres listas convertidas para dicionarios.
    elif opcao == "2":

        relatorio_emprestados(
            livros_relatorio,
            emprestimos_relatorio,
            usuarios_relatorio
        )

    # Se o usuario digitar 3, executa o relatorio de usuarios.
    elif opcao == "3":

        relatorio_usuarios(usuarios_relatorio)

    # Se nenhuma das opcoes anteriores for escolhida,
    # apresenta uma mensagem de erro.
    else:

        print("Opcao de relatorio invalida.")


# FUNCAO PRINCIPAL: MAIN

def main():

    # CARREGAMENTO DOS DADOS

    # carregar() abre o arquivo TXT e transforma seus registros
    # em listas, utilizando o separador ";".
    #
    # Os dados sao carregados antes de o menu ser apresentado.
    # Dessa maneira, o sistema recupera os dados de execucoes anteriores.

    # Carrega todos os livros cadastrados.
    livros = carregar("livros.txt")

    # Carrega todos os usuarios cadastrados.
    usuarios = carregar("usuarios.txt")

    # Carrega todos os emprestimos registrados.
    emprestimos = carregar("emprestimos.txt")

    # REPETICAO DO MENU PRINCIPAL

    # while True cria uma repeticao infinita.
    # O menu continuara aparecendo ate que o usuario escolha sair.
    while True:

        # Chama a funcao que apresenta as opcoes principais.
        mostrar_menu()

        # Solicita ao usuario que escolha uma opcao.
        # input() recebe o valor digitado.
        # strip() remove espacos no inicio e no final.
        opcao = input("Digite uma opcao: ").strip()

        # OPCAO 1 - CADASTRAR LIVRO

        # Verifica se o usuario digitou 1.
        if opcao == "1":

            # Chama a funcao cadastrar_livro().
            # Envia a lista de livros como parametro.
            # A funcao realiza o cadastro e salva os dados no TXT.
            cadastrar_livro(livros)

        # OPCAO 2 - CADASTRAR USUARIO

        # Verifica se o usuario digitou 2.
        elif opcao == "2":

            # Chama a funcao de cadastro de usuarios.
            # A funcao adiciona o novo usuario a lista.
            cadastrar_usuario(usuarios)

            # Salva a lista atualizada de usuarios no arquivo TXT.
            # Essa operacao e necessaria porque o modulo usuarios.py
            # nao possui um comando salvar() dentro do cadastro.
            salvar("usuarios.txt", usuarios)


        # OPCAO 3 - EMPRESTAR LIVRO


        # Verifica se o usuario digitou 3.
        elif opcao == "3":

            # Chama a funcao de emprestimo.
            # Envia:
            # livros: lista dos livros cadastrados.
            # usuarios: lista dos usuarios cadastrados.
            # emprestimos: lista dos emprestimos registrados.
            #
            # A propria funcao realiza as verificacoes,
            # altera o status do livro e salva os arquivos.
            emprestar_livro(livros, usuarios, emprestimos)

        # OPCAO 4 - DEVOLVER LIVRO

        # Verifica se o usuario digitou 4.
        elif opcao == "4":

            # Chama a funcao de devolucao.
            # Envia a lista de livros e a lista de emprestimos.
            #
            # A funcao procura o emprestimo em aberto,
            # registra a data de devolucao e salva os arquivos.
            devolver_livro(livros, emprestimos)

        # OPCAO 5 - LISTAR LIVROS

        # Verifica se o usuario digitou 5.
        elif opcao == "5":

            # Chama a funcao que apresenta todos os livros.
            # Envia a lista de livros cadastrados.
            listar_livros(livros)

        # OPCAO 6 - LISTAR USUARIOS

        # Verifica se o usuario digitou 6.
        elif opcao == "6":

            # Chama a funcao que apresenta todos os usuarios.
            # Envia a lista de usuarios cadastrados.
            listar_usuarios(usuarios)

        # OPCAO 7 - RELATORIOS

        # Verifica se o usuario digitou 7.
        elif opcao == "7":

            # Chama o menu de relatorios.
            # Envia as tres listas originais.
            #
            # Dentro de menu_relatorios(), os dados sao convertidos
            # para dicionarios antes de serem enviados aos relatorios.
            menu_relatorios(livros, emprestimos, usuarios)

        # OPCAO 0 - SAIR DO SISTEMA

        # Verifica se o usuario digitou 0.
        elif opcao == "0":

            # Apresenta uma mensagem de encerramento.
            print("Sistema encerrado. Ate mais!")

            # break interrompe o while True.
            # Dessa maneira, o programa encerra a repeticao do menu.
            break
        
        # OPCAO INVALIDA

        # Se o usuario digitar qualquer opcao diferente das anteriores,
        # o programa apresenta uma mensagem de erro.
        else:

            print("Opcao invalida. Tente novamente.")


# EXECUCAO DO PROGRAMA

# Verifica se este arquivo esta sendo executado diretamente.
# Se estiver, chama a funcao principal main().
#
# Isso evita que o menu seja executado automaticamente
# quando o arquivo main.py for importado por outro modulo.

if __name__ == "__main__":

    # Inicia o sistema de gerenciamento da biblioteca.
    main()
