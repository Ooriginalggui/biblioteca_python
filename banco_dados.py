import sqlite3
import script
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "biblioteca.db")


# def cadastrar_usuario(novo_usuario, nova_senha):
#     # Conecta no banco usando o caminho absoluto que configuramos antes
#     conn = sqlite3.connect(DB_PATH)
#     cursor = conn.cursor()


#     try:
#         # Executa o INSERT INTO usando os '?' por segurança
#         cursor.execute(
#             "INSERT INTO login (usuario, senha) VALUES (?, ?)",
#             (novo_usuario, nova_senha)
#         )


#         conn.commit()
#         print("Usuário cadastrado com sucesso no banco!")
#         return True


#     except sqlite3.Error as erro:
#         # Se der algum erro (ex: tabela não existe, coluna errada), ele avisa aqui
#         print(f"Erro ao inserir no banco: {erro}")
#         return False


#     finally:
#         # Garante que a conexão com o banco sempre vai fechar
#         conn.close()


def verificar_login(usuario, senha):
    conectar().close()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM login WHERE usuario = ? AND senha = ?", (usuario, senha)
    )
    resultado = cursor.fetchone()


    conn.close()


    if resultado:
        return True
    else:
        return False


def conectar():
    conn = sqlite3.connect(DB_PATH) # Alterado para usar DB_PATH e manter o padrão do seu arquivo
    cursor = conn.cursor()
    cursor.execute(script.tabela_livro)
    cursor.execute(script.tabela_cliente)
    cursor.execute(script.tabela_editora)
    cursor.execute(script.tabela_autor)
    cursor.execute(script.tabela_cat)
    cursor.execute(script.tabela_emprestimo)
    cursor.execute(script.tabela_login)
    cursor.execute(script.trigger_emprestar)
    cursor.execute(script.trigger_devolver)
    conn.commit()
    return conn


def db_cadastrar_livro(nome_livro, id_autor, id_editora, id_categoria):
    conn = conectar()
    cursor = conn.cursor()
    # Adicionado o campo 'status' obrigatoriamente como 'Disponivel' de acordo com a nova tabela
    cursor.execute("""
        INSERT INTO livro (nome_livro, id_autor, id_editora, id_categoria, status)
        VALUES (?, ?, ?, ?, 'Disponivel')
    """, (nome_livro, id_autor, id_editora, id_categoria))
    conn.commit()
    conn.close()


def db_listar_livros():
    conn = conectar()
    cursor = conn.cursor()
    query = """
            SELECT
                l.id_livro,
                a.nome_autor,
                e.nome_editora,
                c.nome_categoria,
                l.nome_livro,
                l.status
            FROM livro l
            INNER JOIN autor a ON l.id_autor = a.id_autor
            INNER JOIN editora e ON l.id_editora = e.id_editora
            INNER JOIN categoria c ON l.id_categoria = c.id_categoria
            ORDER BY l.id_livro
        """
       
    cursor.execute(query)
    livros = cursor.fetchall()
    conn.close()
    return livros


def db_atualizar_livro(id_livro, titulo, id_autor, id_editora, id_categoria):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE livro
        SET nome_livro = ?, id_autor = ?, id_editora = ?, id_categoria = ?
        WHERE id_livro = ?
    """, (titulo, id_autor, id_editora, id_categoria, id_livro))
    conn.commit()
    conn.close()


def db_deletar_livro(id_livro):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM livro WHERE id_livro = ?", (id_livro,))
    conn.commit()
    conn.close()


# AJUSTADO: Agora aceita o campo 'tipo' e insere 5 interrogações (valores)
def db_cadastrar_cliente(nome_cliente, telefone, endereco, cpf, tipo):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO cliente (nome_cliente, telefone, endereco, cpf, tipo)
        VALUES (?, ?, ?, ?, ?)
    """, (nome_cliente, telefone, endereco, cpf, tipo))
    conn.commit()
    conn.close()


# AJUSTADO: Agora aceita o campo 'tipo' e faz o UPDATE dele
def db_atualizar_cliente(id_cliente, nome, telefone, endereco, cpf, tipo):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE cliente
        SET nome_cliente = ?, telefone = ?, endereco = ?, cpf = ?, tipo = ?
        WHERE id_cliente = ?
    """, (nome, telefone, endereco, cpf, id_cliente, tipo))
    conn.commit()
    conn.close()


def db_listar_cliente():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM cliente")
    dados = cursor.fetchall()
    conn.close()
    return dados


def db_deletar_cliente(id_cliente):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM cliente WHERE id_cliente = ?", (id_cliente,))
    conn.commit()
    conn.close()


def db_cadastrar_editora(nome_editora):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO editora (nome_editora) VALUES (?)", (nome_editora,))
    conn.commit()
    conn.close()


def db_listar_editora():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM editora")
    dados = cursor.fetchall()
    conn.close()
    return dados


def db_atualizar_editora(id_editora, nome):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE editora
        SET nome_editora = ?
        WHERE id_editora = ?
    """, (nome, id_editora))
    conn.commit()
    conn.close()


def db_deletar_editora(id_editora):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM editora WHERE id_editora = ?", (id_editora,))
    conn.commit()
    conn.close()


def db_cadastrar_categoria(nome_cat):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO categoria (nome_categoria) VALUES (?)", (nome_cat,))
    conn.commit()
    conn.close()


def db_listar_categoria():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM categoria")
    dados = cursor.fetchall()
    conn.close()
    return dados


def db_atualizar_categoria(id_categoria, nome):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE categoria
        SET nome_categoria = ?
        WHERE id_categoria = ?
    """, (nome, id_categoria))
    conn.commit()
    conn.close()


def db_deletar_categoria(id_categoria):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM categoria WHERE id_categoria = ?", (id_categoria,))
    conn.commit()
    conn.close()


def db_cadastrar_autor(nome_autor):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO autor (nome_autor) VALUES (?)", (nome_autor,))
    conn.commit()
    conn.close()
   
def db_atualizar_autor(id_autor, nome):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE autor
        SET nome_autor = ?
        WHERE id_autor = ?
    """, (nome, id_autor))
    conn.commit()
    conn.close()


def db_listar_autor():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM autor")
    dados = cursor.fetchall()
    conn.close()
    return dados


def db_deletar_autor(id_autor):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM autor WHERE id_autor = ?", (id_autor,))
    conn.commit()
    conn.close()


def db_cadastrar_emprestimo(id_cliente, id_livro):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT tipo FROM cliente WHERE id_cliente = ?", (id_cliente,))
        resultado = cursor.fetchone()
       
 
        tipo_cliente = resultado[0] if resultado else "Aluno"


        if tipo_cliente == "Aluno":
            prazo_dias = "+7 days"
        else:
            # Aqui entra Diretor, Professor ou qualquer outro tipo
            prazo_dias = "+30 days"


        cursor.execute("""
            INSERT INTO emprestimo (nome_emprestimo, id_cliente, id_livro, data_emprestimo, data_devolucao)
            VALUES ('Emprestimo Ativo', ?, ?, datetime('now'), datetime('now', ?))
        """, (id_cliente, id_livro, prazo_dias))
       
        conn.commit()
       
    except Exception as e:
        print(f"Erro ao cadastrar empréstimo: {e}")
    finally:
        conn.close()


def db_listar_emprestimos():
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT
                e.id_emprestimo,
                c.nome_cliente,
                l.nome_livro,
                e.data_emprestimo,
                e.data_devolucao,
                CASE
                    WHEN e.id_emprestimo = (SELECT MAX(id_emprestimo) FROM emprestimo WHERE id_livro = e.id_livro)
                         AND l.status = 'Indisponivel' THEN 'ATIVO'
                    ELSE 'CONCLUIDO'
                END AS situacao
            FROM emprestimo e
            JOIN cliente c ON c.id_cliente = e.id_cliente
            JOIN livro   l ON l.id_livro   = e.id_livro
            ORDER BY e.data_emprestimo DESC
        """)
        dados = cursor.fetchall()
        return dados
    except Exception as e:
        print(f"Erro ao listar empréstimos: {e}")
        return []
    finally:
        conn.close()


def db_devolver_livro(id_emprestimo):
    conn = conectar()
    cursor = conn.cursor()
    try:
        # Atualiza a data para AGORA e muda o texto para 'Emprestimo Concluido'
        cursor.execute("""
            UPDATE emprestimo
            SET data_devolucao = datetime('now'),
                nome_emprestimo = 'Emprestimo Concluido'
            WHERE id_emprestimo = ?
        """, (id_emprestimo,))
       
        conn.commit()
    except Exception as e:
        print(f"Erro ao devolver livro: {e}")
    finally:
        conn.close()


def centralizar_janela(root, largura, altura):
 
    # Atualiza medidas
    root.update_idletasks()
 
    # Pega largura e altura da tela
    largura_tela = root.winfo_screenwidth()
    altura_tela = root.winfo_screenheight()
 
    # Calcula posição X e Y
    x = (largura_tela // 2) - (largura // 2)
    y = (altura_tela // 2) - (altura // 2)
 
    # Define posição
    root.geometry(f"{largura}x{altura}+{x}+{y}")
