import tkinter as tk
from tkinter import messagebox
from banco_dados import verificar_login

def montar_tela_login(root, proxima_tela):
    # Limpa qualquer widget que já esteja na janela
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="Login do Sistema", font=("Arial", 18, "bold")).pack(pady=30)

    # Campos de texto
    tk.Label(root, text="Usuário:", font=("Arial", 11)).pack(pady=5)
    campo_usuario = tk.Entry(root, font=("Arial", 12), width=30)
    campo_usuario.pack(pady=5)

    tk.Label(root, text="Senha:", font=("Arial", 11)).pack(pady=5)
    campo_senha = tk.Entry(root, font=("Arial", 12), width=30, show="*")
    campo_senha.pack(pady=5)

    # Função interna para o botão
    def acao_autenticar():
        usuario_digitado = campo_usuario.get()
        senha_digitada = campo_senha.get()

        if verificar_login(usuario_digitado, senha_digitada):
            # Se der certo, executa a função que o main passou para cá!
            proxima_tela()
        else:
            messagebox.showerror("Erro", "Usuário ou senha incorretos!")

    tk.Button(root, text="Entrar", command=acao_autenticar,
              width=20, height=2, bg="green", fg="white", font=("Arial", 11, "bold")).pack(pady=30)