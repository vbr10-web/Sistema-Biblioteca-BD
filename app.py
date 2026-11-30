import tkinter as tk
from tkinter import ttk, messagebox
from mysql.connector import Error
from database import BibliotecaDB

CORES = {
    "bg_principal": "#F3F3F3",
    "bg_card": "#FFFFFF",
    "sidebar": "#1D1D1D",
    "texto_escuro": "#1D1D1D",
    "texto_suave": "#666666",
    "texto_claro": "#FFFFFF",
    "borda": "#CCCCCC",
    "azul": "#0078D7",
    "azul_escuro": "#005A9E",
    "verde": "#107C10",
    "verde_claro": "#60A917",
    "laranja": "#D83B01",
    "roxo": "#5C2D91",
    "teal": "#008272",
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


# ==============================================================================
# TELA DE LOGIN (METRO UI)
# ==============================================================================
class TelaLoginMetro(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Login - Biblioteca Metro")
        self.geometry("440x500")
        self.resizable(False, False)
        self.configure(bg=CORES["sidebar"])

        self.db = BibliotecaDB()
        self.usuario_autenticado = None

        self._centralizar_janela(440, 500)
        self._construir_interface()

    def _centralizar_janela(self, largura, altura):
        x = (self.winfo_screenwidth() // 2) - (largura // 2)
        y = (self.winfo_screenheight() // 2) - (altura // 2)
        self.geometry(f"{largura}x{altura}+{x}+{y}")

    def _construir_interface(self):
        header = tk.Frame(self, bg=CORES["azul"], height=120)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header, text="BIBLIOTECA METRO",
            bg=CORES["azul"], fg=CORES["texto_claro"],
            font=("Segoe UI", 18, "bold")
        ).pack(anchor="w", padx=35, pady=(28, 2))

        tk.Label(
            header, text="Sistema de gerenciamento de biblioteca escolar",
            bg=CORES["azul"], fg="#E1EFFA",
            font=("Segoe UI", 10)
        ).pack(anchor="w", padx=35)

        corpo = tk.Frame(self, bg=CORES["sidebar"], padx=35, pady=30)
        corpo.pack(fill="both", expand=True)

        tk.Label(
            corpo, text="Entrar", font=("Segoe UI Light", 20),
            bg=CORES["sidebar"], fg=CORES["texto_claro"]
        ).pack(anchor="w", pady=(0, 20))

        tk.Label(
            corpo, text="Usuário", font=FONTES["corpo_bold"],
            bg=CORES["sidebar"], fg="#CCCCCC"
        ).pack(anchor="w", pady=(0, 4))

        self.ent_usuario = tk.Entry(
            corpo, font=("Segoe UI", 11), bg="#2D2D2D", fg="white",
            insertbackground="white", relief="flat", highlightthickness=1,
            highlightbackground="#444444", highlightcolor=CORES["azul"]
        )
        self.ent_usuario.pack(fill="x", ipady=7, pady=(0, 16))
        self.ent_usuario.focus()

        tk.Label(
            corpo, text="Senha", font=FONTES["corpo_bold"],
            bg=CORES["sidebar"], fg="#CCCCCC"
        ).pack(anchor="w", pady=(0, 4))

        self.ent_senha = tk.Entry(
            corpo, font=("Segoe UI", 11), show="•", bg="#2D2D2D", fg="white",
            insertbackground="white", relief="flat", highlightthickness=1,
            highlightbackground="#444444", highlightcolor=CORES["azul"]
        )
        self.ent_senha.pack(fill="x", ipady=7, pady=(0, 10))

        self.lbl_erro = tk.Label(
            corpo, text="", font=("Segoe UI", 9, "bold"),
            bg=CORES["sidebar"], fg="#FF6B6B"
        )
        self.lbl_erro.pack(anchor="w", pady=(0, 15))

        btn_entrar = tk.Button(
            corpo, text="ACESSAR SISTEMA", font=FONTES["corpo_bold"],
            bg=CORES["azul"], fg="white",
            activebackground=CORES["azul_escuro"], activeforeground="white",
            relief="flat", bd=0, pady=11, cursor="hand2",
            command=self._fazer_login
        )
        btn_entrar.pack(fill="x")

        self.bind("<Return>", lambda e: self._fazer_login())

    def _fazer_login(self):
        usuario = self.ent_usuario.get().strip()
        senha = self.ent_senha.get().strip()

        if not usuario or not senha:
            self.lbl_erro.config(text="Preencha usuário e senha.")
            return

        try:
            dados_usuario = self.db.autenticar_usuario(usuario, senha)
            if dados_usuario:
                self.usuario_autenticado = dados_usuario
                self.destroy()
            else:
                self.lbl_erro.config(text="Usuário ou senha incorretos.")
                self.ent_senha.delete(0, "end")
        except Error as e:
            messagebox.showerror(
                "Erro de Conexão MySQL",
                f"Falha ao conectar na porta 3333.\nVerifique se o MySQL está ativo.\n\nDetalhes: {e}"
            )


# ==============================================================================
# SISTEMA PRINCIPAL (CRUD METRO UI)
# ==============================================================================
class SistemaBibliotecaMetro(tk.Tk):
    def __init__(self, usuario_logado):
        super().__init__()
        self.usuario_logado = usuario_logado
        self.title(f"Biblioteca Metro - Operador: {self.usuario_logado[1]}")
        self.geometry("1150x680")
        self.minsize(1000, 600)
        self.configure(bg=CORES["bg_principal"])

        self.db = BibliotecaDB()
        self._configurar_estilos_ttk()
        self._construir_layout_base()
        self.mostrar_tela("dashboard")

    def _configurar_estilos_ttk(self):
        style = ttk.Style(self)
        style.theme_use("clam")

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
        style.configure("TCombobox", padding=5, font=FONTES["corpo"])

    def _construir_layout_base(self):
        self.sidebar = tk.Frame(self, bg=CORES["sidebar"], width=230)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        lbl_logo = tk.Label(
            self.sidebar, text="BIBLIOTECA\nMETRO",
            bg=CORES["azul"], fg=CORES["texto_claro"],
            font=FONTES["titulo_app"], justify="left", padx=20, pady=22, anchor="w"
        )
        lbl_logo.pack(fill="x")

        self.botoes_menu = {}
        itens_menu = [
            ("dashboard", "  Início / Painel"),
            ("emprestimos", "  Empréstimos & Devoluções"),
            ("livros", "  Cadastro de Livros"),
            ("autores", "  Cadastro de Autores"),
            ("alunos", "  Cadastro de Alunos"),
            ("usuarios", "  Cadastro de Operadores"),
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

        frame_footer = tk.Frame(self.sidebar, bg=CORES["sidebar"])
        frame_footer.pack(side="bottom", fill="x")

        tk.Label(
            frame_footer,
            text=f"Operador:\n{self.usuario_logado[1]}",
            bg=CORES["sidebar"], fg="#CCCCCC",
            font=("Segoe UI", 9, "bold"), justify="left", padx=20, pady=8
        ).pack(anchor="w")

        tk.Button(
            frame_footer, text="  Sair / Trocar Usuário",
            font=("Segoe UI", 10), bg="#2B2B2B", fg="#FF7A7A",
            activebackground=CORES["laranja"], activeforeground="white",
            relief="flat", bd=0, anchor="w", padx=20, pady=10, cursor="hand2",
            command=self._sair_para_login
        ).pack(fill="x")

        self.area_conteudo = tk.Frame(self, bg=CORES["bg_principal"])
        self.area_conteudo.pack(side="right", fill="both", expand=True, padx=25, pady=20)

    def _sair_para_login(self):
        self.destroy()
        iniciar_aplicacao()

    def mostrar_tela(self, nome_tela):
        for chave, btn in self.botoes_menu.items():
            if chave == nome_tela:
                btn.configure(bg=CORES["azul"], font=("Segoe UI", 11, "bold"))
            else:
                btn.configure(bg=CORES["sidebar"], font=("Segoe UI", 11))

        for widget in self.area_conteudo.winfo_children():
            widget.destroy()

        telas = {
            "dashboard": self._tela_dashboard,
            "livros": self._tela_livros,
            "autores": self._tela_autores,
            "alunos": self._tela_alunos,
            "emprestimos": self._tela_emprestimos,
            "usuarios": self._tela_usuarios,
        }
        telas[nome_tela]()

    # ==========================================================================
    # COMPONENTES REUTILIZÁVEIS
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
    # 1. TELA: DASHBOARD
    # ==========================================================================
    def _tela_dashboard(self):
        self._criar_cabecalho_pagina(
            "Visão Geral da Biblioteca",
            "Aqui você vê todos os dados principais da sua biblioteca!"
        )

        try:
            disp, alunos, ativos, atrasados = self.db.obter_resumo_dashboard()
            recentes = self.db.listar_emprestimos("Todos")[:10]
        except Error as e:
            messagebox.showerror("Erro SQL", f"Falha ao carregar dashboard:\n{e}")
            return

        frame_tiles = tk.Frame(self.area_conteudo, bg=CORES["bg_principal"])
        frame_tiles.pack(fill="x", pady=10)

        tiles_info = [
            ("Exemplares Disponíveis", str(disp), CORES["azul"], "livros"),
            ("Alunos Ativos", str(alunos), CORES["teal"], "alunos"),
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

            for w in (tile, lbl_num, lbl_tit):
                w.bind("<Button-1>", lambda e, d=destino: self.mostrar_tela(d))

        tk.Label(
            self.area_conteudo, text="Movimentações Recentes",
            font=FONTES["subtitulo"], bg=CORES["bg_principal"], fg=CORES["texto_escuro"]
        ).pack(anchor="w", pady=(25, 10))

        colunas = ("ID", "Livro", "Aluno", "Data Empréstimo", "Previsão Devolução", "Status")
        larguras = (50, 230, 200, 130, 140, 110)
        tree = self._criar_tabela(self.area_conteudo, colunas, larguras)

        for emp in recentes:
            tree.insert("", "end", values=(emp[0], emp[1], emp[2], emp[3], emp[4], emp[6]))

    # ==========================================================================
    # 2. TELA: LIVROS (CRUD COMPLETO)
    # ==========================================================================
    def _tela_livros(self):
        self._criar_cabecalho_pagina("Gerenciamento de Livros", "Clique em um registro da tabela para editar ou excluir")

        autores_db = self.db.listar_autores()
        mapa_autores = {f"{a[0]} - {a[1]}": a[0] for a in autores_db}
        id_selecionado = [None]

        card_form = tk.Frame(self.area_conteudo, bg=CORES["bg_card"], padx=15, pady=15)
        card_form.pack(fill="x", pady=(0, 15))
        for i in range(3):
            card_form.columnconfigure(i, weight=1)

        ent_titulo = self._criar_campo_entry(card_form, "Título do Livro *", 0, 0)

        frame_autor = tk.Frame(card_form, bg=CORES["bg_card"])
        frame_autor.grid(row=0, column=1, padx=10, pady=8, sticky="ew")
        tk.Label(frame_autor, text="Autor *", font=FONTES["corpo_bold"], bg=CORES["bg_card"]).pack(anchor="w", pady=(0, 3))
        cb_autor = ttk.Combobox(frame_autor, values=list(mapa_autores.keys()), state="readonly")
        cb_autor.pack(fill="x", ipady=3)

        ent_categoria = self._criar_campo_entry(card_form, "Categoria / Gênero", 0, 2)
        ent_isbn = self._criar_campo_entry(card_form, "ISBN (Único)", 1, 0)
        ent_qtd = self._criar_campo_entry(card_form, "Quantidade de Exemplares *", 1, 1)

        frame_btns = tk.Frame(card_form, bg=CORES["bg_card"])
        frame_btns.grid(row=1, column=2, padx=10, pady=8, sticky="se")

        def limpar_campos():
            id_selecionado[0] = None
            ent_titulo.delete(0, "end")
            cb_autor.set("")
            ent_categoria.delete(0, "end")
            ent_isbn.delete(0, "end")
            ent_qtd.delete(0, "end")

        def carregar_tabela():
            for item in tree.get_children():
                tree.delete(item)
            for row in self.db.listar_livros():
                tree.insert("", "end", values=row)

        def selecionar_registro(event):
            sel = tree.selection()
            if not sel:
                return
            vals = tree.item(sel[0], "values")
            id_selecionado[0] = vals[0]
            ent_titulo.delete(0, "end")
            ent_titulo.insert(0, vals[1])
            for k in mapa_autores:
                if k.endswith(f" - {vals[2]}"):
                    cb_autor.set(k)
                    break
            ent_categoria.delete(0, "end")
            ent_categoria.insert(0, "" if vals[3] == "-" else vals[3])
            ent_isbn.delete(0, "end")
            ent_isbn.insert(0, "" if vals[4] == "-" else vals[4])
            ent_qtd.delete(0, "end")
            ent_qtd.insert(0, vals[5])

        def salvar_livro():
            titulo = ent_titulo.get().strip()
            autor_sel = cb_autor.get()
            qtd = ent_qtd.get().strip()
            if not titulo or not autor_sel or not qtd.isdigit() or int(qtd) <= 0:
                messagebox.showwarning("Atenção", "Preencha Título, Autor e uma Quantidade maior que zero.")
                return
            try:
                self.db.inserir_livro(mapa_autores[autor_sel], titulo, ent_categoria.get().strip(), ent_isbn.get().strip(), int(qtd))
                limpar_campos()
                carregar_tabela()
                messagebox.showinfo("Sucesso", "Livro cadastrado!")
            except Error as e:
                messagebox.showerror("Erro ao Salvar", f"Erro ao cadastrar livro:\n{e}")

        def atualizar_livro():
            if not id_selecionado[0]:
                messagebox.showwarning("Atenção", "Selecione um livro na tabela para atualizar.")
                return
            titulo = ent_titulo.get().strip()
            autor_sel = cb_autor.get()
            qtd = ent_qtd.get().strip()
            if not titulo or not autor_sel or not qtd.isdigit() or int(qtd) <= 0:
                messagebox.showwarning("Atenção", "Preencha os campos obrigatórios corretamente.")
                return
            try:
                self.db.atualizar_livro(id_selecionado[0], mapa_autores[autor_sel], titulo, ent_categoria.get().strip(), ent_isbn.get().strip(), int(qtd))
                limpar_campos()
                carregar_tabela()
                messagebox.showinfo("Sucesso", "Livro atualizado!")
            except Error as e:
                messagebox.showerror("Erro ao Atualizar", f"Erro ao atualizar livro:\n{e}")

        def excluir_livro():
            if not id_selecionado[0]:
                messagebox.showwarning("Atenção", "Selecione um livro na tabela para excluir.")
                return
            if messagebox.askyesno("Confirmar Exclusão", "Deseja realmente excluir este livro?"):
                try:
                    self.db.deletar_livro(id_selecionado[0])
                    limpar_campos()
                    carregar_tabela()
                    messagebox.showinfo("Excluído", "Livro removido do banco.")
                except Error as e:
                    messagebox.showerror("Não Permitido", f"Não é possível excluir um livro que possui empréstimos registrados.\n\nDetalhes: {e}")

        self._criar_botao_metro(frame_btns, "+ Criar", CORES["azul"], salvar_livro, width=9).pack(side="left", padx=2)
        self._criar_botao_metro(frame_btns, "Atualizar", CORES["teal"], atualizar_livro, width=9).pack(side="left", padx=2)
        self._criar_botao_metro(frame_btns, "Excluir", CORES["laranja"], excluir_livro, width=9).pack(side="left", padx=2)

        colunas = ("ID", "Título", "Autor", "Categoria", "ISBN", "Total", "Disponíveis")
        larguras = (55, 240, 170, 120, 130, 75, 85)
        tree = self._criar_tabela(self.area_conteudo, colunas, larguras)
        tree.bind("<<TreeviewSelect>>", selecionar_registro)
        carregar_tabela()

    # ==========================================================================
    # 3. TELA: AUTORES (CRUD COMPLETO)
    # ==========================================================================
    def _tela_autores(self):
        self._criar_cabecalho_pagina("Gerenciamento de Autores", "Clique em um autor da tabela para editar ou excluir")
        id_selecionado = [None]

        card_form = tk.Frame(self.area_conteudo, bg=CORES["bg_card"], padx=15, pady=15)
        card_form.pack(fill="x", pady=(0, 15))
        for i in range(3):
            card_form.columnconfigure(i, weight=1)

        ent_nome = self._criar_campo_entry(card_form, "Nome Completo do Autor *", 0, 0)
        ent_nac = self._criar_campo_entry(card_form, "Nacionalidade", 0, 1)
        ent_nasc = self._criar_campo_entry(card_form, "Ano de Nascimento", 0, 2)

        frame_btns = tk.Frame(card_form, bg=CORES["bg_card"])
        frame_btns.grid(row=1, column=2, padx=10, pady=(10, 0), sticky="e")

        def limpar_campos():
            id_selecionado[0] = None
            ent_nome.delete(0, "end")
            ent_nac.delete(0, "end")
            ent_nasc.delete(0, "end")

        def carregar_tabela():
            for item in tree.get_children():
                tree.delete(item)
            for row in self.db.listar_autores():
                tree.insert("", "end", values=row)

        def selecionar_registro(event):
            sel = tree.selection()
            if not sel:
                return
            vals = tree.item(sel[0], "values")
            id_selecionado[0] = vals[0]
            ent_nome.delete(0, "end")
            ent_nome.insert(0, vals[1])
            ent_nac.delete(0, "end")
            ent_nac.insert(0, "" if vals[2] == "-" else vals[2])
            ent_nasc.delete(0, "end")
            ent_nasc.insert(0, "" if vals[3] == "-" else vals[3])

        def salvar_autor():
            nome = ent_nome.get().strip()
            if not nome:
                messagebox.showwarning("Atenção", "O nome do autor é obrigatório.")
                return
            try:
                self.db.inserir_autor(nome, ent_nac.get().strip(), ent_nasc.get().strip())
                limpar_campos()
                carregar_tabela()
                messagebox.showinfo("Sucesso", "Autor cadastrado!")
            except Error as e:
                messagebox.showerror("Erro", f"Erro ao cadastrar autor:\n{e}")

        def atualizar_autor():
            if not id_selecionado[0]:
                messagebox.showwarning("Atenção", "Selecione um autor na tabela para atualizar.")
                return
            nome = ent_nome.get().strip()
            if not nome:
                messagebox.showwarning("Atenção", "O nome do autor é obrigatório.")
                return
            try:
                self.db.atualizar_autor(id_selecionado[0], nome, ent_nac.get().strip(), ent_nasc.get().strip())
                limpar_campos()
                carregar_tabela()
                messagebox.showinfo("Sucesso", "Autor atualizado!")
            except Error as e:
                messagebox.showerror("Erro", f"Erro ao atualizar autor:\n{e}")

        def excluir_autor():
            if not id_selecionado[0]:
                messagebox.showwarning("Atenção", "Selecione um autor na tabela para excluir.")
                return
            if messagebox.askyesno("Confirmar Exclusão", "Deseja realmente excluir este autor?"):
                try:
                    self.db.deletar_autor(id_selecionado[0])
                    limpar_campos()
                    carregar_tabela()
                    messagebox.showinfo("Excluído", "Autor removido!")
                except Error as e:
                    messagebox.showerror("Não Permitido", f"Não é possível excluir um autor que possui livros cadastrados.\n\nDetalhes: {e}")

        self._criar_botao_metro(frame_btns, "+ Criar", CORES["azul"], salvar_autor, width=9).pack(side="left", padx=2)
        self._criar_botao_metro(frame_btns, "Atualizar", CORES["teal"], atualizar_autor, width=9).pack(side="left", padx=2)
        self._criar_botao_metro(frame_btns, "Excluir", CORES["laranja"], excluir_autor, width=9).pack(side="left", padx=2)

        colunas = ("ID", "Nome do Autor", "Nacionalidade", "Ano Nascimento")
        larguras = (70, 320, 200, 150)
        tree = self._criar_tabela(self.area_conteudo, colunas, larguras)
        tree.bind("<<TreeviewSelect>>", selecionar_registro)
        carregar_tabela()

    # ==========================================================================
    # 4. TELA: ALUNOS (CRUD COMPLETO)
    # ==========================================================================
    def _tela_alunos(self):
        self._criar_cabecalho_pagina("Gerenciamento de Alunos", "Clique em um aluno da tabela para editar ou excluir")
        mat_selecionada = [None]

        card_form = tk.Frame(self.area_conteudo, bg=CORES["bg_card"], padx=15, pady=15)
        card_form.pack(fill="x", pady=(0, 15))
        for i in range(3):
            card_form.columnconfigure(i, weight=1)

        ent_mat = self._criar_campo_entry(card_form, "Matrícula *", 0, 0)
        ent_nome = self._criar_campo_entry(card_form, "Nome Completo do Aluno *", 0, 1)
        ent_turma = self._criar_campo_entry(card_form, "Turma / Curso *", 0, 2)
        ent_tel = self._criar_campo_entry(card_form, "Telefone", 1, 0)

        frame_btns = tk.Frame(card_form, bg=CORES["bg_card"])
        frame_btns.grid(row=1, column=2, padx=10, pady=8, sticky="se")

        def limpar_campos():
            mat_selecionada[0] = None
            ent_mat.config(state="normal")
            ent_mat.delete(0, "end")
            ent_nome.delete(0, "end")
            ent_turma.delete(0, "end")
            ent_tel.delete(0, "end")

        def carregar_tabela():
            for item in tree.get_children():
                tree.delete(item)
            for row in self.db.listar_alunos():
                tree.insert("", "end", values=row)

        def selecionar_registro(event):
            sel = tree.selection()
            if not sel:
                return
            vals = tree.item(sel[0], "values")
            mat_selecionada[0] = vals[0]
            ent_mat.config(state="normal")
            ent_mat.delete(0, "end")
            ent_mat.insert(0, vals[0])
            ent_mat.config(state="disabled")
            ent_nome.delete(0, "end")
            ent_nome.insert(0, vals[1])
            ent_turma.delete(0, "end")
            ent_turma.insert(0, vals[2])
            ent_tel.delete(0, "end")
            ent_tel.insert(0, "" if vals[3] == "-" else vals[3])

        def salvar_aluno():
            if mat_selecionada[0]:
                limpar_campos()
                return
            mat = ent_mat.get().strip()
            nome = ent_nome.get().strip()
            turma = ent_turma.get().strip()
            if not mat or not nome or not turma:
                messagebox.showwarning("Atenção", "Preencha Matrícula, Nome e Turma.")
                return
            try:
                self.db.inserir_aluno(mat, nome, turma, ent_tel.get().strip())
                limpar_campos()
                carregar_tabela()
                messagebox.showinfo("Sucesso", "Aluno cadastrado!")
            except Error as e:
                messagebox.showerror("Erro", f"Erro ao cadastrar aluno:\n{e}")

        def atualizar_aluno():
            if not mat_selecionada[0]:
                messagebox.showwarning("Atenção", "Selecione um aluno na tabela para atualizar.")
                return
            nome = ent_nome.get().strip()
            turma = ent_turma.get().strip()
            if not nome or not turma:
                messagebox.showwarning("Atenção", "Preencha Nome e Turma.")
                return
            try:
                self.db.atualizar_aluno(mat_selecionada[0], nome, turma, ent_tel.get().strip())
                limpar_campos()
                carregar_tabela()
                messagebox.showinfo("Sucesso", "Aluno atualizado!")
            except Error as e:
                messagebox.showerror("Erro", f"Erro ao atualizar aluno:\n{e}")

        def excluir_aluno():
            if not mat_selecionada[0]:
                messagebox.showwarning("Atenção", "Selecione um aluno na tabela para excluir.")
                return
            if messagebox.askyesno("Confirmar Exclusão", "Deseja realmente excluir este aluno?"):
                try:
                    self.db.deletar_aluno(mat_selecionada[0])
                    limpar_campos()
                    carregar_tabela()
                    messagebox.showinfo("Excluído", "Aluno removido!")
                except Error as e:
                    messagebox.showerror("Não Permitido", f"Não é possível excluir um aluno com empréstimos registrados.\n\nDetalhes: {e}")

        self._criar_botao_metro(frame_btns, "+ Criar", CORES["azul"], salvar_aluno, width=9).pack(side="left", padx=2)
        self._criar_botao_metro(frame_btns, "Atualizar", CORES["teal"], atualizar_aluno, width=9).pack(side="left", padx=2)
        self._criar_botao_metro(frame_btns, "Excluir", CORES["laranja"], excluir_aluno, width=9).pack(side="left", padx=2)

        colunas = ("Matrícula", "Nome do Aluno", "Turma / Curso", "Telefone", "Situação")
        larguras = (120, 260, 220, 140, 100)
        tree = self._criar_tabela(self.area_conteudo, colunas, larguras)
        tree.bind("<<TreeviewSelect>>", selecionar_registro)
        carregar_tabela()

    # ==========================================================================
    # 5. TELA: EMPRÉSTIMOS E DEVOLUÇÕES
    # ==========================================================================
    def _tela_emprestimos(self):
        self._criar_cabecalho_pagina(
            "Empréstimos, Devoluções e Histórico",
            "Registre retiradas, dê baixa em devoluções e filtre o histórico"
        )

        card_form = tk.Frame(self.area_conteudo, bg=CORES["bg_card"], padx=15, pady=15)
        card_form.pack(fill="x", pady=(0, 12))
        for i in range(3):
            card_form.columnconfigure(i, weight=1)

        f_livro = tk.Frame(card_form, bg=CORES["bg_card"])
        f_livro.grid(row=0, column=0, padx=10, pady=5, sticky="ew")
        tk.Label(f_livro, text="Livro Disponível *", font=FONTES["corpo_bold"], bg=CORES["bg_card"]).pack(anchor="w")
        cb_livro = ttk.Combobox(f_livro, state="readonly")
        cb_livro.pack(fill="x", ipady=3, pady=(3, 0))

        f_aluno = tk.Frame(card_form, bg=CORES["bg_card"])
        f_aluno.grid(row=0, column=1, padx=10, pady=5, sticky="ew")
        tk.Label(f_aluno, text="Aluno *", font=FONTES["corpo_bold"], bg=CORES["bg_card"]).pack(anchor="w")
        cb_aluno = ttk.Combobox(f_aluno, state="readonly")
        cb_aluno.pack(fill="x", ipady=3, pady=(3, 0))

        ent_dias = self._criar_campo_entry(card_form, "Prazo (Dias) *", 0, 2)
        ent_dias.insert(0, "7")

        mapa_livros = {}
        mapa_alunos = {}

        def recarregar_combos():
            nonlocal mapa_livros, mapa_alunos
            livros = self.db.listar_livros_disponiveis()
            mapa_livros = {f"{l[0]} - {l[1]} ({l[2]} disp.)": l[0] for l in livros}
            cb_livro["values"] = list(mapa_livros.keys())
            cb_livro.set("")

            alunos = self.db.listar_alunos()
            mapa_alunos = {f"{a[0]} - {a[1]}": a[0] for a in alunos if a[4] == "Ativo"}
            cb_aluno["values"] = list(mapa_alunos.keys())
            cb_aluno.set("")

        recarregar_combos()

        barra_acoes = tk.Frame(self.area_conteudo, bg=CORES["bg_principal"])
        barra_acoes.pack(fill="x", pady=(0, 10))

        def atualizar_tabela(filtro="Todos"):
            for item in tree.get_children():
                tree.delete(item)
            for emp in self.db.listar_emprestimos(filtro):
                tree.insert("", "end", values=emp)

        def registrar_emprestimo():
            livro_sel = cb_livro.get()
            aluno_sel = cb_aluno.get()
            dias = ent_dias.get().strip()

            if not livro_sel or not aluno_sel or not dias.isdigit() or int(dias) <= 0:
                messagebox.showwarning("Atenção", "Selecione um Livro, um Aluno e informe um prazo válido.")
                return

            try:
                self.db.registrar_emprestimo(mapa_livros[livro_sel], mapa_alunos[aluno_sel], int(dias))
                recarregar_combos()
                atualizar_tabela(cb_filtro.get())
                messagebox.showinfo("Sucesso", "Empréstimo registrado e estoque atualizado!")
            except Error as e:
                messagebox.showerror("Erro SQL", f"Não foi possível registrar o empréstimo:\n{e}")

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
            try:
                if self.db.registrar_devolucao(id_emp):
                    recarregar_combos()
                    atualizar_tabela(cb_filtro.get())
                    messagebox.showinfo("Devolução Concluída", f"Devolução de '{valores[1]}' registrada e exemplar reposto!")
            except Error as e:
                messagebox.showerror("Erro SQL", f"Erro ao processar devolução:\n{e}")

        self._criar_botao_metro(barra_acoes, "+ Registrar Empréstimo", CORES["azul"], registrar_emprestimo, width=20).pack(side="left", padx=(0, 8))
        self._criar_botao_metro(barra_acoes, "✔ Registrar Devolução", CORES["verde"], registrar_devolucao, width=20).pack(side="left")

        tk.Label(barra_acoes, text="Filtrar Histórico:", font=FONTES["corpo_bold"], bg=CORES["bg_principal"]).pack(side="right", padx=(10, 5))
        cb_filtro = ttk.Combobox(barra_acoes, values=["Todos", "Em Aberto", "Atrasado", "Devolvido"], state="readonly", width=15)
        cb_filtro.set("Todos")
        cb_filtro.pack(side="right")
        cb_filtro.bind("<<ComboboxSelected>>", lambda e: atualizar_tabela(cb_filtro.get()))

        colunas = ("ID", "Livro", "Aluno", "Retirada", "Prev. Devolução", "Data Devolução", "Status")
        larguras = (50, 210, 190, 105, 115, 115, 100)
        tree = self._criar_tabela(self.area_conteudo, colunas, larguras)
        atualizar_tabela()

    # ==========================================================================
    # 6. TELA: OPERADORES / USUÁRIOS DO SISTEMA (CRUD COMPLETO)
    # ==========================================================================
    def _tela_usuarios(self):
        self._criar_cabecalho_pagina(
            "Gerenciamento de Operadores",
            "Cadastre novos usuários de acesso ao sistema (deixe a senha em branco ao editar para mantê-la)"
        )
        id_selecionado = [None]

        card_form = tk.Frame(self.area_conteudo, bg=CORES["bg_card"], padx=15, pady=15)
        card_form.pack(fill="x", pady=(0, 15))
        for i in range(3):
            card_form.columnconfigure(i, weight=1)

        ent_nome = self._criar_campo_entry(card_form, "Nome Completo *", 0, 0)
        ent_user = self._criar_campo_entry(card_form, "Login (Usuário Único) *", 0, 1)
        ent_senha = self._criar_campo_entry(card_form, "Senha *", 0, 2)
        ent_senha.config(show="•")

        frame_btns = tk.Frame(card_form, bg=CORES["bg_card"])
        frame_btns.grid(row=1, column=2, padx=10, pady=(10, 0), sticky="e")

        def limpar_campos():
            id_selecionado[0] = None
            ent_nome.delete(0, "end")
            ent_user.delete(0, "end")
            ent_senha.delete(0, "end")

        def carregar_tabela():
            for item in tree.get_children():
                tree.delete(item)
            for row in self.db.listar_usuarios():
                tree.insert("", "end", values=row)

        def selecionar_registro(event):
            sel = tree.selection()
            if not sel:
                return
            vals = tree.item(sel[0], "values")
            id_selecionado[0] = vals[0]
            ent_nome.delete(0, "end")
            ent_nome.insert(0, vals[1])
            ent_user.delete(0, "end")
            ent_user.insert(0, vals[2])
            ent_senha.delete(0, "end")

        def salvar_usuario():
            nome = ent_nome.get().strip()
            user = ent_user.get().strip()
            senha = ent_senha.get().strip()
            if not nome or not user or not senha:
                messagebox.showwarning("Atenção", "Preencha Nome, Login e Senha.")
                return
            try:
                self.db.inserir_usuario(nome, user, senha)
                limpar_campos()
                carregar_tabela()
                messagebox.showinfo("Sucesso", "Operador cadastrado!")
            except Error as e:
                messagebox.showerror("Erro", f"Não foi possível cadastrar (verifique se o login já existe).\n\nDetalhes: {e}")

        def atualizar_usuario():
            if not id_selecionado[0]:
                messagebox.showwarning("Atenção", "Selecione um operador na tabela para atualizar.")
                return
            nome = ent_nome.get().strip()
            user = ent_user.get().strip()
            senha = ent_senha.get().strip()
            if not nome or not user:
                messagebox.showwarning("Atenção", "Nome e Login são obrigatórios.")
                return
            try:
                self.db.atualizar_usuario(id_selecionado[0], nome, user, senha)
                limpar_campos()
                carregar_tabela()
                messagebox.showinfo("Sucesso", "Operador atualizado!")
            except Error as e:
                messagebox.showerror("Erro", f"Erro ao atualizar operador:\n{e}")

        def excluir_usuario():
            if not id_selecionado[0]:
                messagebox.showwarning("Atenção", "Selecione um operador na tabela para excluir.")
                return
            if int(id_selecionado[0]) == int(self.usuario_logado[0]):
                messagebox.showwarning("Ação Bloqueada", "Você não pode excluir o operador que está logado no momento.")
                return
            if messagebox.askyesno("Confirmar Exclusão", "Deseja realmente excluir este operador?"):
                try:
                    self.db.deletar_usuario(id_selecionado[0])
                    limpar_campos()
                    carregar_tabela()
                    messagebox.showinfo("Excluído", "Operador removido!")
                except Error as e:
                    messagebox.showerror("Erro", f"Erro ao excluir operador:\n{e}")

        self._criar_botao_metro(frame_btns, "+ Criar", CORES["azul"], salvar_usuario, width=9).pack(side="left", padx=2)
        self._criar_botao_metro(frame_btns, "Atualizar", CORES["teal"], atualizar_usuario, width=9).pack(side="left", padx=2)
        self._criar_botao_metro(frame_btns, "Excluir", CORES["laranja"], excluir_usuario, width=9).pack(side="left", padx=2)

        colunas = ("ID", "Nome do Operador", "Login (Usuário)")
        larguras = (80, 350, 250)
        tree = self._criar_tabela(self.area_conteudo, colunas, larguras)
        tree.bind("<<TreeviewSelect>>", selecionar_registro)
        carregar_tabela()


# ==============================================================================
# PONTO DE ENTRADA DA APLICAÇÃO
# ==============================================================================
def iniciar_aplicacao():
    login = TelaLoginMetro()
    login.mainloop()

    if login.usuario_autenticado:
        app = SistemaBibliotecaMetro(usuario_logado=login.usuario_autenticado)
        app.mainloop()


if __name__ == "__main__":
    iniciar_aplicacao()