def autenticar(usuario, senha):
    usuario_correto = "gustavo"
    senha_correta = "1234"

    return usuario == usuario_correto and senha == senha_correta

def sistema_login():
    tentativas = 3

    print("=== SISTEMA DE LOGIN ===")

    while tentativas > 0:
        usuario = input("Usuario: ")
        senha = input("Senha: ")

        if autenticar(usuario, senha):
            print("Login realizado com sucesso!")
            return
        else:
            tentativas -= 1
            print(f"Dados incorretos. Tentativas restantes: {tentativas}")
    
    print("Acesso bloqueado!")

sistema_login()