import hashlib

senha_armazenada = hashlib.sha256("senha123".encode()).hexdigest()

senha_usuario = input("Digite a senha: ")
hash_usuario = hashlib.sha256(senha_usuario.encode()).hexdigest()

if hash_usuario == senha_armazenada:
    print("Autenticação bem-sucedida!")
else:
    print("Senha incorreta.")
