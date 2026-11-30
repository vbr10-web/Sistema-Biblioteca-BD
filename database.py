import os
import sys
import json
import mysql.connector
from mysql.connector import Error
from datetime import datetime, timedelta


def obter_caminho_config():
    if getattr(sys, "frozen", False):
        pasta_base = os.path.dirname(sys.executable)
    else:
        pasta_base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(pasta_base, "config.json")


class BibliotecaDB:
    def __init__(self):
        self.arquivo_config = obter_caminho_config()
        self.config_padrao = {
            "host": "127.0.0.1",
            "port": 3333,
            "user": "root",
            "password": "admin",
            "database": "biblioteca_metro"
        }
        self.config = self.carregar_config()

    def carregar_config(self):
        if not os.path.exists(self.arquivo_config):
            with open(self.arquivo_config, "w", encoding="utf-8") as f:
                json.dump(self.config_padrao, f, indent=4, ensure_ascii=False)
            return self.config_padrao.copy()

        try:
            with open(self.arquivo_config, "r", encoding="utf-8") as f:
                dados = json.load(f)
                dados["port"] = int(dados.get("port", 3333))
                return dados
        except Exception:
            return self.config_padrao.copy()

    def conectar(self):
        self.config = self.carregar_config()
        return mysql.connector.connect(**self.config)

    # ==========================================================================
    # 0. AUTENTICAÇÃO E CRUD DE USUÁRIOS (OPERADORES)
    # ==========================================================================
    def autenticar_usuario(self, usuario, senha):
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            sql = """
                SELECT id_usuario, nome, usuario 
                FROM usuario 
                WHERE usuario = %s AND senha = %s
                LIMIT 1
            """
            cursor.execute(sql, (usuario, senha))
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    def listar_usuarios(self):
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT id_usuario, nome, usuario FROM usuario ORDER BY nome")
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def inserir_usuario(self, nome, usuario, senha):
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            sql = "INSERT INTO usuario (nome, usuario, senha) VALUES (%s, %s, %s)"
            cursor.execute(sql, (nome, usuario, senha))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def atualizar_usuario(self, id_usuario, nome, usuario, senha):
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            if senha:
                sql = "UPDATE usuario SET nome = %s, usuario = %s, senha = %s WHERE id_usuario = %s"
                cursor.execute(sql, (nome, usuario, senha, id_usuario))
            else:
                sql = "UPDATE usuario SET nome = %s, usuario = %s WHERE id_usuario = %s"
                cursor.execute(sql, (nome, usuario, id_usuario))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def deletar_usuario(self, id_usuario):
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM usuario WHERE id_usuario = %s", (id_usuario,))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    # ==========================================================================
    # 1. INDICADORES DO DASHBOARD
    # ==========================================================================
    def obter_resumo_dashboard(self):
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT COALESCE(SUM(quantidade_disponivel), 0) FROM livro")
            total_disponivel = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM aluno WHERE situacao = 'Ativo'")
            total_alunos = cursor.fetchone()[0]

            cursor.execute("""
                UPDATE emprestimo 
                SET status = 'Atrasado' 
                WHERE status = 'Em Aberto' AND data_prevista_devolucao < CURDATE()
            """)
            conn.commit()

            cursor.execute("SELECT COUNT(*) FROM emprestimo WHERE status IN ('Em Aberto', 'Atrasado')")
            ativos = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM emprestimo WHERE status = 'Atrasado'")
            atrasados = cursor.fetchone()[0]

            return total_disponivel, total_alunos, ativos, atrasados
        finally:
            cursor.close()
            conn.close()

    # ==========================================================================
    # 2. AUTORES (CRUD)
    # ==========================================================================
    def listar_autores(self):
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                SELECT id_autor, nome, COALESCE(nacionalidade, '-'), COALESCE(ano_nascimento, '-')
                FROM autor
                ORDER BY nome
            """)
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def inserir_autor(self, nome, nacionalidade, ano_nascimento):
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            sql = "INSERT INTO autor (nome, nacionalidade, ano_nascimento) VALUES (%s, %s, %s)"
            nac = nacionalidade if nacionalidade else None
            ano = int(ano_nascimento) if str(ano_nascimento).isdigit() else None
            cursor.execute(sql, (nome, nac, ano))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def atualizar_autor(self, id_autor, nome, nacionalidade, ano_nascimento):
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

    def deletar_autor(self, id_autor):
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
    def listar_livros(self):
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                SELECT l.id_livro, l.titulo, a.nome, COALESCE(l.categoria, '-'),
                       COALESCE(l.isbn, '-'), l.quantidade_exemplares, l.quantidade_disponivel
                FROM livro l
                INNER JOIN autor a ON l.id_autor = a.id_autor
                ORDER BY l.titulo
            """)
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def listar_livros_disponiveis(self):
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

    def inserir_livro(self, id_autor, titulo, categoria, isbn, qtd):
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            sql = """
                INSERT INTO livro (id_autor, titulo, categoria, isbn, quantidade_exemplares, quantidade_disponivel)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            cat = categoria if categoria else None
            isbn_val = isbn if isbn else None
            cursor.execute(sql, (id_autor, titulo, cat, isbn_val, qtd, qtd))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def atualizar_livro(self, id_livro, id_autor, titulo, categoria, isbn, qtd_total):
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

    def deletar_livro(self, id_livro):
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
    def listar_alunos(self):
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

    def inserir_aluno(self, matricula, nome, turma_curso, telefone):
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

    def atualizar_aluno(self, matricula, nome, turma_curso, telefone, situacao="Ativo"):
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

    def deletar_aluno(self, matricula):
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
    def listar_emprestimos(self, filtro_status="Todos"):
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
            """
            params = ()
            if filtro_status != "Todos":
                sql += " WHERE e.status = %s"
                params = (filtro_status,)

            sql += " ORDER BY e.id_emprestimo DESC"
            cursor.execute(sql, params)
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def registrar_emprestimo(self, id_livro, matricula, prazo_dias):
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            hoje = datetime.now().date()
            prevista = hoje + timedelta(days=prazo_dias)

            sql_emp = """
                INSERT INTO emprestimo
                (id_livro, matricula, data_emprestimo, prazo_dias, data_prevista_devolucao, status)
                VALUES (%s, %s, %s, %s, %s, 'Em Aberto')
            """
            cursor.execute(sql_emp, (id_livro, matricula, hoje, prazo_dias, prevista))

            cursor.execute("""
                UPDATE livro
                SET quantidade_disponivel = quantidade_disponivel - 1
                WHERE id_livro = %s AND quantidade_disponivel > 0
            """, (id_livro,))

            conn.commit()
        except Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()

    def registrar_devolucao(self, id_emprestimo):
        conn = self.conectar()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT id_livro, status FROM emprestimo WHERE id_emprestimo = %s", (id_emprestimo,))
            res = cursor.fetchone()
            if not res or res[1] == "Devolvido":
                return False

            id_livro = res[0]
            hoje = datetime.now().date()

            cursor.execute("""
                UPDATE emprestimo
                SET data_devolucao = %s, status = 'Devolvido'
                WHERE id_emprestimo = %s
            """, (hoje, id_emprestimo))

            cursor.execute("""
                UPDATE livro
                SET quantidade_disponivel = quantidade_disponivel + 1
                WHERE id_livro = %s
            """, (id_livro,))

            conn.commit()
            return True
        except Error as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()