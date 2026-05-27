import tkinter as tk
from tkinter import ttk, messagebox
import banco_dados as bd
import banco_dados


def montar_tela_livro(root, voltar):
    for widget in root.winfo_children():
        widget.destroy()
    banco_dados.centralizar_janela(root, 500, 460)
    container = tk.Frame(root)
    container.pack(fill="both", expand=True)


    tk.Button(container, text="←", command=voltar, fg="black").pack(anchor="nw", padx=10, pady=5)
    tk.Label(container, text="Cadastro de Livros", font=("Arial", 14, "bold")).pack(pady=10)


    tk.Label(container, text="Título do Livro:", font=("Arial", 10, "bold")).pack(pady=5)
    ent_titulo = tk.Entry(container, width=40)
    ent_titulo.pack()


    conn = bd.conectar()
    cur  = conn.cursor()


    cur.execute("SELECT id_autor, nome_autor FROM autor ORDER BY nome_autor")
    autores = cur.fetchall()
    map_autor = {nome: aid for aid, nome in autores}


    tk.Label(container, text="Autor:", font=("Arial", 10, "bold")).pack(pady=5)
    cb_autor = ttk.Combobox(container, width=38, state="readonly")
    cb_autor['values'] = [nome for _, nome in autores]
    cb_autor.pack()


    cur.execute("SELECT id_categoria, nome_categoria FROM categoria ORDER BY nome_categoria")
    categorias = cur.fetchall()
    map_categoria = {nome: cid for cid, nome in categorias}


    tk.Label(container, text="Categoria:", font=("Arial", 10, "bold")).pack(pady=5)
    cb_categoria = ttk.Combobox(container, width=38, state="readonly")
    cb_categoria['values'] = [nome for _, nome in categorias]
    cb_categoria.pack()


    cur.execute("SELECT id_editora, nome_editora FROM editora ORDER BY nome_editora")
    editoras = cur.fetchall()
    map_editora = {nome: eid for eid, nome in editoras}


    tk.Label(container, text="Editora:", font=("Arial", 10, "bold")).pack(pady=5)
    cb_editora = ttk.Combobox(container, width=38, state="readonly")
    cb_editora['values'] = [nome for _, nome in editoras]
    cb_editora.pack()


    conn.close()


    # Guarda o ID do livro sendo editado (None = modo cadastro)
    id_editando = [None]


    def limpar_campos():
        ent_titulo.delete(0, tk.END)
        cb_autor.set("")
        cb_categoria.set("")
        cb_editora.set("")
        id_editando[0] = None
        btn_salvar.config(text="Cadastrar Livro", bg="green")


    def preencher_para_editar(livro):
        # livro = (id_livro, nome_autor, nome_editora, nome_categoria, nome_livro, status)
        limpar_campos()
        id_editando[0] = livro[0]
        ent_titulo.insert(0, livro[4])
        cb_autor.set(livro[1])
        cb_editora.set(livro[2])
        cb_categoria.set(livro[3])
        btn_salvar.config(text="Atualizar Livro", bg="orange")


    def salvar():
        titulo    = ent_titulo.get()
        autor     = map_autor.get(cb_autor.get())
        categoria = map_categoria.get(cb_categoria.get())
        editora   = map_editora.get(cb_editora.get())


        if not (titulo and autor and categoria and editora):
            messagebox.showwarning("Aviso", "Preencha todos os campos!")
            return


        if id_editando[0] is None:
            # MODO CADASTRO
            bd.db_cadastrar_livro(titulo, autor, editora, categoria)
            messagebox.showinfo("Sucesso", "Livro cadastrado com sucesso!")
        else:
            # MODO UPDATE
            bd.db_atualizar_livro(id_editando[0], titulo, autor, editora, categoria)
            messagebox.showinfo("Sucesso", "Livro atualizado com sucesso!")


        limpar_campos()
        atualizar_lista()


    btn_salvar = tk.Button(container, text="Cadastrar Livro", command=salvar, bg="green", fg="white")
    btn_salvar.pack(pady=10)


    tk.Label(container, text="Livros Cadastrados:", font=("Arial", 10, "bold")).pack(pady=10)


    lista_frame = tk.Frame(container)
    lista_frame.pack(fill="both", expand=True, padx=20)


    def atualizar_lista():
        for widget in lista_frame.winfo_children():
            widget.destroy()


        livros = bd.db_listar_livros()
        for idx, l in enumerate(livros):
            id_livro       = l[0]
            nome_autor     = l[1]
            nome_editora   = l[2]
            nome_categoria = l[3]
            nome_livro     = l[4]
            status         = l[5]


            # Botão deletar
            tk.Button(lista_frame, text="X", fg="white", bg="red",
                      command=lambda id_l=id_livro: deletar(id_l)
                      ).grid(row=idx, column=0, padx=5, pady=2)


            # Botão editar
            tk.Button(lista_frame, text="✏", fg="white", bg="orange",
                      command=lambda livro=l: preencher_para_editar(livro)
                      ).grid(row=idx, column=1, padx=5, pady=2)


            texto = f"ID: {id_livro} | Livro: {nome_livro} | Autor: {nome_autor} | Editora: {nome_editora} | Gênero: {nome_categoria} | Status: {status}"
            tk.Label(lista_frame, text=texto, font=("Arial", 9)).grid(row=idx, column=2, sticky="w")


    def deletar(id_l):
        if messagebox.askyesno("Confirmar", "Deseja excluir este livro?"):
            bd.db_deletar_livro(id_l)
            atualizar_lista()


    atualizar_lista()