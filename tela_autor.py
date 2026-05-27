import tkinter as tk
from tkinter import messagebox
import banco_dados as bd


def montar_tela_autor(container, funcao_voltar):
    for widget in container.winfo_children():
        widget.destroy()


    tk.Button(container, text="←", command=funcao_voltar, fg="black").pack(anchor="nw", padx=10, pady=5)
    tk.Label(container, text="Cadastro de Autor", font=("Arial", 14, "bold")).pack(pady=10)
    tk.Label(container, text="Nome do Autor", font=("Arial", 10, "bold")).pack(pady=5)


    ent_nome = tk.Entry(container, width=40)
    ent_nome.pack()


    id_editando = [None]


    def limpar_campos():
        ent_nome.delete(0, tk.END)
        id_editando[0] = None
        btn_salvar.config(text="Cadastrar Autor", bg="green")


    def preencher_para_editar(autor):
        # autor = (nome_autor, id_autor) ← ordem real da sua tabela
        limpar_campos()
        id_editando[0] = autor[1]    
        ent_nome.insert(0, autor[0])
        btn_salvar.config(text="Atualizar Autor", bg="orange")


    def salvar():
        nome = ent_nome.get()


        if not nome:
            messagebox.showwarning("Aviso", "Preencha todos os campos!")
            return


        if id_editando[0] is None:
            bd.db_cadastrar_autor(nome)
            messagebox.showinfo("Sucesso", "Autor cadastrado com sucesso!")
        else:
            bd.db_atualizar_autor(id_editando[0], nome)
            messagebox.showinfo("Sucesso", "Autor atualizado com sucesso!")


        limpar_campos()
        atualizar_lista()


    btn_salvar = tk.Button(container, text="Cadastrar Autor", command=salvar, bg="green", fg="white")
    btn_salvar.pack(pady=10)


    tk.Label(container, text="Autores Cadastrados:", font=("Arial", 10, "bold")).pack(pady=10)


    lista_frame = tk.Frame(container)
    lista_frame.pack(fill="both", expand=True, padx=20)


    def atualizar_lista():
        for widget in lista_frame.winfo_children():
            widget.destroy()


        autores = bd.db_listar_autor()
        for idx, a in enumerate(autores):
            # a[0] = nome_autor | a[1] = id_autor


            tk.Button(lista_frame, text="X", fg="white", bg="red",
                      command=lambda id_a=a[1]: deletar(id_a)  # ← a[1] é o ID
                      ).grid(row=idx, column=0, padx=5, pady=2)


            tk.Button(lista_frame, text="✏", fg="white", bg="orange",
                      command=lambda autor=a: preencher_para_editar(autor)
                      ).grid(row=idx, column=1, padx=5, pady=2)


            texto = f"ID: {a[1]} | Autor: {a[0]}"  # ← a[1] é o ID, a[0] é o nome
            tk.Label(lista_frame, text=texto).grid(row=idx, column=2, sticky="w")


    def deletar(id_a):
        if messagebox.askyesno("Confirmar", "Deseja excluir este autor?"):
            bd.db_deletar_autor(id_a)
            atualizar_lista()


    atualizar_lista()