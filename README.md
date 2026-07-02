# Consultor de CEP em Python

Projeto desenvolvido em Python para consultar informações de endereço a partir de um CEP utilizando a API pública ViaCEP.

O programa permite que o usuário digite um CEP, valida a entrada, consulta os dados na internet, exibe o endereço encontrado e salva um histórico de consultas em arquivo de texto.

Este projeto foi desenvolvido com foco em praticar o uso de APIs, requisições HTTP, JSON, funções, tratamento de erros e manipulação de arquivos.

---

## ✨ Funcionalidades

- Consultar informações de endereço a partir de um CEP
- Validar se o CEP possui 8 dígitos numéricos
- Consultar a API ViaCEP
- Exibir informações do endereço:
  - CEP
  - Logradouro
  - Bairro
  - Cidade
  - Estado
- Identificar CEP inexistente
- Tratar erro de conexão com a internet
- Salvar o histórico de consultas em um arquivo `.txt`
- Evitar salvar CEPs duplicados no histórico
- Permitir consultar vários CEPs sem reiniciar o programa

---

## 🛠️ Tecnologias utilizadas

- Python 3
- Biblioteca Requests
- API ViaCEP

---

## 📚 Conceitos praticados

Durante o desenvolvimento deste projeto foram utilizados os seguintes conceitos:

- Variáveis
- Funções (`def`)
- Parâmetros
- `return`
- Estruturas condicionais (`if`, `elif`, `else`)
- Estrutura de repetição (`while`)
- Validação de entrada com `len()` e `isdigit()`
- Operador `and`
- Dicionários
- Acesso a chaves de dicionários
- API pública
- Requisições HTTP com `requests.get()`
- Conversão de JSON para dicionário com `.json()`
- Tratamento de erros com `try/except`
- Uso de `None` para representar ausência de dados
- Verificação com `is None`
- Manipulação de arquivos com `with open()`
- Leitura de arquivos (`r`)
- Escrita em arquivos (`a`)
- Verificação de dados duplicados com `in`

---

## 📁 Estrutura do projeto

    consultor-de-cep-python/
    │
    ├── main.py
    ├── README.md
    ├── requirements.txt
    └── historico.txt

> O arquivo `historico.txt` é criado automaticamente quando uma consulta válida é salva no histórico.

---

## ▶️ Como executar

Clone o repositório:

    git clone https://github.com/Edelly-Nogueira/consultor-de-cep-python.git

Entre na pasta do projeto:

    cd consultor-de-cep-python

Instale as dependências:

    pip install -r requirements.txt

Execute o programa:

    python main.py

---

## 💻 Exemplo de uso

    Digite o CEP: 01310000

    === Endereço Encontrado ===
    CEP: 01310-000
    Logradouro: Avenida Paulista
    Bairro: Bela Vista
    Cidade: São Paulo
    Estado: SP
    CEP salvo no histórico.

---

## 🚀 Melhorias futuras

Este projeto foi desenvolvido de forma simples para consolidar conceitos de Python e APIs.

Algumas melhorias planejadas são:

- Salvar o histórico em formato JSON
- Criar uma opção para visualizar o histórico pelo próprio programa
- Criar uma opção para limpar o histórico
- Melhorar a validação para aceitar CEP com hífen
- Separar o código em módulos
- Adicionar tratamento mais específico para diferentes erros de conexão

---

## 👨‍💻 Autor

Francisco Edelly da Silva Nogueira

Projeto desenvolvido durante minha jornada de estudos em Python com foco em lógica de programação, APIs e construção de portfólio.