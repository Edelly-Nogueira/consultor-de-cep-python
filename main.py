import requests


# Valida se o CEP possui exatamente 8 dígitos numéricos
def validar_cep(cep):
    return len(cep) == 8 and cep.isdigit()


# Exibe na tela os dados principais do endereço retornado pela API
def exibir_endereco(dados):
    print("\n=== Endereço Encontrado ===")
    print(f"CEP: {dados['cep']}")
    print(f"Logradouro: {dados['logradouro']}")
    print(f"Bairro: {dados['bairro']}")
    print(f"Cidade: {dados['localidade']}")
    print(f"Estado: {dados['uf']}")

# Consulta a API ViaCEP usando o CEP digitado pelo usuário
def consultar_cep(cep):
    url = "https://viacep.com.br/ws/" + cep + "/json/"

    try:
        resposta = requests.get(url)
        dados = resposta.json()
        return dados

    # Se acontecer algum erro na conexão ou na resposta da API, retorna None
    except:
        return None


# Salva o endereço consultado no arquivo de histórico
def salvar_historico(dados):
    with open("historico.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(
            f"{dados['cep']} - {dados['logradouro']}, {dados['bairro']}, {dados['localidade']}/{dados['uf']}\n"
        )


# Verifica se o CEP já foi salvo anteriormente no histórico
def cep_duplicado(cep):
    try:
        with open("historico.txt", "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read()

        return cep in conteudo

    # Se o histórico ainda não existir, significa que não há CEP duplicado
    except FileNotFoundError:
        return False


# Loop principal do programa: permite consultar vários CEPs sem reiniciar
while True:
    cep = input("Digite o CEP: ")

    # Só consulta a API se o CEP passar pela validação básica
    if validar_cep(cep):
        dados = consultar_cep(cep)

        # Trata erro de conexão ou falha na API
        if dados is None:
            print("Erro de conexão. Tente novamente mais tarde.")

        # Trata CEP inexistente retornado pela API
        elif "erro" in dados:
            print("CEP não encontrado.")

        # Se deu tudo certo, exibe o endereço e salva no histórico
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