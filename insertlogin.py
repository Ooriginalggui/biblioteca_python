from banco_dados import cadastrar_usuario


usuario_teste = "adm"
senha_teste = "123"


print("Acessando o banco de dados...")
if cadastrar_usuario(usuario_teste, senha_teste):
    print("\n=========================================")
    print("O usuário foi gravado no banco.")
    print(f"Agora você pode logar usando:\nUsuário: {usuario_teste}\nSenha: {senha_teste}")
    print("=========================================")
else:
    print("Falha ao inserir o usuário. Verifique o erro acima.")