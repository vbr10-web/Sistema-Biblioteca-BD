import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta

# ==============================================================================
# PALETA DE CORES METRO UI & CONFIGURAÇÕES VISUAIS
# ==============================================================================
CORES = {
    "bg_principal": "#F3F3F3",      # Fundo claro da área de trabalho
    "bg_card": "#FFFFFF",           # Fundo dos formulários e tabelas
    "sidebar": "#1D1D1D",           # Barra lateral escura clássica Metro
    "sidebar_hover": "#333333",
    "texto_escuro": "#1D1D1D",
    "texto_suave": "#666666",
    "texto_claro": "#FFFFFF",
    "borda": "#CCCCCC",
    # Cores de destaque (Metro Accent Colors)
    "azul": "#0078D7",
    "azul_escuro": "#005A9E",
    "verde": "#107C10",
    "verde_claro": "#60A917",
    "laranja": "#D83B01",
    "roxo": "#5C2D91",
    "teal": "#008272",
    "vermelho": "#E81123"
}

FONTES = {
    "titulo_app": ("Segoe UI", 16, "bold"),
    "titulo_pagina": ("Segoe UI Light", 22),
    "subtitulo": ("Segoe UI", 12, "bold"),
    "corpo": ("Segoe UI", 10),
    "corpo_bold": ("Segoe UI", 10, "bold"),
    "tile_num": ("Segoe UI", 28, "bold"),
    "tile_texto": ("Segoe UI", 11)
}


class SistemaBibliotecaMetro(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Biblioteca Metro UI - Sistema de Gerenciamento")
        self.geometry("1150x680")
        self.minsize(1000, 600)
        self.configure(bg=CORES["bg_principal"])

        # Dados simulados em memória (serão substituídos pelo Banco de Dados)
        self._inicializar_dados_mock()
        self._configurar_estilos_ttk()
        self._construir_layout_base()

        # Abre na tela inicial (Dashboard)
        self.mostrar_tela("dashboard")

    def _inicializar_dados_mock(self):
        self.dados_autores = [
            (1, "Machado de Assis", "Brasileira", "1839"),
            (2, "Clarice Lispector", "Brasileira", "1920"),
            (3, "George Orwell", "Britânica", "1903"),
            (4, "J.R.R. Tolkien", "Britânica", "1892"),
        ]
        self.dados_livros = [
            (101, "Dom Casmurro", "Machado de Assis", "Romance", "978-8535914849", 4),
            (102, "A Hora da Estrela", "Clarice Lispector", "Ficção", "978-8520925683", 2),
            (103, "1984", "George Orwell", "Distopia", "978-8535914842", 5),
            (104, "O Hobbit", "J.R.R. Tolkien", "Fantasia", "978-8595084742", 3),
        ]
        self.dados_alunos = [
            (202601, "Ana Beatriz Silva", "3º Ano A - Informática", "(88) 99911-2233", "Ativo"),
            (202602, "Carlos Eduardo Lima", "2º Ano B - Administração", "(88) 99844-5566", "Ativo"),
            (202603, "Mariana Souza", "1º Ano A - Enfermagem", "(88) 99777-8899", "Ativo"),
        ]
        hoje = datetime.now()
        self.dados_emprestimos = [
            (1, "1984", "Ana Beatriz Silva", (hoje - timedelta(days=5)).strftime("%d/%m/%Y"),
             (hoje + timedelta(days=2)).strftime("%d/%m/%Y"), "-", "Em Aberto"),
            (2, "Dom Casmurro", "Carlos Eduardo Lima", (hoje - timedelta(days=12)).strftime("%d/%m/%Y"),
             (hoje - timedelta(days=5)).strftime("%d/%m/%Y"), "-", "Atrasado"),
            (3, "O Hobbit", "Mariana Souza", (hoje - timedelta(days=15)).strftime("%d/%m/%Y"),
             (hoje - timedelta(days=8)).strftime("%d/%m/%Y"), (hoje - timedelta(days=9)).strftime("%d/%m/%Y"), "Devolvido"),
        ]

    def _configurar_estilos_ttk(self):
        style = ttk.Style(self)
        style.theme_use("clam")

        # Estilo Flat para Treeview (Tabelas)
        style.configure(
            "Metro.Treeview",
            background=CORES["bg_card"],
            foreground=CORES["texto_escuro"],
            rowheight=32,
            fieldbackground=CORES["bg_card"],
            borderwidth=0,
            font=FONTES["corpo"]
        )
        style.configure(
            "Metro.Treeview.Heading",
            background=CORES["azul"],
            foreground=CORES["texto_claro"],
            relief="flat",
            font=FONTES["corpo_bold"],
            padding=(8, 6)
        )
        style.map("Metro.Treeview.Heading", background=[("active", CORES["azul_escuro"])])
        style.map("Metro.Treeview", background=[("selected", "#CCE4F7")], foreground=[("selected", CORES["texto_escuro"])])

        # Combobox flat
        style.configure("TCombobox", padding=5, font=FONTES["corpo"])

    def _construir_layout_base(self):
        # Barra Lateral (Menu Metro)
        self.sidebar = tk.Frame(self, bg=CORES["sidebar"], width=230)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Cabeçalho da Sidebar
        lbl_logo = tk.Label(
            self.sidebar, text="BIBLIOTECA\nMETRO SYSTEM",
            bg=CORES["azul"], fg=CORES["texto_claro"],
            font=FONTES["titulo_app"], justify="left", padx=20, pady=22, anchor="w"
        )
        lbl_logo.pack(fill="x")

        # Botões de Navegação
        self.botoes_menu = {}
        itens_menu = [
            ("dashboard", "  Início / Painel"),
            ("emprestimos", "  Empréstimos & Devoluções"),
            ("livros", "  Cadastro de Livros"),
            ("autores", "  Cadastro de Autores"),
            ("alunos", "  Cadastro de Alunos"),
        ]

        for chave, texto in itens_menu:
            btn = tk.Button(
                self.sidebar, text=texto, font=("Segoe UI", 11),
                bg=CORES["sidebar"], fg=CORES["texto_claro"],
                activebackground=CORES["azul"], activeforeground=CORES["texto_claro"],
                relief="flat", bd=0, anchor="w", padx=20, pady=14, cursor="hand2",
                command=lambda c=chave: self.mostrar_tela(c)
            )
            btn.pack(fill="x")
            self.botoes_menu[chave] = btn

        # Rodapé da Sidebar
        lbl_footer = tk.Label(
            self.sidebar, text="Modo Interface (Sem BD)\nv1.0 • Metro UI",
            bg=CORES["sidebar"], fg="#888888", font=("Segoe UI", 9), justify="left", padx=20, pady=15
        )
        lbl_footer.pack(side="bottom", anchor="w")

        # Área Principal de Conteúdo
        self.area_conteudo = tk.Frame(self, bg=CORES["bg_principal"])
        self.area_conteudo.pack(side="right", fill="both", expand=True, padx=25, pady=20)

    def mostrar_tela(self, nome_tela):
        # Atualiza destaque visual no menu lateral
        for chave, btn in self.botoes_menu.items():
            if chave == nome_tela:
                btn.configure(bg=CORES["azul"], font=("Segoe UI", 11, "bold"))
            else:
                btn.configure(bg=CORES["sidebar"], font=("Segoe UI", 11))

        # Limpa área de conteúdo
        for widget in self.area_conteudo.winfo_children():
            widget.destroy()

        # Roteamento de telas
        telas = {
            "dashboard": self._tela_dashboard,
            "livros": self._tela_livros,
            "autores": self._tela_autores,
            "alunos": self._tela_alunos,
            "emprestimos": self._tela_emprestimos,
        }
        telas[nome_tela]()

    # ==========================================================================
    # COMPONENTES REUTILIZÁVEIS (ESTILO METRO)
    # ==========================================================================
    def _criar_cabecalho_pagina(self, titulo, subtitulo=""):
        frame_top = tk.Frame(self.area_conteudo, bg=CORES["bg_principal"])
        frame_top.pack(fill="x", pady=(0, 15))

        tk.Label(
            frame_top, text=titulo, font=FONTES["titulo_pagina"],
            bg=CORES["bg_principal"], fg=CORES["texto_escuro"]
        ).pack(anchor="w")

        if subtitulo:
            tk.Label(
                frame_top, text=subtitulo, font=FONTES["corpo"],
                bg=CORES["bg_principal"], fg=CORES["texto_suave"]
            ).pack(anchor="w")

    def _criar_campo_entry(self, parent, label_text, row, col, width=25):
        frame = tk.Frame(parent, bg=CORES["bg_card"])
        frame.grid(row=row, column=col, padx=10, pady=8, sticky="ew")

        tk.Label(
            frame, text=label_text, font=FONTES["corpo_bold"],
            bg=CORES["bg_card"], fg=CORES["texto_escuro"]
        ).pack(anchor="w", pady=(0, 3))

        entry = tk.Entry(
            frame, font=FONTES["corpo"], width=width,
            relief="solid", bd=1, highlightthickness=1,
            highlightbackground=CORES["borda"], highlightcolor=CORES["azul"]
        )
        entry.pack(fill="x", ipady=4)
        return entry

    def _criar_botao_metro(self, parent, texto, cor, comando, width=16):
        return tk.Button(
            parent, text=texto, font=FONTES["corpo_bold"],
            bg=cor, fg=CORES["texto_claro"],
            activebackground=CORES["texto_escuro"], activeforeground=CORES["texto_claro"],
            relief="flat", bd=0, padx=14, pady=8, width=width, cursor="hand2",
            command=comando
        )

    def _criar_tabela(self, parent, colunas, larguras):
        frame_tabela = tk.Frame(parent, bg=CORES["bg_card"])
        frame_tabela.pack(fill="both", expand=True)

        scroll_y = ttk.Scrollbar(frame_tabela, orient="vertical")
        tree = ttk.Treeview(
            frame_tabela, columns=colunas, show="headings",
            style="Metro.Treeview", yscrollcommand=scroll_y.set
        )
        scroll_y.config(command=tree.yview)
        scroll_y.pack(side="right", fill="y")
        tree.pack(side="left", fill="both", expand=True)

        for col, larg in zip(colunas, larguras):
            tree.heading(col, text=col, anchor="w")
            tree.column(col, width=larg, anchor="w")

        return tree

    # ==========================================================================
    # 1. TELA: DASHBOARD (TILES METRO UI)
    # ==========================================================================
    def _tela_dashboard(self):
        self._criar_cabecalho_pagina(
            "Visão Geral da Biblioteca",
            "Acesso rápido aos indicadores e operações principais"
        )

        # Grid de Tiles (Blocos Coloridos)
        frame_tiles = tk.Frame(self.area_conteudo, bg=CORES["bg_principal"])
        frame_tiles.pack(fill="x", pady=10)

        total_livros = sum(l[5] for l in self.dados_livros)
        total_alunos = len(self.dados_alunos)
        ativos = sum(1 for e in self.dados_emprestimos if e[6] in ("Em Aberto", "Atrasado"))
        atrasados = sum(1 for e in self.dados_emprestimos if e[6] == "Atrasado")

        tiles_info = [
            ("Acervo (Exemplares)", str(total_livros), CORES["azul"], "livros"),
            ("Alunos Cadastrados", str(total_alunos), CORES["teal"], "alunos"),
            ("Empréstimos Ativos", str(ativos), CORES["verde_claro"], "emprestimos"),
            ("Devoluções em Atraso", str(atrasados), CORES["laranja"], "emprestimos"),
        ]

        for idx, (titulo, valor, cor, destino) in enumerate(tiles_info):
            frame_tiles.columnconfigure(idx, weight=1)
            tile = tk.Frame(frame_tiles, bg=cor, height=130, cursor="hand2")
            tile.grid(row=0, column=idx, padx=(0 if idx == 0 else 8, 8 if idx < 3 else 0), sticky="nsew")
            tile.pack_propagate(False)

            lbl_num = tk.Label(tile, text=valor, font=FONTES["tile_num"], bg=cor, fg="white")
            lbl_num.pack(anchor="w", padx=18, pady=(15, 0))

            lbl_tit = tk.Label(tile, text=titulo, font=FONTES["tile_texto"], bg=cor, fg="white")
            lbl_tit.pack(anchor="w", padx=18, pady=(0, 15))

            # Clique no tile leva para a tela correspondente
            for w in (tile, lbl_num, lbl_tit):
                w.bind("<Button-1>", lambda e, d=destino: self.mostrar_tela(d))

        # Seção inferior: Últimos Empréstimos
        tk.Label(
            self.area_conteudo, text="Movimentações Recentes de Empréstimos",
            font=FONTES["subtitulo"], bg=CORES["bg_principal"], fg=CORES["texto_escuro"]
        ).pack(anchor="w", pady=(25, 10))

        colunas = ("ID", "Livro", "Aluno", "Data Empréstimo", "Previsão Devolução", "Status")
        larguras = (50, 220, 200, 130, 140, 110)
        tree = self._criar_tabela(self.area_conteudo, colunas, larguras)

        for emp in self.dados_emprestimos:
            tree.insert("", "end", values=(emp[0], emp[1], emp[2], emp[3], emp[4], emp[6]))

    # ==========================================================================
    # 2. TELA: CADASTRO DE LIVROS
    # ==========================================================================
    def _tela_livros(self):
        self._criar_cabecalho_pagina("Gerenciamento de Livros", "Cadastre novos exemplares e consulte o acervo")

        # Card de Formulário
        card_form = tk.Frame(self.area_conteudo, bg=CORES["bg_card"], padx=15, pady=15)
        card_form.pack(fill="x", pady=(0, 15))
        for i in range(3):
            card_form.columnconfigure(i, weight=1)

        ent_titulo = self._criar_campo_entry(card_form, "Título do Livro *", 0, 0)

        # Combobox para Autor (puxando dos autores cadastrados)
        frame_autor = tk.Frame(card_form, bg=CORES["bg_card"])
        frame_autor.grid(row=0, column=1, padx=10, pady=8, sticky="ew")
        tk.Label(frame_autor, text="Autor *", font=FONTES["corpo_bold"], bg=CORES["bg_card"]).pack(anchor="w", pady=(0, 3))
        cb_autor = ttk.Combobox(frame_autor, values=[a[1] for a in self.dados_autores], state="readonly")
        cb_autor.pack(fill="x", ipady=3)

        ent_categoria = self._criar_campo_entry(card_form, "Categoria / Gênero", 0, 2)
        ent_isbn = self._criar_campo_entry(card_form, "ISBN", 1, 0)
        ent_qtd = self._criar_campo_entry(card_form, "Quantidade de Exemplares *", 1, 1)

        # Botões de Ação
        frame_btns = tk.Frame(card_form, bg=CORES["bg_card"])
        frame_btns.grid(row=1, column=2, padx=10, pady=8, sticky="se")

        def salvar_livro():
            titulo = ent_titulo.get().strip()
            autor = cb_autor.get().strip()
            qtd = ent_qtd.get().strip()
            if not titulo or not autor or not qtd.isdigit():
                messagebox.showwarning("Atenção", "Preencha Título, Autor e uma Quantidade válida.")
                return
            novo_id = len(self.dados_livros) + 101
            novo_reg = (novo_id, titulo, autor, ent_categoria.get().strip() or "Geral", ent_isbn.get().strip(), int(qtd))
            self.dados_livros.append(novo_reg)
            tree.insert("", "end", values=novo_reg)
            ent_titulo.delete(0, "end")
            ent_categoria.delete(0, "end")
            ent_isbn.delete(0, "end")
            ent_qtd.delete(0, "end")
            messagebox.showinfo("Sucesso", "Livro adicionado à lista (visualização)!")

        self._criar_botao_metro(frame_btns, "+ Salvar Livro", CORES["azul"], salvar_livro).pack(side="left", padx=4)

        # Tabela de Livros
        colunas = ("ID", "Título", "Autor", "Categoria", "ISBN", "Qtd. Disponível")
        larguras = (60, 250, 180, 130, 140, 110)
        tree = self._criar_tabela(self.area_conteudo, colunas, larguras)
        for item in self.dados_livros:
            tree.insert("", "end", values=item)

    # ==========================================================================
    # 3. TELA: CADASTRO DE AUTORES
    # ==========================================================================
    def _tela_autores(self):
        self._criar_cabecalho_pagina("Gerenciamento de Autores", "Cadastre e consulte os autores do acervo")

        card_form = tk.Frame(self.area_conteudo, bg=CORES["bg_card"], padx=15, pady=15)
        card_form.pack(fill="x", pady=(0, 15))
        for i in range(3):
            card_form.columnconfigure(i, weight=1)

        ent_nome = self._criar_campo_entry(card_form, "Nome Completo do Autor *", 0, 0)
        ent_nac = self._criar_campo_entry(card_form, "Nacionalidade", 0, 1)
        ent_nasc = self._criar_campo_entry(card_form, "Ano de Nascimento", 0, 2)

        frame_btns = tk.Frame(card_form, bg=CORES["bg_card"])
        frame_btns.grid(row=1, column=2, padx=10, pady=(10, 0), sticky="e")

        def salvar_autor():
            nome = ent_nome.get().strip()
            if not nome:
                messagebox.showwarning("Atenção", "O nome do autor é obrigatório.")
                return
            novo_id = len(self.dados_autores) + 1
            novo_reg = (novo_id, nome, ent_nac.get().strip() or "-", ent_nasc.get().strip() or "-")
            self.dados_autores.append(novo_reg)
            tree.insert("", "end", values=novo_reg)
            ent_nome.delete(0, "end")
            ent_nac.delete(0, "end")
            ent_nasc.delete(0, "end")
            messagebox.showinfo("Sucesso", "Autor cadastrado!")

        self._criar_botao_metro(frame_btns, "+ Salvar Autor", CORES["teal"], salvar_autor).pack()

        colunas = ("ID", "Nome do Autor", "Nacionalidade", "Ano Nascimento")
        larguras = (70, 320, 200, 150)
        tree = self._criar_tabela(self.area_conteudo, colunas, larguras)
        for item in self.dados_autores:
            tree.insert("", "end", values=item)

    # ==========================================================================
    # 4. TELA: CADASTRO DE ALUNOS
    # ==========================================================================
    def _tela_alunos(self):
        self._criar_cabecalho_pagina("Gerenciamento de Alunos", "Controle de leitores habilitados para empréstimo")

        card_form = tk.Frame(self.area_conteudo, bg=CORES["bg_card"], padx=15, pady=15)
        card_form.pack(fill="x", pady=(0, 15))
        for i in range(3):
            card_form.columnconfigure(i, weight=1)

        ent_mat = self._criar_campo_entry(card_form, "Matrícula *", 0, 0)
        ent_nome = self._criar_campo_entry(card_form, "Nome Completo do Aluno *", 0, 1)
        ent_turma = self._criar_campo_entry(card_form, "Turma / Curso *", 0, 2)
        ent_tel = self._criar_campo_entry(card_form, "Telefone / WhatsApp", 1, 0)

        frame_btns = tk.Frame(card_form, bg=CORES["bg_card"])
        frame_btns.grid(row=1, column=2, padx=10, pady=8, sticky="se")

        def salvar_aluno():
            mat = ent_mat.get().strip()
            nome = ent_nome.get().strip()
            turma = ent_turma.get().strip()
            if not mat or not nome or not turma:
                messagebox.showwarning("Atenção", "Preencha Matrícula, Nome e Turma.")
                return
            novo_reg = (mat, nome, turma, ent_tel.get().strip() or "-", "Ativo")
            self.dados_alunos.append(novo_reg)
            tree.insert("", "end", values=novo_reg)
            ent_mat.delete(0, "end")
            ent_nome.delete(0, "end")
            ent_turma.delete(0, "end")
            ent_tel.delete(0, "end")
            messagebox.showinfo("Sucesso", "Aluno cadastrado!")

        self._criar_botao_metro(frame_btns, "+ Salvar Aluno", CORES["roxo"], salvar_aluno).pack()

        colunas = ("Matrícula", "Nome do Aluno", "Turma / Curso", "Telefone", "Situação")
        larguras = (110, 260, 220, 140, 100)
        tree = self._criar_tabela(self.area_conteudo, colunas, larguras)
        for item in self.dados_alunos:
            tree.insert("", "end", values=item)

    # ==========================================================================
    # 5. TELA: EMPRÉSTIMOS, DEVOLUÇÕES E HISTÓRICO
    # ==========================================================================
    def _tela_emprestimos(self):
        self._criar_cabecalho_pagina(
            "Empréstimos, Devoluções e Histórico",
            "Registre retiradas, dê baixa em devoluções e filtre o histórico"
        )

        # Card: Novo Empréstimo
        card_form = tk.Frame(self.area_conteudo, bg=CORES["bg_card"], padx=15, pady=15)
        card_form.pack(fill="x", pady=(0, 12))
        for i in range(3):
            card_form.columnconfigure(i, weight=1)

        # Seleção de Livro
        f_livro = tk.Frame(card_form, bg=CORES["bg_card"])
        f_livro.grid(row=0, column=0, padx=10, pady=5, sticky="ew")
        tk.Label(f_livro, text="Selecionar Livro *", font=FONTES["corpo_bold"], bg=CORES["bg_card"]).pack(anchor="w")
        cb_livro = ttk.Combobox(f_livro, values=[l[1] for l in self.dados_livros], state="readonly")
        cb_livro.pack(fill="x", ipady=3, pady=(3, 0))

        # Seleção de Aluno
        f_aluno = tk.Frame(card_form, bg=CORES["bg_card"])
        f_aluno.grid(row=0, column=1, padx=10, pady=5, sticky="ew")
        tk.Label(f_aluno, text="Selecionar Aluno *", font=FONTES["corpo_bold"], bg=CORES["bg_card"]).pack(anchor="w")
        cb_aluno = ttk.Combobox(f_aluno, values=[a[1] for a in self.dados_alunos], state="readonly")
        cb_aluno.pack(fill="x", ipady=3, pady=(3, 0))

        # Dias de prazo
        ent_dias = self._criar_campo_entry(card_form, "Prazo (Dias)", 0, 2)
        ent_dias.insert(0, "7")

        # Barra de Ações (Novo Empréstimo, Devolver, Filtros de Histórico)
        barra_acoes = tk.Frame(self.area_conteudo, bg=CORES["bg_principal"])
        barra_acoes.pack(fill="x", pady=(0, 10))

        def atualizar_tabela(filtro="Todos"):
            for item in tree.get_children():
                tree.delete(item)
            for emp in self.dados_emprestimos:
                if filtro == "Todos" or emp[6] == filtro:
                    tree.insert("", "end", values=emp)

        def registrar_emprestimo():
            livro = cb_livro.get()
            aluno = cb_aluno.get()
            dias = ent_dias.get().strip()
            if not livro or not aluno or not dias.isdigit():
                messagebox.showwarning("Atenção", "Selecione o Livro, o Aluno e informe os dias de prazo.")
                return
            hoje = datetime.now()
            prev = hoje + timedelta(days=int(dias))
            novo_id = len(self.dados_emprestimos) + 1
            novo_emp = (
                novo_id, livro, aluno,
                hoje.strftime("%d/%m/%Y"), prev.strftime("%d/%m/%Y"),
                "-", "Em Aberto"
            )
            self.dados_emprestimos.insert(0, novo_emp)
            atualizar_tabela(cb_filtro.get())
            messagebox.showinfo("Registrado", f"Empréstimo de '{livro}' registrado para {aluno}.")

        def registrar_devolucao():
            selecionado = tree.selection()
            if not selecionado:
                messagebox.showwarning("Atenção", "Selecione um empréstimo na tabela abaixo para registrar a devolução.")
                return
            valores = tree.item(selecionado[0], "values")
            if valores[6] == "Devolvido":
                messagebox.showinfo("Aviso", "Este livro já consta como devolvido.")
                return

            id_emp = int(valores[0])
            hoje_str = datetime.now().strftime("%d/%m/%Y")

            for idx, emp in enumerate(self.dados_emprestimos):
                if emp[0] == id_emp:
                    self.dados_emprestimos[idx] = (
                        emp[0], emp[1], emp[2], emp[3], emp[4], hoje_str, "Devolvido"
                    )
                    break

            atualizar_tabela(cb_filtro.get())
            messagebox.showinfo("Devolução Concluída", f"Devolução do livro '{valores[1]}' confirmada!")

        self._criar_botao_metro(barra_acoes, "+ Registrar Empréstimo", CORES["azul"], registrar_emprestimo, width=20).pack(side="left", padx=(0, 8))
        self._criar_botao_metro(barra_acoes, "✔ Registrar Devolução", CORES["verde"], registrar_devolucao, width=20).pack(side="left")

        # Filtro do Histórico à direita
        tk.Label(barra_acoes, text="Filtrar Histórico:", font=FONTES["corpo_bold"], bg=CORES["bg_principal"]).pack(side="right", padx=(10, 5))
        cb_filtro = ttk.Combobox(barra_acoes, values=["Todos", "Em Aberto", "Atrasado", "Devolvido"], state="readonly", width=15)
        cb_filtro.set("Todos")
        cb_filtro.pack(side="right")
        cb_filtro.bind("<<ComboboxSelected>>", lambda e: atualizar_tabela(cb_filtro.get()))

        # Tabela de Empréstimos / Histórico
        colunas = ("ID", "Livro", "Aluno", "Retirada", "Prev. Devolução", "Data Devolução", "Status")
        larguras = (50, 210, 190, 105, 115, 115, 100)
        tree = self._criar_tabela(self.area_conteudo, colunas, larguras)
        atualizar_tabela()


if __name__ == "__main__":
    app = SistemaBibliotecaMetro()
    app.mainloop()C o m m i t   I n i c i a l  
 