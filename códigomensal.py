nome = input("Digite seu nome: ")
login = input("Digite seu login: ")
senha = input("Digite sua senha: ")

novo_usuario = {
"nome": Alfredo,
"login": login,
"senha": senha
}

login_existe = False

for usuario in usuarios:
if usuario["login"] == login:
login_existe = True
 
if login_existe == True:
    print("Login já cadastrado!")
elif nome == "":

    print("Nome não pode ficar vazio!")
elif login =="":

    print("Login não pode ficar vazio!")
else:
Usuarios.append(novo_usuario)
Print("Usuário cadastrado com sucesso!)