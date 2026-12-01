import tkinter as tk  # Importa a biblioteca principal de interface gráfica e a renomeia como 'tk'
from tkinter import ttk, messagebox  # Importa widgets modernos (ttk) e caixas de diálogo (messagebox)
from mysql.connector import Error  # Importa a classe de exceções específicas de erro do MySQL
from database import BibliotecaDB  # Importa a classe responsável pela comunicação com o banco de dados

# Dicionário centralizando a paleta de cores no estilo Metro UI (Windows)
CORES = {
    "bg_principal": "#F3F3F3",   # Cor de fundo cinza claro da área de conteúdo
    "bg_card": "#FFFFFF",        # Cor de fundo branca para cartões e formulários
    "sidebar": "#1D1D1D",        # Cor de fundo escura da barra lateral e tela de login
    "texto_escuro": "#1D1D1D",   # Cor padrão para textos principais
    "texto_suave": "#666666",    # Cor cinza para subtítulos e textos secundários
    "texto_claro": "#FFFFFF",    # Cor branca para textos sobre fundos escuros ou coloridos
    "borda": "#CCCCCC",          # Cor cinza clara para bordas de campos de entrada
    "azul": "#0078D7",           # Azul principal de destaque e botões primários
    "azul_escuro": "#005A9E",    # Azul mais escuro para efeito de clique/hover
    "verde": "#107C10",          # Verde escuro para ações de confirmação (ex: devolução)
    "verde_claro": "#60A917",    # Verde claro para indicadores do painel
    "laranja": "#D83B01",        # Laranja/vermelho para alertas, atrasos e exclusões
    "roxo": "#5C2D91",           # Roxo (disponível na paleta)
    "teal": "#008272",           # Verde-azulado para botões de atualização e indicadores
}

# Dicionário centralizando as configurações de fontes (família, tamanho e estilo)
FONTES = {
    "titulo_app": ("Segoe UI", 16, "bold"),     # Fonte do logotipo na barra lateral
    "titulo_pagina": ("Segoe UI Light", 22),    # Fonte grande e leve para títulos de tela
    "subtitulo": ("Segoe UI", 12, "bold"),      # Fonte para subtítulos de seção
    "corpo": ("Segoe UI", 10),                  # Fonte padrão para textos e campos
    "corpo_bold": ("Segoe UI", 10, "bold"),     # Fonte padrão em negrito para rótulos e botões
    "tile_num": ("Segoe UI", 28, "bold"),       # Fonte grande para os números dos blocos (tiles) do painel
    "tile_texto": ("Segoe UI", 11)              # Fonte para a descrição dos blocos do painel
}


# ==============================================================================
# TELA DE LOGIN (METRO UI)
# ==============================================================================
class TelaLoginMetro(tk.Tk):  # Define a janela de login herdando da janela principal do Tkinter
    def __init__(self):  # Método construtor executado ao instanciar a tela de login
        super().__init__()  # Inicializa a classe base tk.Tk
        self.title("Login - Biblioteca Metro")  # Define o título da barra superior da janela
        self.geometry("440x500")  # Define a largura (440px) e altura (500px) da janela
        self.resizable(False, False)  # Impede que o usuário redimensione a janela
        self.configure(bg=CORES["sidebar"])  # Aplica a cor escura ao fundo da janela

        self.db = BibliotecaDB()  # Instancia o objeto de conexão com o banco de dados
        self.usuario_autenticado = None  # Variável que guardará os dados do usuário após login válido

        self._centralizar_janela(440, 500)  # Chama o método para centralizar a janela no monitor
        self._construir_interface()  # Chama o método que desenha os componentes visuais na tela

    def _centralizar_janela(self, largura, altura):  # Método auxiliar para posicionar a janela no centro
        x = (self.winfo_screenwidth() // 2) - (largura // 2)  # Calcula a coordenada horizontal (X)
        y = (self.winfo_screenheight() // 2) - (altura // 2)  # Calcula a coordenada vertical (Y)
        self.geometry(f"{largura}x{altura}+{x}+{y}")  # Aplica dimensões e posição na tela

    def _construir_interface(self):  # Constrói todos os elementos visuais da tela de login
        header = tk.Frame(self, bg=CORES["azul"], height=120)  # Cria um painel azul no topo (cabeçalho)
        header.pack(fill="x")  # Posiciona o cabeçalho preenchendo toda a largura
        header.pack_propagate(False)  # Impede que o painel encolha ao tamanho dos textos internos

        tk.Label(  # Cria o rótulo com o nome principal do sistema
            header, text="BIBLIOTECA METRO",  # Texto exibido
            bg=CORES["azul"], fg=CORES["texto_claro"],  # Fundo azul e texto branco
            font=("Segoe UI", 18, "bold")  # Fonte e tamanho
        ).pack(anchor="w", padx=35, pady=(28, 2))  # Alinha à esquerda com margens internas

        tk.Label(  # Cria o rótulo de subtítulo no cabeçalho
            header, text="Sistema de gerenciamento de biblioteca escolar",  # Texto descritivo
            bg=CORES["azul"], fg="#E1EFFA",  # Fundo azul e texto azul bem claro
            font=("Segoe UI", 10)  # Fonte tamanho 10
        ).pack(anchor="w", padx=35)  # Alinha à esquerda com margem de 35px

        corpo = tk.Frame(self, bg=CORES["sidebar"], padx=35, pady=30)  # Cria o container principal escuro
        corpo.pack(fill="both", expand=True)  # Expande o container para ocupar o restante da janela

        tk.Label(  # Título da seção de formulário
            corpo, text="Entrar", font=("Segoe UI Light", 20),  # Texto e fonte
            bg=CORES["sidebar"], fg=CORES["texto_claro"]  # Cores de fundo e texto
        ).pack(anchor="w", pady=(0, 20))  # Alinha à esquerda com margem inferior de 20px

        tk.Label(  # Rótulo do campo de usuário
            corpo, text="Usuário", font=FONTES["corpo_bold"],  # Texto e fonte em negrito
            bg=CORES["sidebar"], fg="#CCCCCC"  # Fundo escuro e texto cinza claro
        ).pack(anchor="w", pady=(0, 4))  # Alinha à esquerda com pequena margem inferior

        self.ent_usuario = tk.Entry(  # Cria a caixa de texto para digitar o login
            corpo, font=("Segoe UI", 11), bg="#2D2D2D", fg="white",  # Estilo escuro com letra branca
            insertbackground="white", relief="flat", highlightthickness=1,  # Cursor branco e borda fina
            highlightbackground="#444444", highlightcolor=CORES["azul"]  # Cor da borda normal e ao focar
        )
        self.ent_usuario.pack(fill="x", ipady=7, pady=(0, 16))  # Ocupa largura total, com altura interna
        self.ent_usuario.focus()  # Coloca o cursor piscando neste campo automaticamente

        tk.Label(  # Rótulo do campo de senha
            corpo, text="Senha", font=FONTES["corpo_bold"],  # Texto e fonte
            bg=CORES["sidebar"], fg="#CCCCCC"  # Cores
        ).pack(anchor="w", pady=(0, 4))  # Alinhamento

        self.ent_senha = tk.Entry(  # Cria a caixa de texto para a senha
            corpo, font=("Segoe UI", 11), show="•", bg="#2D2D2D", fg="white",  # Oculta caracteres com '•'
            insertbackground="white", relief="flat", highlightthickness=1,  # Cursor branco e borda fina
            highlightbackground="#444444", highlightcolor=CORES["azul"]  # Cores da borda
        )
        self.ent_senha.pack(fill="x", ipady=7, pady=(0, 10))  # Posiciona ocupando toda a largura

        self.lbl_erro = tk.Label(  # Rótulo vazio reservado para exibir mensagens de erro de login
            corpo, text="", font=("Segoe UI", 9, "bold"),  # Inicia sem texto
            bg=CORES["sidebar"], fg="#FF6B6B"  # Cor vermelha clara para alertas
        )
        self.lbl_erro.pack(anchor="w", pady=(0, 15))  # Posiciona abaixo do campo senha

        btn_entrar = tk.Button(  # Cria o botão de envio do formulário
            corpo, text="ACESSAR SISTEMA", font=FONTES["corpo_bold"],  # Texto e fonte
            bg=CORES["azul"], fg="white",  # Fundo azul e texto branco
            activebackground=CORES["azul_escuro"], activeforeground="white",  # Cores ao pressionar
            relief="flat", bd=0, pady=11, cursor="hand2",  # Estilo plano sem borda e cursor de mãozinha
            command=self._fazer_login  # Função executada ao clicar no botão
        )
        btn_entrar.pack(fill="x")  # Preenche toda a largura disponível

        self.bind("<Return>", lambda e: self._fazer_login())  # Permite pressionar a tecla Enter para logar

    def _fazer_login(self):  # Lógica de validação e autenticação do usuário
        usuario = self.ent_usuario.get().strip()  # Obtém o texto do usuário removendo espaços nas pontas
        senha = self.ent_senha.get().strip()  # Obtém o texto da senha removendo espaços nas pontas

        if not usuario or not senha:  # Verifica se algum dos campos está vazio
            self.lbl_erro.config(text="Preencha usuário e senha.")  # Exibe mensagem de aviso na tela
            return  # Interrompe a execução da função

        try:  # Inicia bloco protegido para capturar falhas de conexão com o banco
            dados_usuario = self.db.autenticar_usuario(usuario, senha)  # Consulta o banco de dados
            if dados_usuario:  # Se encontrou um usuário correspondente
                self.usuario_autenticado = dados_usuario  # Salva os dados retornados (id, nome, login)
                self.destroy()  # Fecha a janela de login para abrir o sistema principal
            else:  # Se retornou None (credenciais inválidas)
                self.lbl_erro.config(text="Usuário ou senha incorretos.")  # Informa erro de autenticação
                self.ent_senha.delete(0, "end")  # Limpa o campo de senha
        except Error as e:  # Caso ocorra erro de banco de dados (ex: servidor desligado)
            messagebox.showerror(  # Exibe janela pop-up de erro crítico
                "Erro de Conexão MySQL",  # Título do alerta
                f"Falha ao conectar na porta 3333.\nVerifique se o MySQL está ativo.\n\nDetalhes: {e}"  # Mensagem
            )


# ==============================================================================
# SISTEMA PRINCIPAL (CRUD METRO UI)
# ==============================================================================
class SistemaBibliotecaMetro(tk.Tk):  # Define a janela principal do sistema após o login
    def __init__(self, usuario_logado):  # Construtor que recebe a tupla com dados do operador logado
        super().__init__()  # Inicializa a janela Tkinter
        self.usuario_logado = usuario_logado  # Armazena os dados do operador na instância
        self.title(f"Biblioteca Metro - Operador: {self.usuario_logado[1]}")  # Exibe nome do operador no título
        self.geometry("1150x680")  # Define o tamanho inicial da janela (1150x680)
        self.minsize(1000, 600)  # Define o tamanho mínimo permitido ao redimensionar
        self.configure(bg=CORES["bg_principal"])  # Define a cor de fundo principal

        self.db = BibliotecaDB()  # Instancia o controlador do banco de dados
        self._configurar_estilos_ttk()  # Configura o visual das tabelas e caixas de seleção
        self._construir_layout_base()  # Cria a barra lateral fixa e a área de conteúdo dinâmico
        self.mostrar_tela("dashboard")  # Carrega a tela inicial (Dashboard) por padrão

    def _configurar_estilos_ttk(self):  # Personaliza a aparência dos componentes ttk
        style = ttk.Style(self)  # Cria gerenciador de estilos
        style.theme_use("clam")  # Usa o tema 'clam' que permite maior personalização de cores

        style.configure(  # Estiliza o corpo das tabelas (Treeview)
            "Metro.Treeview",  # Nome do estilo personalizado
            background=CORES["bg_card"],  # Fundo branco nas linhas
            foreground=CORES["texto_escuro"],  # Texto escuro
            rowheight=32,  # Altura de cada linha da tabela em pixels
            fieldbackground=CORES["bg_card"],  # Fundo da área vazia da tabela
            borderwidth=0,  # Remove bordas externas
            font=FONTES["corpo"]  # Fonte padrão
        )
        style.configure(  # Estiliza o cabeçalho das colunas da tabela
            "Metro.Treeview.Heading",  # Nome do estilo do cabeçalho
            background=CORES["azul"],  # Fundo azul
            foreground=CORES["texto_claro"],  # Texto branco
            relief="flat",  # Estilo plano sem relevo 3D
            font=FONTES["corpo_bold"],  # Fonte em negrito
            padding=(8, 6)  # Espaçamento interno do cabeçalho
        )
        style.map("Metro.Treeview.Heading", background=[("active", CORES["azul_escuro"])])  # Cor ao passar mouse no topo
        style.map("Metro.Treeview", background=[("selected", "#CCE4F7")], foreground=[("selected", CORES["texto_escuro"])])  # Cor da linha selecionada
        style.configure("TCombobox", padding=5, font=FONTES["corpo"])  # Estiliza caixas suspensas (Combobox)

    def _construir_layout_base(self):  # Constrói a estrutura fixa (menu lateral + container direito)
        self.sidebar = tk.Frame(self, bg=CORES["sidebar"], width=230)  # Cria painel lateral esquerdo escuro
        self.sidebar.pack(side="left", fill="y")  # Fixa à esquerda preenchendo toda a altura
        self.sidebar.pack_propagate(False)  # Mantém a largura fixa em 230px

        lbl_logo = tk.Label(  # Cria o bloco azul do logotipo no topo da barra lateral
            self.sidebar, text="BIBLIOTECA\nMETRO",  # Texto em duas linhas
            bg=CORES["azul"], fg=CORES["texto_claro"],  # Fundo azul e letra branca
            font=FONTES["titulo_app"], justify="left", padx=20, pady=22, anchor="w"  # Alinhamento e margens
        )
        lbl_logo.pack(fill="x")  # Preenche toda a largura da sidebar

        self.botoes_menu = {}  # Dicionário para armazenar referências aos botões de navegação
        itens_menu = [  # Lista de tuplas contendo (identificador_tela, texto_exibido_no_botao)
            ("dashboard", "  Início / Painel"),
            ("emprestimos", "  Empréstimos & Devoluções"),
            ("livros", "  Cadastro de Livros"),
            ("autores", "  Cadastro de Autores"),
            ("alunos", "  Cadastro de Alunos"),
            ("usuarios", "  Cadastro de Operadores"),
        ]

        for chave, texto in itens_menu:  # Percorre cada item da lista para criar seu botão
            btn = tk.Button(  # Cria botão de navegação
                self.sidebar, text=texto, font=("Segoe UI", 11),  # Texto e fonte
                bg=CORES["sidebar"], fg=CORES["texto_claro"],  # Cores padrão
                activebackground=CORES["azul"], activeforeground=CORES["texto_claro"],  # Cores ao clicar
                relief="flat", bd=0, anchor="w", padx=20, pady=14, cursor="hand2",  # Estilo plano alinhado à esquerda
                command=lambda c=chave: self.mostrar_tela(c)  # Chama mostrar_tela passando a chave correspondente
            )
            btn.pack(fill="x")  # Empilha o botão ocupando toda a largura
            self.botoes_menu[chave] = btn  # Salva o botão no dicionário para destacar o ativo depois

        frame_footer = tk.Frame(self.sidebar, bg=CORES["sidebar"])  # Cria rodapé na parte inferior da sidebar
        frame_footer.pack(side="bottom", fill="x")  # Fixa na base da barra lateral

        tk.Label(  # Exibe o nome do operador atualmente conectado
            frame_footer,
            text=f"Operador:\n{self.usuario_logado[1]}",  # Pega o índice 1 (nome) da tupla usuario_logado
            bg=CORES["sidebar"], fg="#CCCCCC",  # Fundo escuro e texto cinza
            font=("Segoe UI", 9, "bold"), justify="left", padx=20, pady=8  # Formatação
        ).pack(anchor="w")  # Alinha à esquerda

        tk.Button(  # Botão para encerrar sessão e voltar à tela de login
            frame_footer, text="  Sair / Trocar Usuário",  # Texto
            font=("Segoe UI", 10), bg="#2B2B2B", fg="#FF7A7A",  # Fundo cinza escuro e texto avermelhado
            activebackground=CORES["laranja"], activeforeground="white",  # Cores ao pressionar
            relief="flat", bd=0, anchor="w", padx=20, pady=10, cursor="hand2",  # Estilo plano
            command=self._sair_para_login  # Chama o método de logout
        ).pack(fill="x")  # Ocupa toda a largura do rodapé

        self.area_conteudo = tk.Frame(self, bg=CORES["bg_principal"])  # Cria área direita onde as telas serão carregadas
        self.area_conteudo.pack(side="right", fill="both", expand=True, padx=25, pady=20)  # Ocupa todo o espaço restante

    def _sair_para_login(self):  # Realiza o logoff do operador
        self.destroy()  # Fecha a janela principal do sistema
        iniciar_aplicacao()  # Reinicia o ciclo abrindo a tela de login novamente

    def mostrar_tela(self, nome_tela):  # Gerencia a troca de telas na área de conteúdo
        for chave, btn in self.botoes_menu.items():  # Percorre todos os botões do menu lateral
            if chave == nome_tela:  # Se for o botão da tela atual
                btn.configure(bg=CORES["azul"], font=("Segoe UI", 11, "bold"))  # Destaca em azul e negrito
            else:  # Para os demais botões
                btn.configure(bg=CORES["sidebar"], font=("Segoe UI", 11))  # Mantém cor escura normal

        for widget in self.area_conteudo.winfo_children():  # Percorre todos os elementos da tela anterior
            widget.destroy()  # Remove/destrói cada elemento para limpar a área de conteúdo

        telas = {  # Mapeia o nome de cada tela para o respectivo método construtor
            "dashboard": self._tela_dashboard,
            "livros": self._tela_livros,
            "autores": self._tela_autores,
            "alunos": self._tela_alunos,
            "emprestimos": self._tela_emprestimos,
            "usuarios": self._tela_usuarios,
        }
        telas[nome_tela]()  # Executa o método correspondente à tela escolhida

    # ==========================================================================
    # COMPONENTES REUTILIZÁVEIS
    # ==========================================================================
    def _criar_cabecalho_pagina(self, titulo, subtitulo=""):  # Cria título e subtítulo padrão no topo das telas
        frame_top = tk.Frame(self.area_conteudo, bg=CORES["bg_principal"])  # Container do cabeçalho
        frame_top.pack(fill="x", pady=(0, 15))  # Posiciona no topo com margem inferior

        tk.Label(  # Título principal da página
            frame_top, text=titulo, font=FONTES["titulo_pagina"],
            bg=CORES["bg_principal"], fg=CORES["texto_escuro"]
        ).pack(anchor="w")  # Alinha à esquerda

        if subtitulo:  # Se um subtítulo foi informado
            tk.Label(  # Cria o texto explicativo abaixo do título
                frame_top, text=subtitulo, font=FONTES["corpo"],
                bg=CORES["bg_principal"], fg=CORES["texto_suave"]
            ).pack(anchor="w")  # Alinha à esquerda

    def _criar_campo_entry(self, parent, label_text, row, col, width=25):  # Cria um bloco (Label + Entry) em grade
        frame = tk.Frame(parent, bg=CORES["bg_card"])  # Container branco do campo
        frame.grid(row=row, column=col, padx=10, pady=8, sticky="ew")  # Posiciona na linha/coluna do grid

        tk.Label(  # Rótulo acima da caixa de texto
            frame, text=label_text, font=FONTES["corpo_bold"],
            bg=CORES["bg_card"], fg=CORES["texto_escuro"]
        ).pack(anchor="w", pady=(0, 3))  # Alinha à esquerda

        entry = tk.Entry(  # Caixa de entrada de texto
            frame, font=FONTES["corpo"], width=width,
            relief="solid", bd=1, highlightthickness=1,
            highlightbackground=CORES["borda"], highlightcolor=CORES["azul"]
        )
        entry.pack(fill="x", ipady=4)  # Preenche horizontalmente com altura interna
        return entry  # Retorna a referência do campo para leitura/escrita posterior

    def _criar_botao_metro(self, parent, texto, cor, comando, width=16):  # Cria botão padronizado no estilo Metro
        return tk.Button(
            parent, text=texto, font=FONTES["corpo_bold"],
            bg=cor, fg=CORES["texto_claro"],
            activebackground=CORES["texto_escuro"], activeforeground=CORES["texto_claro"],
            relief="flat", bd=0, padx=14, pady=8, width=width, cursor="hand2",
            command=comando
        )

    def _criar_tabela(self, parent, colunas, larguras):  # Cria uma tabela (Treeview) com barra de rolagem
        frame_tabela = tk.Frame(parent, bg=CORES["bg_card"])  # Container para a tabela e scrollbar
        frame_tabela.pack(fill="both", expand=True)  # Expande para ocupar o espaço restante

        scroll_y = ttk.Scrollbar(frame_tabela, orient="vertical")  # Cria barra de rolagem vertical
        tree = ttk.Treeview(  # Cria o componente de tabela
            frame_tabela, columns=colunas, show="headings",  # Exibe apenas os cabeçalhos definidos
            style="Metro.Treeview", yscrollcommand=scroll_y.set  # Vincula ao estilo e à barra de rolagem
        )
        scroll_y.config(command=tree.yview)  # Conecta a movimentação da barra à tabela
        scroll_y.pack(side="right", fill="y")  # Posiciona a barra à direita
        tree.pack(side="left", fill="both", expand=True)  # Posiciona a tabela à esquerda ocupando o resto

        for col, larg in zip(colunas, larguras):  # Configura título e largura de cada coluna
            tree.heading(col, text=col, anchor="w")  # Define o texto do cabeçalho alinhado à esquerda
            tree.column(col, width=larg, anchor="w")  # Define a largura em pixels da coluna

        return tree  # Retorna o objeto da tabela

    # ==========================================================================
    # 1. TELA: DASHBOARD
    # ==========================================================================
    def _tela_dashboard(self):  # Constrói a tela inicial com indicadores e movimentações recentes
        self._criar_cabecalho_pagina(
            "Visão Geral da Biblioteca",
            "Aqui você vê todos os dados principais da sua biblioteca!"
        )

        try:  # Busca os números consolidados e os últimos 10 empréstimos no banco
            disp, alunos, ativos, atrasados = self.db.obter_resumo_dashboard()
            recentes = self.db.listar_emprestimos("Todos")[:10]
        except Error as e:  # Exibe erro caso a consulta falhe
            messagebox.showerror("Erro SQL", f"Falha ao carregar dashboard:\n{e}")
            return

        frame_tiles = tk.Frame(self.area_conteudo, bg=CORES["bg_principal"])  # Container dos 4 blocos coloridos
        frame_tiles.pack(fill="x", pady=10)

        tiles_info = [  # Lista com (Título do card, Valor numérico, Cor de fundo, Tela de destino ao clicar)
            ("Exemplares Disponíveis", str(disp), CORES["azul"], "livros"),
            ("Alunos Ativos", str(alunos), CORES["teal"], "alunos"),
            ("Empréstimos Ativos", str(ativos), CORES["verde_claro"], "emprestimos"),
            ("Devoluções em Atraso", str(atrasados), CORES["laranja"], "emprestimos"),
        ]

        for idx, (titulo, valor, cor, destino) in enumerate(tiles_info):  # Cria cada um dos 4 blocos (tiles)
            frame_tiles.columnconfigure(idx, weight=1)  # Faz todas as colunas terem largura igual
            tile = tk.Frame(frame_tiles, bg=cor, height=130, cursor="hand2")  # Cria o bloco colorido clicável
            tile.grid(row=0, column=idx, padx=(0 if idx == 0 else 8, 8 if idx < 3 else 0), sticky="nsew")  # Espaçamento entre blocos
            tile.pack_propagate(False)  # Mantém altura fixa em 130px

            lbl_num = tk.Label(tile, text=valor, font=FONTES["tile_num"], bg=cor, fg="white")  # Número grande
            lbl_num.pack(anchor="w", padx=18, pady=(15, 0))

            lbl_tit = tk.Label(tile, text=titulo, font=FONTES["tile_texto"], bg=cor, fg="white")  # Texto descritivo
            lbl_tit.pack(anchor="w", padx=18, pady=(0, 15))

            for w in (tile, lbl_num, lbl_tit):  # Faz com que clicar no bloco ou nos textos abra a tela correspondente
                w.bind("<Button-1>", lambda e, d=destino: self.mostrar_tela(d))

        tk.Label(  # Título da tabela inferior
            self.area_conteudo, text="Movimentações Recentes",
            font=FONTES["subtitulo"], bg=CORES["bg_principal"], fg=CORES["texto_escuro"]
        ).pack(anchor="w", pady=(25, 10))

        colunas = ("ID", "Livro", "Aluno", "Data Empréstimo", "Previsão Devolução", "Status")  # Colunas da tabela
        larguras = (50, 230, 200, 130, 140, 110)  # Larguras das colunas
        tree = self._criar_tabela(self.area_conteudo, colunas, larguras)  # Cria a tabela

        for emp in recentes:  # Preenche a tabela com os registros recentes
            tree.insert("", "end", values=(emp[0], emp[1], emp[2], emp[3], emp[4], emp[6]))

    # ==========================================================================
    # 2. TELA: LIVROS (CRUD COMPLETO)
    # ==========================================================================
    def _tela_livros(self):  # Constrói a tela de cadastro, edição e exclusão de livros
        self._criar_cabecalho_pagina("Gerenciamento de Livros", "Clique em um registro da tabela para editar ou excluir")

        autores_db = self.db.listar_autores()  # Busca todos os autores cadastrados
        mapa_autores = {f"{a[0]} - {a[1]}": a[0] for a in autores_db}  # Mapeia texto "ID - Nome" para o ID numérico
        id_selecionado = [None]  # Lista mutável para armazenar o ID do livro selecionado na tabela

        card_form = tk.Frame(self.area_conteudo, bg=CORES["bg_card"], padx=15, pady=15)  # Cartão branco do formulário
        card_form.pack(fill="x", pady=(0, 15))
        for i in range(3):  # Configura 3 colunas de tamanho igual no formulário
            card_form.columnconfigure(i, weight=1)

        ent_titulo = self._criar_campo_entry(card_form, "Título do Livro *", 0, 0)  # Campo Título (linha 0, col 0)

        frame_autor = tk.Frame(card_form, bg=CORES["bg_card"])  # Container para o Combobox de Autor (linha 0, col 1)
        frame_autor.grid(row=0, column=1, padx=10, pady=8, sticky="ew")
        tk.Label(frame_autor, text="Autor *", font=FONTES["corpo_bold"], bg=CORES["bg_card"]).pack(anchor="w", pady=(0, 3))
        cb_autor = ttk.Combobox(frame_autor, values=list(mapa_autores.keys()), state="readonly")  # Lista suspensa só leitura
        cb_autor.pack(fill="x", ipady=3)

        ent_categoria = self._criar_campo_entry(card_form, "Categoria / Gênero", 0, 2)  # Campo Categoria (linha 0, col 2)
        ent_isbn = self._criar_campo_entry(card_form, "ISBN (Único)", 1, 0)  # Campo ISBN (linha 1, col 0)
        ent_qtd = self._criar_campo_entry(card_form, "Quantidade de Exemplares *", 1, 1)  # Campo Quantidade (linha 1, col 1)

        frame_btns = tk.Frame(card_form, bg=CORES["bg_card"])  # Container dos botões de ação (linha 1, col 2)
        frame_btns.grid(row=1, column=2, padx=10, pady=8, sticky="se")

        def limpar_campos():  # Reseta a seleção e apaga os textos de todos os campos
            id_selecionado[0] = None
            ent_titulo.delete(0, "end")
            cb_autor.set("")
            ent_categoria.delete(0, "end")
            ent_isbn.delete(0, "end")
            ent_qtd.delete(0, "end")

        def carregar_tabela():  # Limpa e recarrega todos os livros do banco na tabela
            for item in tree.get_children():
                tree.delete(item)
            for row in self.db.listar_livros():
                tree.insert("", "end", values=row)

        def selecionar_registro(event):  # Preenche o formulário quando o usuário clica em uma linha da tabela
            sel = tree.selection()  # Obtém o identificador da linha selecionada
            if not sel:
                return
            vals = tree.item(sel[0], "values")  # Extrai os valores das colunas da linha
            id_selecionado[0] = vals[0]  # Guarda o ID do livro
            ent_titulo.delete(0, "end")
            ent_titulo.insert(0, vals[1])  # Preenche o título
            for k in mapa_autores:  # Procura o autor correspondente no Combobox
                if k.endswith(f" - {vals[2]}"):
                    cb_autor.set(k)
                    break
            ent_categoria.delete(0, "end")
            ent_categoria.insert(0, "" if vals[3] == "-" else vals[3])  # Preenche categoria (trata '-' como vazio)
            ent_isbn.delete(0, "end")
            ent_isbn.insert(0, "" if vals[4] == "-" else vals[4])  # Preenche ISBN
            ent_qtd.delete(0, "end")
            ent_qtd.insert(0, vals[5])  # Preenche quantidade total

        def salvar_livro():  # Valida e insere um novo livro no banco de dados
            titulo = ent_titulo.get().strip()
            autor_sel = cb_autor.get()
            qtd = ent_qtd.get().strip()
            if not titulo or not autor_sel or not qtd.isdigit() or int(qtd) <= 0:  # Validação obrigatória
                messagebox.showwarning("Atenção", "Preencha Título, Autor e uma Quantidade maior que zero.")
                return
            try:
                self.db.inserir_livro(mapa_autores[autor_sel], titulo, ent_categoria.get().strip(), ent_isbn.get().strip(), int(qtd))
                limpar_campos()
                carregar_tabela()
                messagebox.showinfo("Sucesso", "Livro cadastrado!")
            except Error as e:
                messagebox.showerror("Erro ao Salvar", f"Erro ao cadastrar livro:\n{e}")

        def atualizar_livro():  # Atualiza os dados de um livro já existente
            if not id_selecionado[0]:  # Exige que uma linha esteja selecionada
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

        def excluir_livro():  # Remove o livro selecionado após confirmação
            if not id_selecionado[0]:
                messagebox.showwarning("Atenção", "Selecione um livro na tabela para excluir.")
                return
            if messagebox.askyesno("Confirmar Exclusão", "Deseja realmente excluir este livro?"):
                try:
                    self.db.deletar_livro(id_selecionado[0])
                    limpar_campos()
                    carregar_tabela()
                    messagebox.showinfo("Excluído", "Livro removido do banco.")
                except Error as e:  # Captura erro de chave estrangeira caso haja empréstimos vinculados
                    messagebox.showerror("Não Permitido", f"Não é possível excluir um livro que possui empréstimos registrados.\n\nDetalhes: {e}")

        # Cria os 3 botões de CRUD lado a lado
        self._criar_botao_metro(frame_btns, "+ Criar", CORES["azul"], salvar_livro, width=9).pack(side="left", padx=2)
        self._criar_botao_metro(frame_btns, "Atualizar", CORES["teal"], atualizar_livro, width=9).pack(side="left", padx=2)
        self._criar_botao_metro(frame_btns, "Excluir", CORES["laranja"], excluir_livro, width=9).pack(side="left", padx=2)

        colunas = ("ID", "Título", "Autor", "Categoria", "ISBN", "Total", "Disponíveis")
        larguras = (55, 240, 170, 120, 130, 75, 85)
        tree = self._criar_tabela(self.area_conteudo, colunas, larguras)  # Cria a tabela
        tree.bind("<<TreeviewSelect>>", selecionar_registro)  # Vincula o evento de clique na linha
        carregar_tabela()  # Carrega os dados iniciais

    # ==========================================================================
    # 3. TELA: AUTORES (CRUD COMPLETO)
    # ==========================================================================
    def _tela_autores(self):  # Constrói a tela de gerenciamento de autores
        self._criar_cabecalho_pagina("Gerenciamento de Autores", "Clique em um autor da tabela para editar ou excluir")
        id_selecionado = [None]  # Armazena o ID do autor selecionado

        card_form = tk.Frame(self.area_conteudo, bg=CORES["bg_card"], padx=15, pady=15)
        card_form.pack(fill="x", pady=(0, 15))
        for i in range(3):
            card_form.columnconfigure(i, weight=1)

        ent_nome = self._criar_campo_entry(card_form, "Nome Completo do Autor *", 0, 0)
        ent_nac = self._criar_campo_entry(card_form, "Nacionalidade", 0, 1)
        ent_nasc = self._criar_campo_entry(card_form, "Ano de Nascimento", 0, 2)

        frame_btns = tk.Frame(card_form, bg=CORES["bg_card"])
        frame_btns.grid(row=1, column=2, padx=10, pady=(10, 0), sticky="e")

        def limpar_campos():  # Limpa formulário de autores
            id_selecionado[0] = None
            ent_nome.delete(0, "end")
            ent_nac.delete(0, "end")
            ent_nasc.delete(0, "end")

        def carregar_tabela():  # Atualiza a listagem de autores na tabela
            for item in tree.get_children():
                tree.delete(item)
            for row in self.db.listar_autores():
                tree.insert("", "end", values=row)

        def selecionar_registro(event):  # Carrega os dados do autor clicado nos campos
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

        def salvar_autor():  # Insere novo autor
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

        def atualizar_autor():  # Atualiza autor existente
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

        def excluir_autor():  # Exclui autor selecionado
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
    def _tela_alunos(self):  # Constrói a tela de gerenciamento de alunos
        self._criar_cabecalho_pagina("Gerenciamento de Alunos", "Clique em um aluno da tabela para editar ou excluir")
        mat_selecionada = [None]  # Armazena a matrícula (chave primária) do aluno selecionado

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

        def limpar_campos():  # Reabilita o campo matrícula e limpa todos os campos
            mat_selecionada[0] = None
            ent_mat.config(state="normal")
            ent_mat.delete(0, "end")
            ent_nome.delete(0, "end")
            ent_turma.delete(0, "end")
            ent_tel.delete(0, "end")

        def carregar_tabela():  # Carrega os alunos do banco na tabela
            for item in tree.get_children():
                tree.delete(item)
            for row in self.db.listar_alunos():
                tree.insert("", "end", values=row)

        def selecionar_registro(event):  # Preenche o formulário e bloqueia edição da matrícula
            sel = tree.selection()
            if not sel:
                return
            vals = tree.item(sel[0], "values")
            mat_selecionada[0] = vals[0]
            ent_mat.config(state="normal")  # Habilita temporariamente para inserir o texto
            ent_mat.delete(0, "end")
            ent_mat.insert(0, vals[0])
            ent_mat.config(state="disabled")  # Bloqueia a matrícula para não alterar chave primária na edição
            ent_nome.delete(0, "end")
            ent_nome.insert(0, vals[1])
            ent_turma.delete(0, "end")
            ent_turma.insert(0, vals[2])
            ent_tel.delete(0, "end")
            ent_tel.insert(0, "" if vals[3] == "-" else vals[3])

        def salvar_aluno():  # Cadastra um novo aluno
            if mat_selecionada[0]:  # Se havia um aluno selecionado, limpa para permitir novo cadastro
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

        def atualizar_aluno():  # Atualiza dados do aluno selecionado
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

        def excluir_aluno():  # Exclui o aluno selecionado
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
    def _tela_emprestimos(self):  # Constrói a tela de retirada, devolução e histórico de empréstimos
        self._criar_cabecalho_pagina(
            "Empréstimos, Devoluções e Histórico",
            "Registre retiradas, dê baixa em devoluções e filtre o histórico"
        )

        card_form = tk.Frame(self.area_conteudo, bg=CORES["bg_card"], padx=15, pady=15)
        card_form.pack(fill="x", pady=(0, 12))
        for i in range(3):
            card_form.columnconfigure(i, weight=1)

        f_livro = tk.Frame(card_form, bg=CORES["bg_card"])  # Campo de seleção de livro disponível
        f_livro.grid(row=0, column=0, padx=10, pady=5, sticky="ew")
        tk.Label(f_livro, text="Livro Disponível *", font=FONTES["corpo_bold"], bg=CORES["bg_card"]).pack(anchor="w")
        cb_livro = ttk.Combobox(f_livro, state="readonly")
        cb_livro.pack(fill="x", ipady=3, pady=(3, 0))

        f_aluno = tk.Frame(card_form, bg=CORES["bg_card"])  # Campo de seleção de aluno ativo
        f_aluno.grid(row=0, column=1, padx=10, pady=5, sticky="ew")
        tk.Label(f_aluno, text="Aluno *", font=FONTES["corpo_bold"], bg=CORES["bg_card"]).pack(anchor="w")
        cb_aluno = ttk.Combobox(f_aluno, state="readonly")
        cb_aluno.pack(fill="x", ipady=3, pady=(3, 0))

        ent_dias = self._criar_campo_entry(card_form, "Prazo (Dias) *", 0, 2)  # Campo prazo em dias
        ent_dias.insert(0, "7")  # Define 7 dias como valor padrão inicial

        mapa_livros = {}  # Dicionário para converter texto do combo de livros no ID
        mapa_alunos = {}  # Dicionário para converter texto do combo de alunos na matrícula

        def recarregar_combos():  # Atualiza as listas suspensas com o estoque e alunos atuais
            nonlocal mapa_livros, mapa_alunos  # Permite modificar as variáveis da função externa
            livros = self.db.listar_livros_disponiveis()  # Busca apenas livros com estoque > 0
            mapa_livros = {f"{l[0]} - {l[1]} ({l[2]} disp.)": l[0] for l in livros}
            cb_livro["values"] = list(mapa_livros.keys())
            cb_livro.set("")

            alunos = self.db.listar_alunos()  # Busca alunos e filtra apenas os ativos
            mapa_alunos = {f"{a[0]} - {a[1]}": a[0] for a in alunos if a[4] == "Ativo"}
            cb_aluno["values"] = list(mapa_alunos.keys())
            cb_aluno.set("")

        recarregar_combos()  # Popula as caixas de seleção ao abrir a tela

        barra_acoes = tk.Frame(self.area_conteudo, bg=CORES["bg_principal"])  # Barra intermediária com botões e filtro
        barra_acoes.pack(fill="x", pady=(0, 10))

        def atualizar_tabela(filtro="Todos"):  # Carrega o histórico de empréstimos aplicando o filtro selecionado
            for item in tree.get_children():
                tree.delete(item)
            for emp in self.db.listar_emprestimos(filtro):
                tree.insert("", "end", values=emp)

        def registrar_emprestimo():  # Grava um novo empréstimo e reduz o estoque do livro
            livro_sel = cb_livro.get()
            aluno_sel = cb_aluno.get()
            dias = ent_dias.get().strip()

            if not livro_sel or not aluno_sel or not dias.isdigit() or int(dias) <= 0:
                messagebox.showwarning("Atenção", "Selecione um Livro, um Aluno e informe um prazo válido.")
                return

            try:
                self.db.registrar_emprestimo(mapa_livros[livro_sel], mapa_alunos[aluno_sel], int(dias))
                recarregar_combos()  # Atualiza estoque exibido no combo
                atualizar_tabela(cb_filtro.get())  # Atualiza a tabela mantendo o filtro atual
                messagebox.showinfo("Sucesso", "Empréstimo registrado e estoque atualizado!")
            except Error as e:
                messagebox.showerror("Erro SQL", f"Não foi possível registrar o empréstimo:\n{e}")

        def registrar_devolucao():  # Dá baixa no empréstimo selecionado e devolve o exemplar ao estoque
            selecionado = tree.selection()
            if not selecionado:
                messagebox.showwarning("Atenção", "Selecione um empréstimo na tabela abaixo para registrar a devolução.")
                return

            valores = tree.item(selecionado[0], "values")
            if valores[6] == "Devolvido":  # Impede devolver duas vezes o mesmo registro
                messagebox.showinfo("Aviso", "Este livro já consta como devolvido.")
                return

            id_emp = int(valores[0])
            try:
                if self.db.registrar_devolucao(id_emp):
                    recarregar_combos()  # Atualiza quantidade disponível no combo
                    atualizar_tabela(cb_filtro.get())  # Atualiza status na tabela
                    messagebox.showinfo("Devolução Concluída", f"Devolução de '{valores[1]}' registrada e exemplar reposto!")
            except Error as e:
                messagebox.showerror("Erro SQL", f"Erro ao processar devolução:\n{e}")

        # Botões principais de operação
        self._criar_botao_metro(barra_acoes, "+ Registrar Empréstimo", CORES["azul"], registrar_emprestimo, width=20).pack(side="left", padx=(0, 8))
        self._criar_botao_metro(barra_acoes, "✔ Registrar Devolução", CORES["verde"], registrar_devolucao, width=20).pack(side="left")

        # Filtro de status alinhado à direita
        tk.Label(barra_acoes, text="Filtrar Histórico:", font=FONTES["corpo_bold"], bg=CORES["bg_principal"]).pack(side="right", padx=(10, 5))
        cb_filtro = ttk.Combobox(barra_acoes, values=["Todos", "Em Aberto", "Atrasado", "Devolvido"], state="readonly", width=15)
        cb_filtro.set("Todos")
        cb_filtro.pack(side="right")
        cb_filtro.bind("<<ComboboxSelected>>", lambda e: atualizar_tabela(cb_filtro.get()))  # Atualiza tabela ao mudar filtro

        colunas = ("ID", "Livro", "Aluno", "Retirada", "Prev. Devolução", "Data Devolução", "Status")
        larguras = (50, 210, 190, 105, 115, 115, 100)
        tree = self._criar_tabela(self.area_conteudo, colunas, larguras)
        atualizar_tabela()  # Carrega todos os empréstimos inicialmente

    # ==========================================================================
    # 6. TELA: OPERADORES / USUÁRIOS DO SISTEMA (CRUD COMPLETO)
    # ==========================================================================
    def _tela_usuarios(self):  # Constrói a tela de gerenciamento de operadores do sistema
        self._criar_cabecalho_pagina(
            "Gerenciamento de Operadores",
            "Cadastre novos usuários de acesso ao sistema (deixe a senha em branco ao editar para mantê-la)"
        )
        id_selecionado = [None]  # Armazena o ID do operador selecionado

        card_form = tk.Frame(self.area_conteudo, bg=CORES["bg_card"], padx=15, pady=15)
        card_form.pack(fill="x", pady=(0, 15))
        for i in range(3):
            card_form.columnconfigure(i, weight=1)

        ent_nome = self._criar_campo_entry(card_form, "Nome Completo *", 0, 0)
        ent_user = self._criar_campo_entry(card_form, "Login (Usuário Único) *", 0, 1)
        ent_senha = self._criar_campo_entry(card_form, "Senha *", 0, 2)
        ent_senha.config(show="•")  # Mascara a digitação da senha com bolinhas

        frame_btns = tk.Frame(card_form, bg=CORES["bg_card"])
        frame_btns.grid(row=1, column=2, padx=10, pady=(10, 0), sticky="e")

        def limpar_campos():  # Limpa os campos de operador
            id_selecionado[0] = None
            ent_nome.delete(0, "end")
            ent_user.delete(0, "end")
            ent_senha.delete(0, "end")

        def carregar_tabela():  # Carrega a lista de operadores na tabela
            for item in tree.get_children():
                tree.delete(item)
            for row in self.db.listar_usuarios():
                tree.insert("", "end", values=row)

        def selecionar_registro(event):  # Preenche nome e login ao clicar na tabela (mantém senha vazia por segurança)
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

        def salvar_usuario():  # Cadastra um novo operador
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

        def atualizar_usuario():  # Atualiza dados do operador (com ou sem alteração de senha)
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

        def excluir_usuario():  # Exclui operador, bloqueando a autoexclusão do usuário logado
            if not id_selecionado[0]:
                messagebox.showwarning("Atenção", "Selecione um operador na tabela para excluir.")
                return
            if int(id_selecionado[0]) == int(self.usuario_logado[0]):  # Proteção contra exclusão da própria conta ativa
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
def iniciar_aplicacao():  # Controla o fluxo entre a janela de login e o sistema principal
    login = TelaLoginMetro()  # Instancia a tela de login
    login.mainloop()  # Inicia o loop de eventos da janela (bloqueia até a janela fechar)

    if login.usuario_autenticado:  # Se o login foi bem-sucedido antes da janela fechar
        app = SistemaBibliotecaMetro(usuario_logado=login.usuario_autenticado)  # Abre o sistema principal
        app.mainloop()  # Inicia o loop de eventos do sistema principal


if __name__ == "__main__":  # Garante que o código só execute se este arquivo for rodado diretamente
    iniciar_aplicacao()  # Inicia a aplicação
