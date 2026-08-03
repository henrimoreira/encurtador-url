# 🔗 Encurtador de URL

Um projeto simples desenvolvido em **Python** que utiliza a API da **Cutt.ly** para transformar URLs longas em links curtos de forma rápida através do terminal.

## 📌 Funcionalidades

* Encurta qualquer URL válida.
* Consome a API da Cutt.ly.
* Utiliza variáveis de ambiente para proteger a chave da API.
* Exibe mensagens de sucesso ou erro conforme a resposta da API.

## 🛠️ Tecnologias

* Python 3
* Requests
* Python Dotenv
* Cutt.ly API

## 📂 Estrutura do Projeto

```text
encurtador-url/
├── main.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## 🚀 Instalação

Clone o repositório:

```bash
git clone https://github.com/henrimoreira/encurtador-url.git
cd encurtador-url
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Ou instale manualmente:

```bash
pip install requests python-dotenv
```

## 🔑 Configuração

Crie um arquivo `.env` na raiz do projeto:

```env
api_key=SUA_CHAVE_DA_CUTTLY
```

Você pode obter sua chave gratuitamente criando uma conta na plataforma da Cutt.ly.

## ▶️ Executando

Execute o projeto com:

```bash
python main.py
```

## 💻 Exemplo

```text
Link da URL que deseja encurtar:
https://www.python.org/

URL encurtada:
https://cutt.ly/AbCdEfG
```

## 📚 Aprendizados

Este projeto foi desenvolvido para praticar conceitos como:

* Consumo de APIs REST
* Requisições HTTP com Python
* Manipulação de variáveis de ambiente
* Organização de projetos
* Tratamento básico de respostas da API

## 📄 Licença

Este projeto foi desenvolvido para fins de estudo e prática com Python.
