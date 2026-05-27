import tkinter as tk
from tkinter import ttk, messagebox
import banco_dados as bd
import banco_dados


def montar_tela_emprestimo(root, voltar):
    for widget in root.winfo_children():
        widget.destroy()


    container = tk.Frame(root)
    container.pack(fill="both", expand=True)
    banco_dados.centralizar_janela(root, 400, 460)
    tk.Button(container, text="←", command=voltar, fg="black").pack(anchor="nw", padx=10, pady=5)
    tk.Label(container, text="Empréstimo de Livros", font=("Arial", 14, "bold")).pack(pady=10)


    conn = bd.conectar()
    cur  = conn.cursor()


    # --- Carrega Clientes ---
    cur.execute("SELECT id_cliente, nome_cliente FROM cliente ORDER BY nome_cliente")
    clientes = cur.fetchall()
    map_cliente = {nome: cid for cid, nome in clientes}


    tk.Label(container, text="Cliente:", font=("Arial", 10, "bold")).pack(pady=5)
    cb_cliente = ttk.Combobox(container, width=38, state="readonly")
    cb_cliente['values'] = [nome for _, nome in clientes]
    cb_cliente.pack()


    # --- Carrega Livros Disponíveis ---
    cur.execute("SELECT id_livro, nome_livro FROM livro WHERE status = 'Disponivel' ORDER BY nome_livro")
    livros = cur.fetchall()
    map_livro = {nome: lid for lid, nome in livros}


    tk.Label(container, text="Livro:", font=("Arial", 10, "bold")).pack(pady=5)
    cb_livro = ttk.Combobox(container, width=38, state="readonly")
    cb_livro['values'] = [nome for _, nome in livros]
    cb_livro.pack()


    conn.close()


    # --- FUNÇÃO: EMAPRESTAR (COM A ORDEM CORRIGIDA) ---
    def map_emprestar():
        cliente = map_cliente.get(cb_cliente.get())
        livro   = map_livro.get(cb_livro.get())


        if cliente and livro:
            bd.db_cadastrar_emprestimo(cliente, livro)
            messagebox.showinfo("Sucesso", "Empréstimo registrado!")
           
            # 1. Primeiro limpamos os campos visuais
            cb_cliente.set("")
            cb_livro.set("")
           
            # 2. Chamamos o recarregamento dos livros imediatamente após a mudança no banco
            recarregar_livros()
           
            # 3. Por fim, atualizamos a lista de empréstimos na tela
            atualizar_lista()
        else:
            messagebox.showwarning("Aviso", "Selecione o cliente e o livro!")


    def recarregar_livros():
        conn = bd.conectar()
        cur  = conn.cursor()
        cur.execute("SELECT id_livro, nome_livro FROM livro WHERE status = 'Disponivel' ORDER BY nome_livro")
        livros_atualizados = cur.fetchall()
        conn.close()
       
        # Limpa e atualiza o mapeamento
        map_livro.clear()
        map_livro.update({nome: lid for lid, nome in livros_atualizados})
       
        # Atualiza os valores do Combobox
        cb_livro['values'] = [nome for _, nome in livros_atualizados]
       
        # Força o Tkinter a processar a atualização visual da interface imediatamente
        root.update_idletasks()


    tk.Button(container, text="Emprestar", command=map_emprestar, bg="green", fg="white").pack(pady=10)
    tk.Label(container, text="Empréstimos Ativos:", font=("Arial", 10, "bold")).pack(pady=5)


    lista_frame = tk.Frame(container)
    lista_frame.pack(fill="both", expand=True, padx=20)




    # --- FUNÇÃO: DEVOLVER LIVRO (DEVE FICAR NO TOPO) ---
    def devolver(id_emprestimo):
        if messagebox.askyesno("Confirmar", "Confirmar devolução?"):
            bd.db_devolver_livro(id_emprestimo)
            messagebox.showinfo("Sucesso", "Livro devolvido!")
            atualizar_lista()
            recarregar_livros()


    # --- FUNÇÃO: ATUALIZAR LISTA DE EMPRÉSTIMOS ---
    def atualizar_lista():
        for widget in lista_frame.winfo_children():
            widget.destroy()


        emprestimos = bd.db_listar_emprestimos()
       
        for idx, e in enumerate(emprestimos):
            id_emprestimo   = e[0]
            cliente         = e[1]
            livro           = e[2]
            data_emprestimo = e[3]
            data_devolucao  = e[4]
            situacao        = e[5] # Pega o 'ATIVO' ou 'CONCLUIDO' calculado pelo MAX(id_emprestimo)


            if situacao == 'ATIVO':
                btn_dev = tk.Button(lista_frame, text="Devolver", bg="orange",
                                    command=lambda eid=id_emprestimo: devolver(eid))
                btn_dev.grid(row=idx, column=0, padx=5, pady=2)
               
                texto = f"{cliente} | {livro} | Emprestado em: {data_emprestimo} | Prazo Limite: {data_devolucao}"
                lbl = tk.Label(lista_frame, text=texto, fg="black")
                lbl.grid(row=idx, column=1, sticky="w")
            else:
                lbl_status = tk.Label(lista_frame, text="✔ Entregue", fg="green", font=("Arial", 9, "bold"))
                lbl_status.grid(row=idx, column=0, padx=5, pady=2)
               
                texto = f"{cliente} | {livro} | Emprestado em: {data_emprestimo} | Devolvido em: {data_devolucao}"
                lbl = tk.Label(lista_frame, text=texto, fg="gray")
                lbl.grid(row=idx, column=1, sticky="w")
               
    atualizar_lista()