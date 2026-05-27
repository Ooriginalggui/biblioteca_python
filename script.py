tabela_livro = """
CREATE TABLE IF NOT EXISTS "livro" (
    "id_livro" INTEGER PRIMARY KEY AUTOINCREMENT,
    "nome_livro" VARCHAR(100) NOT NULL,
    "status" VARCHAR(50) NOT NULL,
    "id_editora" INTEGER,
    "id_categoria" INTEGER,
    "id_autor" INTEGER,
    CONSTRAINT "fk_livro_autor" FOREIGN KEY("id_autor") REFERENCES "autor"("id_autor"),
    CONSTRAINT "fk_livro_categoria" FOREIGN KEY("id_categoria") REFERENCES "categoria"("id_categoria"),
    CONSTRAINT "fk_livro_editora" FOREIGN KEY("id_editora") REFERENCES "editora"("id_editora")
);
"""


tabela_autor = """  
CREATE TABLE IF NOT EXISTS "autor" (
    "id_autor" INTEGER PRIMARY KEY AUTOINCREMENT,
    "nome_autor" TEXT
);
"""


tabela_cliente = """
CREATE TABLE IF NOT EXISTS "cliente" (
    "id_cliente" INTEGER PRIMARY KEY AUTOINCREMENT,
    "nome_cliente" VARCHAR(100) NOT NULL,
    "telefone" VARCHAR(50),
    "endereco" VARCHAR(50) NOT NULL,
    "cpf" VARCHAR(50) NOT NULL,
    "tipo" VARCHAR(50) NOT NULL
);
"""


tabela_editora = """
CREATE TABLE IF NOT EXISTS "editora" (
    "id_editora" INTEGER PRIMARY KEY AUTOINCREMENT,
    "nome_editora" VARCHAR(100)
);
"""


tabela_cat = """
CREATE TABLE IF NOT EXISTS "categoria" (
    "id_categoria" INTEGER PRIMARY KEY AUTOINCREMENT,
    "nome_categoria" VARCHAR(100) NOT NULL
);
"""


tabela_emprestimo = """
CREATE TABLE IF NOT EXISTS "emprestimo" (
    "id_emprestimo" INTEGER PRIMARY KEY AUTOINCREMENT,
    "nome_emprestimo" VARCHAR(100) NOT NULL,
    "id_cliente" INT,
    "id_livro" INT,
    "data_emprestimo" VARCHAR(50),
    "data_devolucao" VARCHAR(50),
    CONSTRAINT "fk_emprestimo_cliente" FOREIGN KEY ("id_cliente") REFERENCES "cliente"("id_cliente"),
    CONSTRAINT "fk_emprestimo_livro" FOREIGN KEY ("id_livro") REFERENCES "livro"("id_livro")
);
"""


trigger_emprestar = """
CREATE TRIGGER IF NOT EXISTS trg_emprestar
AFTER INSERT ON emprestimo
BEGIN
    UPDATE livro SET status = 'Indisponivel' WHERE id_livro = NEW.id_livro;
END;
"""


trigger_devolver = """
CREATE TRIGGER IF NOT EXISTS trg_devolver
AFTER UPDATE OF data_devolucao ON emprestimo
BEGIN
    UPDATE livro SET status = 'Disponivel' WHERE id_livro = NEW.id_livro;
END;
"""


tabela_login = """
CREATE TABLE IF NOT EXISTS login (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario TEXT NOT NULL,
    senha TEXT NOT NULL
);
"""