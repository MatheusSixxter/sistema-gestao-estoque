# 📦 SGE — Sistema de Gestão de Estoque

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.1.1-092E20?logo=django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white)
![DRF](https://img.shields.io/badge/Django_REST_Framework-API-red?logo=django)
![JWT](https://img.shields.io/badge/JWT-Authentication-black?logo=jsonwebtokens)
![Status](https://img.shields.io/badge/Status-Em%20desenvolvimento-yellow)

Sistema web desenvolvido com **Python e Django**, voltado ao gerenciamento e controle de estoque, com foco na organização de produtos, fornecedores, movimentações e acompanhamento de indicadores operacionais.

O projeto utiliza uma arquitetura modular, separando as responsabilidades em aplicações independentes, além de implementar regras de negócio para o controle de inventário, autenticação e gerenciamento de permissões.

Além da interface web, o sistema conta com uma **API REST desenvolvida com Django REST Framework**, permitindo o acesso aos recursos da aplicação por meio de endpoints protegidos por autenticação e controle de permissões.

---

## 🚀 Funcionalidades

### 📊 Dashboard gerencial
- Visualização de indicadores relacionados aos produtos e ao estoque.
- Métricas para acompanhamento das movimentações.
- Cálculo automático de informações do inventário.
- Visão geral dos dados para auxiliar na tomada de decisões.

### 📦 Gestão de produtos
- Cadastro, consulta, edição e exclusão de produtos.
- Associação de produtos a marcas e categorias.
- Organização e gerenciamento das informações dos produtos.
- Controle das quantidades disponíveis em estoque.

### 🏷️ Gestão de cadastros
- Gerenciamento de fornecedores.
- Cadastro e gerenciamento de marcas.
- Cadastro e gerenciamento de categorias.
- Relacionamento entre produtos e seus respectivos cadastros.

### 📥 Controle de entradas
- Registro de entrada de produtos no estoque.
- Atualização automática das quantidades disponíveis.
- Histórico das movimentações de entrada.

### 📤 Controle de saídas
- Registro de saída de produtos.
- Atualização automática do inventário.
- Controle das movimentações de saída.

### 🔐 Autenticação e permissões
- Sistema de autenticação de usuários.
- Controle de acesso às funcionalidades.
- Utilização do sistema de permissões do Django.
- Proteção das operações conforme as permissões atribuídas aos usuários.

---

## 🔌 API REST

O projeto também disponibiliza uma API REST desenvolvida com **Django REST Framework (DRF)**, permitindo a integração com outros sistemas e o acesso estruturado aos recursos de gerenciamento de estoque.

A API contempla operações relacionadas às principais entidades do sistema, seguindo os princípios de uma arquitetura REST.

### Recursos da API

- Gerenciamento de produtos.
- Gerenciamento de marcas.
- Gerenciamento de categorias.
- Gerenciamento de fornecedores.
- Controle de entradas de estoque.
- Controle de saídas de estoque.

### 🔐 Autenticação e segurança

A API conta com mecanismos de autenticação e controle de permissões, utilizando:

- **JWT (JSON Web Token):** autenticação baseada em tokens.
- **SimpleJWT:** implementação da autenticação JWT no Django REST Framework.
- **Permissions:** controle de acesso às operações e recursos da API.
- **Autenticação de usuários:** proteção dos endpoints conforme as regras de acesso estabelecidas.

### Tecnologias da API

- Django REST Framework.
- SimpleJWT.
- Python.
- Django.

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| Django | Framework backend |
| Django REST Framework | Desenvolvimento de APIs REST |
| SimpleJWT | Autenticação JWT para APIs |
| PostgreSQL | Banco de dados relacional |
| HTML5 | Estrutura das interfaces |
| CSS3 | Estilização |
| Bootstrap 5 | Interface responsiva |
| Git e GitHub | Versionamento de código |
| Flake8 | Análise estática e padronização |

---

## 📁 Estrutura do projeto

O sistema possui uma arquitetura modular baseada em aplicações Django, permitindo a separação das responsabilidades e facilitando a manutenção e evolução do código.

```text
sistema-gestao-estoque/
│
├── accounts/            # Gerenciamento de contas e usuários
├── app/                 # Configurações principais do projeto Django
├── authentication/      # Autenticação e controle de acesso
├── brands/              # Gerenciamento de marcas
├── categories/          # Gerenciamento de categorias
├── dashboards/          # Indicadores e dashboards gerenciais
├── inflows/             # Controle de entradas de estoque
├── outflows/            # Controle de saídas de estoque
├── products/            # Gerenciamento de produtos
├── suppliers/           # Gerenciamento de fornecedores
│
├── .flake8              # Configurações do Flake8
├── .gitignore           # Arquivos ignorados pelo Git
├── manage.py            # Gerenciador de comandos Django
├── requirements.txt     # Dependências do projeto
└── requirements_dev.txt # Dependências de desenvolvimento
```

### Organização modular

Cada aplicação possui uma responsabilidade específica dentro do sistema:

- **accounts:** gerenciamento de contas e usuários.
- **app:** configurações centrais, inicialização e roteamento do projeto.
- **authentication:** funcionalidades relacionadas à autenticação e segurança.
- **brands:** cadastro e gerenciamento de marcas.
- **categories:** organização dos produtos por categorias.
- **dashboards:** processamento e apresentação de indicadores gerenciais.
- **inflows:** registro e gerenciamento das entradas de estoque.
- **outflows:** registro e gerenciamento das saídas de estoque.
- **products:** gerenciamento das informações e quantidades dos produtos.
- **suppliers:** cadastro e gerenciamento de fornecedores.

---

## ⚙️ Instalação e execução local

### Pré-requisitos

Antes de iniciar, certifique-se de possuir:

- Python instalado.
- Git instalado.
- PostgreSQL instalado e configurado.
- Pip disponível para instalação de dependências.

### 1. Clone o repositório

```bash
git clone https://github.com/MatheusSixxter/sistema-gestao-estoque.git
```

Entre na pasta do projeto:

```bash
cd sistema-gestao-estoque
```

### 2. Crie o ambiente virtual

```bash
python -m venv venv
```

Ative o ambiente virtual.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

Para instalar as dependências específicas de desenvolvimento:

```bash
pip install -r requirements_dev.txt
```

### 4. Configure o banco de dados

Configure o PostgreSQL e ajuste as variáveis de ambiente necessárias conforme as configurações do projeto.

Não compartilhe credenciais, senhas ou chaves secretas no repositório.

### 5. Execute as migrações

```bash
python manage.py migrate
```

### 6. Crie um superusuário

```bash
python manage.py createsuperuser
```

Siga as instruções do terminal para criar suas credenciais administrativas.

### 7. Execute o servidor

```bash
python manage.py runserver
```

A aplicação estará disponível em:

```text
http://127.0.0.1:8000/
```

---

## 🧹 Qualidade de código

O projeto utiliza **Flake8** para análise estática do código Python, auxiliando na identificação de problemas de padronização e qualidade.

Para executar a análise:

```bash
flake8 .
```

As configurações estão centralizadas no arquivo `.flake8`.

---

## 🔄 Desenvolvimento e melhorias

O projeto possui espaço para evolução contínua, incluindo:

- Evolução e ampliação dos recursos da API REST.
- Aprimoramento dos mecanismos de autenticação e permissões.
- Melhorias nos indicadores e funcionalidades gerenciais.
- Evolução da arquitetura e manutenção do código.

---

## 🤝 Contribuição

Contribuições, sugestões e melhorias são bem-vindas.

1. Faça um fork do projeto.
2. Crie uma branch para sua funcionalidade:

```bash
git checkout -b feature/nova-funcionalidade
```

3. Realize suas alterações.
4. Faça o commit:

```bash
git commit -m "feat: adiciona nova funcionalidade"
```

5. Envie suas alterações:

```bash
git push origin feature/nova-funcionalidade
```

6. Abra um Pull Request descrevendo as alterações realizadas.

---

## 📄 Licença

Este projeto ainda não possui uma licença de distribuição definida.

---

## 👨‍💻 Autor

**Matheus Andrade de Souza**

Desenvolvedor com foco em Backend Python e Django, interessado em arquitetura de aplicações, desenvolvimento de APIs REST e soluções web.

- GitHub: [@MatheusSixxter](https://github.com/MatheusSixxter)
- LinkedIn: [Matheus Andrade](https://www.linkedin.com/in/matheus-andrade-de-souza-a31145423/)

---

<p align="center">
  Desenvolvido com Python e Django.
</p>
