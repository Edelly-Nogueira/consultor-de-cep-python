import requests

def validar_cep(cep):
    return len(cep) == 8 and cep.isdigit()

def exibir_endereco(dados):
    print("\n=== Endereço Encontrado ===")
    print(f"CEP: {dados['cep']}")
    print(f"Logradouro: {dados['logradouro']}")
    print(f"Bairro: {dados['bairro']}")
    print(f"Cidade: {dados['localidade']}")
    print(f"Estado: {dados['uf']}")

def consultar_cep(cep):
        
    url = "https://viacep.com.br/ws/" + cep + "/json/"

    try:
        resposta = requests.get(url)
        dados = resposta.json()
        return dados
    except:
        return None

def salvar_historico (dados):
    
    with open("historico.txt", "a", encoding="utf-8") as arquivo: 

        arquivo.write(
            f"{dados['cep']} - {dados['logradouro']}, {dados['bairro']}, {dados['localidade']}/{dados['uf']}\n"
        )

def cep_duplicado(cep):
    try:
        with open("historico.txt", "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read()

        return cep in conteudo
    
    except FileNotFoundError:

        return False

while True:

    cep = input("Digite o CEP: ")

    if validar_cep(cep):

        dados = consultar_cep(cep)

        if dados is None:
            print("Erro de conexão. Tente novamente mais tarde.")

        elif "erro" in dados:
            print("CEP não encontrado.")

        else: 
            exibir_endereco(dados)         

            if not cep_duplicado(dados["cep"]):
                salvar_historico(dados)
                print("CEP salvo no histórico.")
            
            else:
                print("Esse CEP já está no histórico.")

    else:
        print("CEP inválido. Certifique-se de digitar apenas números e com 8 dígitos.")


    continuar = input("\nDeseja consultar outro CEP? (s/n): ").lower()
    if continuar == "n":
        print("Encerrando o programa.")
        break   