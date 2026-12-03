import os  # Importa funções para manipulação de caminhos e arquivos do sistema operacional
import sys  # Importa variáveis e funções relacionadas ao interpretador Python
import json  # Importa biblioteca para ler e gravar arquivos de configuração em formato JSON
import mysql.connector  # Importa o driver oficial de conexão com o banco de dados MySQL
from mysql.connector import Error  # Importa a classe de tratamento de erros do MySQL
from datetime import datetime, timedelta  # Importa classes para manipulação de datas e cálculos de prazos


def obter_caminho_config():  # Determina onde o arquivo 'config.json' deve ser salvo/lido
    if getattr(sys, "frozen", False):  # Verifica se o programa está rodando como executável empacotado (.exe)
        pasta_base = os.path.dirname(sys.executable)  # Pega a pasta onde o arquivo .exe está localizado
    else:  # Caso esteja rodando como script Python normal (.py)
        pasta_base = os.path.dirname(os.path.abspath(__file__))  # Pega a pasta onde este arquivo .py está salvo
    return os.path.join(pasta_base, "config.json")  # Junta o caminho da pasta com o nome 'config.json'


class BibliotecaDB:  # Classe que encapsula todas as operações SQL do sistema
    def __init__(self):  # Construtor executado ao instanciar BibliotecaDB
        self.arquivo_config = obter_caminho_config()  # Obtém o caminho completo do arquivo de configuração
        self.config_padrao = {  # Dicionário com as credenciais padrão do banco de dados
            "host": "127.0.0.1",           # Endereço IP local (localhost)
            "port": 3333,                  # Porta de comunicação do servidor MySQL
            "user": "root",                # Nome de usuário do banco
            "password": "admin",           # Senha do banco
            "database": "biblioteca_metro" # Nome do banco de dados (schema)
        }
        self.config = self.carregar_config()  # Carrega as configurações do arquivo JSON

    def carregar_config(self):  # Lê o arquivo 'config.json' ou cria um novo se não existir
        if not os.path.exists(self.arquivo_config):  # Se o arquivo config.json ainda não existe
            with open(self.arquivo_config, "w", encoding="utf-8") as f:  # Cria o arquivo para escrita
                json.dump(self.config_padrao, f, indent=4, ensure_ascii=False)  # Grava o JSON formatado
            return self.config_padrao.copy()  # Retorna uma cópia das configurações padrão

        try:  # Tenta ler o arquivo JSON existente
            with open(self.arquivo_config, "r", encoding="utf-8") as f:  # Abre o arquivo para leitura
                dados = json.load(f)  # Converte o conteúdo JSON em dicionário Python
                dados["port"] = int(dados.get("port", 3333))  # Garante que a porta seja um número inteiro
                return dados  # Retorna o dicionário lido
        except Exception:  # Caso o arquivo JSON esteja corrompido ou ilegível
            return self.config_padrao.copy()  # Retorna as configurações padrão como fallback

    def conectar(self):  # Abre e retorna uma nova conexão ativa com o MySQL
        self.config = self.carregar_config()  # Recarrega as configurações (permite alterar sem reiniciar)
        return mysql.connector.connect(**self.config)  # Desempacota o dicionário como parâmetros da conexão

    # ==========================================================================
    # 0. AUTENTICAÇÃO E CRUD DE USUÁRIOS (OPERADORES)
    # ==========================================================================
    def autenticar_usuario(self, usuario, senha):  # Verifica login e senha no banco
        conn = self.conectar()  # Abre conexão
        cursor = conn.cursor()  # Cria cursor para executar comandos SQL
        try:
            sql = """
                SELECT id_usuario, nome, usuario 
                FROM usuario 
                WHERE usuario = %s AND senha = %s
                LIMIT 1
            """  # Consulta parametrizada (evita SQL Injection) buscando 1 registro correspondente
            cursor.execute(sql, (usuario, senha))  # Executa a consulta passando usuário e senha
            return cursor.fetchone()  # Retorna a tupla do usuário encontrado ou None se não existir
        finally:  # Bloco executado sempre, havendo erro ou não
            cursor.close()  # Fecha o cursor
            conn.close()  # Encerra a conexão com o banco

    def listar_usuarios(self):  # Retorna todos os operadores cadastrados
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT id_usuario, nome, usuario FROM usuario ORDER BY nome")  # Busca ordenada por nome
            return cursor.fetchall()  # Retorna lista de tuplas com todos os resultados
        finally:
            cursor.close()
            conn.close()

    def inserir_usuario(self, nome, usuario, senha):  # Insere um novo operador no banco
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            sql = "INSERT INTO usuario (nome, usuario, senha) VALUES (%s, %s, %s)"  # Comando SQL de inserção
            cursor.execute(sql, (nome, usuario, senha))  # Executa com os valores informados
            conn.commit()  # Confirma e grava permanentemente a alteração no banco
        finally:
            cursor.close()
            conn.close()

    def atualizar_usuario(self, id_usuario, nome, usuario, senha):  # Atualiza dados de um operador
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            if senha:  # Se uma nova senha foi digitada, atualiza nome, login e senha
                sql = "UPDATE usuario SET nome = %s, usuario = %s, senha = %s WHERE id_usuario = %s"
                cursor.execute(sql, (nome, usuario, senha, id_usuario))
            else:  # Se a senha ficou em branco, mantém a senha atual no banco
                sql = "UPDATE usuario SET nome = %s, usuario = %s WHERE id_usuario = %s"
                cursor.execute(sql, (nome, usuario, id_usuario))
            conn.commit()  # Salva a alteração
        finally:
            cursor.close()
            conn.close()

    def deletar_usuario(self, id_usuario):  # Exclui um operador pelo ID
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM usuario WHERE id_usuario = %s", (id_usuario,))  # Deleta o registro
            conn.commit()  # Confirma a exclusão
        finally:
            cursor.close()
            conn.close()

    # ==========================================================================
    # 1. INDICADORES DO DASHBOARD
    # ==========================================================================
    def obter_resumo_dashboard(self):  # Calcula os 4 indicadores numéricos da tela inicial
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT COALESCE(SUM(quantidade_disponivel), 0) FROM livro")  # Soma livros disponíveis (0 se nulo)
            total_disponivel = cursor.fetchone()[0]  # Extrai o número da primeira coluna

            cursor.execute("SELECT COUNT(*) FROM aluno WHERE situacao = 'Ativo'")  # Conta quantos alunos estão ativos
            total_alunos = cursor.fetchone()[0]

            cursor.execute("""
                UPDATE emprestimo 
                SET status = 'Atrasado' 
                WHERE status = 'Em Aberto' AND data_prevista_devolucao < CURDATE()
            """)  # Atualiza automaticamente para 'Atrasado' os empréstimos vencidos antes de hoje
            conn.commit()  # Salva as atualizações de status

            cursor.execute("SELECT COUNT(*) FROM emprestimo WHERE status IN ('Em Aberto', 'Atrasado')")  # Conta empréstimos pendentes
            ativos = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM emprestimo WHERE status = 'Atrasado'")  # Conta apenas os atrasados
            atrasados = cursor.fetchone()[0]

            return total_disponivel, total_alunos, ativos, atrasados  # Retorna os 4 valores em uma tupla
        finally:
            cursor.close()
            conn.close()

    # ==========================================================================
    # 2. AUTORES (CRUD)
    # ==========================================================================
    def listar_autores(self):  # Lista todos os autores tratando valores nulos com '-'
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                SELECT id_autor, nome, COALESCE(nacionalidade, '-'), COALESCE(ano_nascimento, '-')
                FROM autor
                ORDER BY nome
            """)  # COALESCE substitui NULL por '-' para exibição limpa na tabela
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def inserir_autor(self, nome, nacionalidade, ano_nascimento):  # Cadastra um novo autor
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            sql = "INSERT INTO autor (nome, nacionalidade, ano_nascimento) VALUES (%s, %s, %s)"
            nac = nacionalidade if nacionalidade else None  # Converte string vazia em NULL no banco
            ano = int(ano_nascimento) if str(ano_nascimento).isdigit() else None  # Converte ano para int ou NULL
            cursor.execute(sql, (nome, nac, ano))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def atualizar_autor(self, id_autor, nome, nacionalidade, ano_nascimento):  # Atualiza dados do autor
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            sql = """
                UPDATE autor 
                SET nome = %s, nacionalidade = %s, ano_nascimento = %s
                WHERE id_autor = %s
            """
            nac = nacionalidade if nacionalidade else None
            ano = int(ano_nascimento) if str(ano_nascimento).isdigit() else None
            cursor.execute(sql, (nome, nac, ano, id_autor))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def deletar_autor(self, id_autor):  # Exclui autor pelo ID
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM autor WHERE id_autor = %s", (id_autor,))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    # ==========================================================================
    # 3. LIVROS (CRUD)
    # ==========================================================================
    def listar_livros(self):  # Lista todos os livros fazendo junção (JOIN) com a tabela de autores
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                SELECT l.id_livro, l.titulo, a.nome, COALESCE(l.categoria, '-'),
                       COALESCE(l.isbn, '-'), l.quantidade_exemplares, l.quantidade_disponivel
                FROM livro l
                INNER JOIN autor a ON l.id_autor = a.id_autor
                ORDER BY l.titulo
            """)  # Traz o nome do autor em vez de apenas o ID numérico
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def listar_livros_disponiveis(self):  # Busca apenas livros com pelo menos 1 exemplar em estoque
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                SELECT id_livro, titulo, quantidade_disponivel
                FROM livro
                WHERE quantidade_disponivel > 0
                ORDER BY titulo
            """)
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def inserir_livro(self, id_autor, titulo, categoria, isbn, qtd):  # Insere um novo livro
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            sql = """
                INSERT INTO livro (id_autor, titulo, categoria, isbn, quantidade_exemplares, quantidade_disponivel)
                VALUES (%s, %s, %s, %s, %s, %s)
            """  # Inicialmente, a quantidade disponível é igual à quantidade total cadastrada
            cat = categoria if categoria else None
            isbn_val = isbn if isbn else None
            cursor.execute(sql, (id_autor, titulo, cat, isbn_val, qtd, qtd))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def atualizar_livro(self, id_livro, id_autor, titulo, categoria, isbn, qtd_total):  # Atualiza dados do livro
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            sql = """
                UPDATE livro 
                SET id_autor = %s, titulo = %s, categoria = %s, isbn = %s, 
                    quantidade_exemplares = %s, quantidade_disponivel = %s
                WHERE id_livro = %s
            """
            cat = categoria if categoria else None
            isbn_val = isbn if isbn else None
            cursor.execute(sql, (id_autor, titulo, cat, isbn_val, qtd_total, qtd_total, id_livro))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def deletar_livro(self, id_livro):  # Remove um livro pelo ID
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM livro WHERE id_livro = %s", (id_livro,))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    # ==========================================================================
    # 4. ALUNOS (CRUD)
    # ==========================================================================
    def listar_alunos(self):  # Retorna todos os alunos ordenados por nome
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                SELECT matricula, nome, turma_curso, COALESCE(telefone, '-'), situacao
                FROM aluno
                ORDER BY nome
            """)
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def inserir_aluno(self, matricula, nome, turma_curso, telefone):  # Cadastra aluno com situação 'Ativo'
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            sql = """
                INSERT INTO aluno (matricula, nome, turma_curso, telefone, situacao)
                VALUES (%s, %s, %s, %s, 'Ativo')
            """
            tel = telefone if telefone else None
            cursor.execute(sql, (matricula, nome, turma_curso, tel))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def atualizar_aluno(self, matricula, nome, turma_curso, telefone, situacao="Ativo"):  # Atualiza dados do aluno
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            sql = """
                UPDATE aluno 
                SET nome = %s, turma_curso = %s, telefone = %s, situacao = %s
                WHERE matricula = %s
            """
            tel = telefone if telefone else None
            cursor.execute(sql, (nome, turma_curso, tel, situacao, matricula))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def deletar_aluno(self, matricula):  # Exclui aluno pela matrícula
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM aluno WHERE matricula = %s", (matricula,))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    # ==========================================================================
    # 5. EMPRÉSTIMOS E DEVOLUÇÕES
    # ==========================================================================
    def listar_emprestimos(self, filtro_status="Todos"):  # Lista empréstimos com nomes de livro/aluno e datas formatadas
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            sql = """
                SELECT e.id_emprestimo, l.titulo, al.nome,
                       DATE_FORMAT(e.data_emprestimo, '%d/%m/%Y'),
                       DATE_FORMAT(e.data_prevista_devolucao, '%d/%m/%Y'),
                       COALESCE(DATE_FORMAT(e.data_devolucao, '%d/%m/%Y'), '-'),
                       e.status
                FROM emprestimo e
                INNER JOIN livro l ON e.id_livro = l.id_livro
                INNER JOIN aluno al ON e.matricula = al.matricula
            """  # DATE_FORMAT converte datas do padrão americano (YYYY-MM-DD) para brasileiro (DD/MM/YYYY)
            params = ()  # Tupla vazia de parâmetros inicialmente
            if filtro_status != "Todos":  # Se um filtro específico foi escolhido
                sql += " WHERE e.status = %s"  # Adiciona cláusula WHERE à consulta
                params = (filtro_status,)  # Define o parâmetro do filtro

            sql += " ORDER BY e.id_emprestimo DESC"  # Ordena do empréstimo mais recente para o mais antigo
            cursor.execute(sql, params)
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def registrar_emprestimo(self, id_livro, matricula, prazo_dias):  # Cria empréstimo e decrementa estoque (transação)
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            hoje = datetime.now().date()  # Obtém a data atual do sistema
            prevista = hoje + timedelta(days=prazo_dias)  # Soma os dias de prazo para calcular a data de devolução

            sql_emp = """
                INSERT INTO emprestimo
                (id_livro, matricula, data_emprestimo, prazo_dias, data_prevista_devolucao, status)
                VALUES (%s, %s, %s, %s, %s, 'Em Aberto')
            """  # Insere o registro de empréstimo
            cursor.execute(sql_emp, (id_livro, matricula, hoje, prazo_dias, prevista))

            cursor.execute("""
                UPDATE livro
                SET quantidade_disponivel = quantidade_disponivel - 1
                WHERE id_livro = %s AND quantidade_disponivel > 0
            """, (id_livro,))  # Subtrai 1 unidade do estoque disponível do livro

            conn.commit()  # Confirma ambas as operações juntas no banco
        except Error as e:  # Se qualquer uma das duas operações falhar
            conn.rollback()  # Desfaz tudo para não deixar o estoque inconsistente
            raise e  # Repassa o erro para ser exibido na interface gráfica
        finally:
            cursor.close()
            conn.close()

    def registrar_devolucao(self, id_emprestimo):  # Finaliza o empréstimo e repõe o exemplar no estoque (transação)
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT id_livro, status FROM emprestimo WHERE id_emprestimo = %s", (id_emprestimo,))
            res = cursor.fetchone()  # Busca o ID do livro e o status atual do empréstimo
            if not res or res[1] == "Devolvido":  # Se não existir ou já estiver devolvido
                return False  # Cancela a operação retornando Falso

            id_livro = res[0]  # Obtém o ID do livro emprestado
            hoje = datetime.now().date()  # Obtém a data atual da devolução

            cursor.execute("""
                UPDATE emprestimo
                SET data_devolucao = %s, status = 'Devolvido'
                WHERE id_emprestimo = %s
            """, (hoje, id_emprestimo))  # Registra a data de entrega e altera o status para 'Devolvido'

            cursor.execute("""
                UPDATE livro
                SET quantidade_disponivel = quantidade_disponivel + 1
                WHERE id_livro = %s
            """, (id_livro,))  # Adiciona 1 unidade de volta ao estoque disponível

            conn.commit()  # Confirma ambas as operações
            return True  # Retorna Verdadeiro indicando sucesso
        except Error as e:  # Em caso de falha no meio da transação
            conn.rollback()  # Desfaz as alterações
            raise e  # Repassa o erro para a interface
        finally:
            cursor.close()
            conn.close()
