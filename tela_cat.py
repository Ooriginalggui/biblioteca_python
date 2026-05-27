import tkinter as tk
from tkinter import messagebox
import banco_dados as bd


def montar_tela_categoria(container, funcao_voltar):
    for widget in container.winfo_children():
        widget.destroy()


    tk.Button(container, text="←", command=funcao_voltar, fg="black").pack(anchor="nw", padx=10, pady=5)
    tk.Label(container, text="Cadastro de Categoria", font=("Arial", 14, "bold")).pack(pady=10)
    tk.Label(container, text="Nome da Categoria", font=("Arial", 10, "bold")).pack(pady=5)


    ent_nome = tk.Entry(container, width=40)
    ent_nome.pack()


    # Guarda o ID da categoria sendo editada (None = modo cadastro)
    id_editando = [None]


    def limpar_campos():
        ent_nome.delete(0, tk.END)
        id_editando[0] = None
        btn_salvar.config(text="Cadastrar Categoria", bg="green")


    def preencher_para_editar(categoria):
        # categoria = (id_categoria, nome_categoria)
        limpar_campos()
        id_editando[0] = categoria[0]
        ent_nome.insert(0, categoria[1])
        btn_salvar.config(text="Atualizar Categoria", bg="orange")


    def salvar():
        nome = ent_nome.get()


        if not nome:
            messagebox.showwarning("Aviso", "Preencha todos os campos!")
            return


        if id_editando[0] is None:
            # MODO CADASTRO
            bd.db_cadastrar_categoria(nome)
            messagebox.showinfo("Sucesso", "Categoria cadastrada com sucesso!")
        else:
            # MODO UPDATE
            bd.db_atualizar_categoria(id_editando[0], nome)
            messagebox.showinfo("Sucesso", "Categoria atualizada com sucesso!")


        limpar_campos()
        atualizar_lista()


    btn_salvar = tk.Button(container, text="Cadastrar Categoria", command=salvar, bg="green", fg="white")
    btn_salvar.pack(pady=10)


    tk.Label(container, text="Categorias Cadastradas:", font=("Arial", 10, "bold")).pack(pady=10)


    lista_frame = tk.Frame(container)
    lista_frame.pack(fill="both", expand=True, padx=20)


    def atualizar_lista():
        for widget in lista_frame.winfo_children():
            widget.destroy()


        categorias = bd.db_listar_categoria()
        for idx, c in enumerate(categorias):


            # Botão deletar
            tk.Button(lista_frame, text="X", fg="white", bg="red",
                      command=lambda id_c=c[0]: deletar(id_c)
                      ).grid(row=idx, column=0, padx=5, pady=2)


            # Botão editar
            tk.Button(lista_frame, text="✏", fg="white", bg="orange",
                      command=lambda categoria=c: preencher_para_editar(categoria)
                      ).grid(row=idx, column=1, padx=5, pady=2)


            texto = f"ID: {c[0]} | Categoria: {c[1]}"
            tk.Label(lista_frame, text=texto).grid(row=idx, column=2, sticky="w")


    def deletar(id_c):
        if messagebox.askyesno("Confirmar", "Deseja excluir esta categoria?"):
            bd.db_deletar_categoria(id_c)
            atualizar_lista()


    atualizar_lista()