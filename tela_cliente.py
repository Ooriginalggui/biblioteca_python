import tkinter as tk
from tkinter import messagebox
import banco_dados as bd


def montar_tela_cliente(container, funcao_voltar):
    for widget in container.winfo_children():
        widget.destroy()


    tk.Button(container, text="←", command=funcao_voltar, fg="black").pack(anchor="nw", padx=10, pady=5)
    tk.Label(container, text="Cadastro de Clientes", font=("Arial", 14, "bold")).pack(pady=10)


    tk.Label(container, text="Nome do Cliente:", font=("Arial", 10, "bold")).pack(pady=5)
    ent_nome = tk.Entry(container, width=40)
    ent_nome.pack()


    tk.Label(container, text="Telefone do Cliente:", font=("Arial", 10, "bold")).pack(pady=5)
    ent_fone = tk.Entry(container, width=40)
    ent_fone.pack()


    tk.Label(container, text="Endereço do Cliente:", font=("Arial", 10, "bold")).pack(pady=5)
    ent_endereco = tk.Entry(container, width=40)
    ent_endereco.pack()


    tk.Label(container, text="CPF do Cliente:", font=("Arial", 10, "bold")).pack(pady=5)
    ent_cpf = tk.Entry(container, width=40)
    ent_cpf.pack()


    # --- NOVO: Seleção de Tipo (Diretor ou Aluno) ---
    tk.Label(container, text="Tipo de Cliente:", font=("Arial", 10, "bold")).pack(pady=5)
   
    # Frame para organizar os botões de seleção lado a lado
    frame_tipo = tk.Frame(container)
    frame_tipo.pack()
   
    # Variável que guarda o texto selecionado (começa com "Aluno" por padrão)
    var_tipo = tk.StringVar(value="Aluno")
   
    rb_aluno = tk.Radiobutton(frame_tipo, text="Aluno", variable=var_tipo, value="Aluno")
    rb_aluno.pack(side="left", padx=10)
   
    rb_diretor = tk.Radiobutton(frame_tipo, text="Diretor", variable=var_tipo, value="Diretor")
    rb_diretor.pack(side="left", padx=10)
    # ------------------------------------------------


    # Guarda o ID do cliente sendo editado (None = modo cadastro)
    id_editando = [None]


    def limpar_campos():
        ent_nome.delete(0, tk.END)
        ent_fone.delete(0, tk.END)
        ent_endereco.delete(0, tk.END)
        ent_cpf.delete(0, tk.END)
        var_tipo.set("Aluno") # NOVO: Reseta para o padrão
        id_editando[0] = None
        btn_salvar.config(text="Cadastrar Cliente", bg="green")


    def preencher_para_editar(cliente):
        # cliente = (id, nome, telefone, endereco, cpf, tipo) <- NOVO: assumindo que o tipo é o índice 5
        limpar_campos()
        id_editando[0] = cliente[0]
        ent_nome.insert(0, cliente[1])
        ent_fone.insert(0, cliente[2])
        ent_endereco.insert(0, cliente[3])
        ent_cpf.insert(0, cliente[4])
       
        # NOVO: Verifica se o cliente tem o campo tipo salvo e preenche, se não tiver, mantém Aluno
        if len(cliente) > 5 and cliente[5]:
            var_tipo.set(cliente[5])
           
        btn_salvar.config(text="Atualizar Cliente", bg="orange")


    def salvar():
        nome     = ent_nome.get()
        fone     = ent_fone.get()
        endereco = ent_endereco.get()
        cpf      = ent_cpf.get()
        tipo     = var_tipo.get() # NOVO: Captura se é "Aluno" ou "Diretor"


        if not (nome and fone and endereco and cpf):
            messagebox.showwarning("Aviso", "Preencha todos os campos!")
            return


        if id_editando[0] is None:
            # MODO CADASTRO
            # NOVO: Incluído o parâmetro 'tipo' na função do banco
            bd.db_cadastrar_cliente(nome, fone, endereco, cpf, tipo)
            messagebox.showinfo("Sucesso", "Cliente cadastrado com sucesso!")
        else:
            # MODO UPDATE
            # NOVO: Incluído o parâmetro 'tipo' na função do banco
            bd.db_atualizar_cliente(id_editando[0], nome, fone, endereco, cpf, tipo)
            messagebox.showinfo("Sucesso", "Cliente atualizado com sucesso!")


        limpar_campos()
        atualizar_lista()


    btn_salvar = tk.Button(container, text="Cadastrar Cliente", command=salvar, bg="green", fg="white")
    btn_salvar.pack(pady=10)


    tk.Label(container, text="Clientes Cadastrados:", font=("Arial", 10, "bold")).pack(pady=10)


    lista_frame = tk.Frame(container)
    lista_frame.pack(fill="both", expand=True, padx=20)


    def atualizar_lista():
        for widget in lista_frame.winfo_children():
            widget.destroy()


        clientes = bd.db_listar_cliente()
        for idx, l in enumerate(clientes):
            # Botão deletar
            tk.Button(lista_frame, text="X", fg="white", bg="red",
                      command=lambda id_l=l[0]: deletar(id_l)
                      ).grid(row=idx, column=0, padx=5, pady=2)


            # Botão editar — passa o cliente inteiro para preencher os campos
            tk.Button(lista_frame, text="✏", fg="white", bg="orange",
                      command=lambda c=l: preencher_para_editar(c)
                      ).grid(row=idx, column=1, padx=5, pady=2)


            # NOVO: Exibe o Tipo na listagem se ele existir na tupla (índice 5)
            tipo_texto = f" | Tipo: {l[5]}" if len(l) > 5 else ""
            texto = f"ID: {l[0]} | Nome: {l[1]} | Tel: {l[2]} | End: {l[3]} | CPF: {l[4]}{tipo_texto}"
           
            tk.Label(lista_frame, text=texto).grid(row=idx, column=2, sticky="w")


    def deletar(id_l):
        if messagebox.askyesno("Confirmar", "Deseja excluir este cliente?"):
            bd.db_deletar_cliente(id_l)
            atualizar_lista()


    atualizar_lista()