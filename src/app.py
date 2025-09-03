idade =input("qual sua idade?")
nome =input("qual seu nome?")
linguagem =input("qual sua linguaguem favorita?")
print(f"entao seu nome e {nome},sua idade e {idade} ea sua linguaguem favorita e {linguagem}")
atual = int(input("digite sua data atual:"))
nascimento = int(input("digite sua data de nascimento: "))
calcule = nascimento-atual
print("a soma e ",calcule)
mensagem = f"""
ola, {nome}!
voce tem {idade} anos e gosta de {linguagem} seja bem-vindo!
"""
print(mensagem)