import tkinter as tk
from tkinter import messagebox  # Importante para mostrar avisos de erro


# Importações das suas telas
from tela_livro import montar_tela_livro
from tela_cliente import montar_tela_cliente
from tela_editora import montar_tela_editora
from tela_cat import montar_tela_categoria
from tela_autor import montar_tela_autor
from tela_emprestimo import montar_tela_emprestimo
import backup
import datetime


# Importação do banco de dados
from banco_dados import verificar_login


data_atual = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
nome_backup = f"./backup/backup_banco_{data_atual}.db"


# ==================== FUNÇÃO DE LOGIN =====================
    # Limpa qualquer coisa que esteja na janela (caso volte de outra tela)
def montar_tela_login():
    for widget in root.winfo_children():
        widget.destroy()


    tk.Label(root, text="Login do Sistema", font=("Arial", 18, "bold")).pack(pady=30)


    # Campo de Usuário
    tk.Label(root, text="Usuário:", font=("Arial", 11)).pack(pady=5)
    campo_usuario = tk.Entry(root, font=("Arial", 12), width=30)
    campo_usuario.pack(pady=5)


    # Campo de Senha
    tk.Label(root, text="Senha:", font=("Arial", 11)).pack(pady=5)
    campo_senha = tk.Entry(root, font=("Arial", 12), width=30, show="*") # O show="*" esconde a senha
    campo_senha.pack(pady=5)


    # Função interna que o botão "Entrar" vai executar
    def acao_autenticar():
        usuario_digitado = campo_usuario.get()
        senha_digitada = campo_senha.get()


        # Chama a função lá do seu arquivo banco_dados.py
        if verificar_login(usuario_digitado, senha_digitada):
            # Se o banco retornar True, avançamos para o menu principal!
            montar_menu_principal()
        else:
            # Se retornar False, exibe um alerta na tela
            messagebox.showerror("Erro", "Usuário ou senha incorretos!")


    # Botão de Entrar
    tk.Button(root, text="Entrar", command=acao_autenticar,
              width=20, height=2, bg="gray", fg="white", font=("Arial", 11, "bold")).pack(pady=30)




# ==================== MENU PRINCIPAL ====================
def montar_menu_principal():
    # Limpa a tela de login para desenhar o menu
    for widget in root.winfo_children():
        widget.destroy()


    tk.Label(root, text="Bem-vindo ao Sistema", font=("Arial", 16)).pack(pady=20)
   
    tk.Button(root, text="Abrir Cadastro de Livros",
            command=lambda: montar_tela_livro(root, montar_menu_principal),
            width=50, height=3, bg="blue", fg="white").pack(pady=10)
   
    tk.Button(root, text="Abrir Empréstimos",
            command=lambda: montar_tela_emprestimo(root, montar_menu_principal),
            width=50, height=3, bg="green", fg="white").pack(pady=10)
   
    tk.Button(root, text="Abrir Cadastro de Cliente",
            command=lambda: montar_tela_cliente(root, montar_menu_principal),
            width=30, height=2).pack(pady=10)
   
    tk.Button(root, text="Abrir Cadastro de Editora",
            command=lambda: montar_tela_editora(root, montar_menu_principal),
            width=30, height=2).pack(pady=10)
   
    tk.Button(root, text="Abrir Cadastro de Categoria",
            command=lambda: montar_tela_categoria(root, montar_menu_principal),
            width=30, height=2).pack(pady=10)
   
    tk.Button(root, text="Abrir Cadastro de Autor",
            command=lambda: montar_tela_autor(root, montar_menu_principal),
            width=30, height=2).pack(pady=10)
   
    tk.Button(root,text="REALIZAR BACKUP",width=25,height=2, bg="#39A7FC", fg="white", command=lambda:backup.realizar_backup('biblioteca.db',nome_backup)).pack(pady=10)


# ==================== INICIALIZAÇÃO DO APP ====================
root = tk.Tk()
root.title("Sistema de Biblioteca Escolar")
root.geometry("500x600")


montar_tela_login()


root.mainloop()