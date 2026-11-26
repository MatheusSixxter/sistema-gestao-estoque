# 📦 SGE — Sistema de Gestão de Estoque

<p align="center">
  <img src="https://img.shields.io/badge/Python-Backend-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Django-6.1.1-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/DRF-3.18.3-red?style=for-the-badge&logo=django&logoColor=white" alt="Django REST Framework">
  <img src="https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/SimpleJWT-5.5.1-black?style=for-the-badge&logo=jsonwebtokens&logoColor=white" alt="SimpleJWT">
</p>

<p align="center">
  <strong>Sistema web para gerenciamento de estoque, controle de movimentações, gestão de produtos e acompanhamento de indicadores comerciais.</strong>
</p>

<p align="center">
  <a href="https://github.com/MatheusSixxter/sistema-gestao-estoque">Repositório</a> •
  <a href="#-sobre-o-projeto">Sobre</a> •
  <a href="#-funcionalidades">Funcionalidades</a> •
  <a href="#-api-rest">API REST</a> •
  <a href="#-arquitetura-do-projeto">Arquitetura</a> •
  <a href="#-instalação-e-execução">Instalação</a>
</p>

---

## 📖 Sobre o projeto

O **SGE (Sistema de Gestão de Estoque)** é uma aplicação web desenvolvida com Python e Django, voltada ao gerenciamento de produtos, fornecedores e movimentações de estoque.

O sistema centraliza as operações de gerenciamento de inventário, permitindo cadastrar produtos, organizar informações por marcas e categorias, registrar entradas e saídas e acompanhar indicadores operacionais e financeiros por meio de dashboards gerenciais.

A aplicação utiliza uma arquitetura modular, dividida em diferentes aplicações Django, cada uma com responsabilidades específicas, facilitando a organização, manutenção e evolução do código.

Além da interface web, o projeto disponibiliza uma **API REST desenvolvida com Django REST Framework**, contemplando os principais recursos do sistema, com autenticação JWT e controle de permissões.

### 🎯 Objetivos do projeto

- Desenvolver uma aplicação web completa para gerenciamento de estoque.
- Implementar regras de negócio para controle de entradas e saídas.
- Trabalhar com relacionamentos entre entidades utilizando Django ORM.
- Automatizar cálculos relacionados ao inventário e às movimentações.
- Construir dashboards com indicadores comerciais e financeiros.
- Desenvolver APIs REST para integração com outros sistemas.
- Implementar autenticação JWT e controle de permissões.
- Utilizar PostgreSQL como banco de dados relacional.

---

## 🚀 Funcionalidades

### 📦 Gestão de produtos

- Cadastro, listagem, consulta, edição e exclusão de produtos.
- Associação de produtos a marcas e categorias.
- Armazenamento de descrição e número de série.
- Gerenciamento de preços de custo e venda.
- Controle de quantidades disponíveis em estoque.
- Registro automático das datas de criação e atualização.
- Organização dos produtos por nome.
- Filtros por nome, marca, categoria e número de série.
- Paginação dos resultados.

### 🏷️ Gestão de marcas

- Cadastro e gerenciamento de marcas.
- Armazenamento de nome e descrição.
- Registro automático das datas de criação e atualização.
- Organização alfabética dos registros.

### 📂 Gestão de categorias

- Cadastro e gerenciamento de categorias.
- Organização dos produtos por categoria.
- Armazenamento de nome e descrição.
- Registro automático das datas de criação e atualização.

### 🏭 Gestão de fornecedores

- Cadastro e gerenciamento de fornecedores.
- Armazenamento de nome e informações de contato.
- Cadastro de e-mail e telefone.
- Registro de cidade.
- Associação dos fornecedores às entradas de estoque.
- Organização alfabética dos registros.

### 📥 Controle de entradas

- Registro de entradas de produtos.
- Associação da entrada ao produto correspondente.
- Identificação do fornecedor responsável.
- Registro da quantidade recebida.
- Campo para descrição da movimentação.
- Histórico de movimentações organizado da mais recente para a mais antiga.
- Atualização das quantidades em estoque conforme as regras de negócio implementadas.

### 📤 Controle de saídas

- Registro de saídas de produtos.
- Associação da saída ao produto correspondente.
- Registro da quantidade comercializada.
- Campo para descrição da movimentação.
- Histórico de saídas organizado da mais recente para a mais antiga.
- Atualização das quantidades disponíveis conforme as regras de negócio implementadas.

### 📊 Dashboard gerencial

O sistema disponibiliza um dashboard com indicadores calculados a partir dos dados armazenados no banco de dados.

**Métricas de produtos e inventário:**

- Valor total de custo do estoque.
- Valor total de venda do estoque.
- Quantidade total de produtos disponíveis.
- Lucro potencial do inventário, calculado pela diferença entre os valores totais de venda e custo.

**Métricas comerciais:**

- Quantidade total de vendas registradas.
- Quantidade total de produtos vendidos.
- Valor total das vendas.
- Lucro calculado sobre as vendas realizadas.

**Gráficos gerenciais:**

- Evolução do faturamento nos últimos sete dias.
- Quantidade de vendas nos últimos sete dias.
- Distribuição de produtos por categoria.
- Distribuição de produtos por marca.

Os indicadores são calculados a partir dos registros de produtos e movimentações, permitindo acompanhar informações relevantes para a gestão do estoque e das operações comerciais.

### 🔐 Autenticação e controle de acesso

- Cadastro de usuários.
- Autenticação utilizando os recursos nativos do Django.
- Login e logout.
- Proteção de páginas que exigem autenticação.
- Controle de permissões por operação.
- Restrição de funcionalidades conforme as permissões atribuídas aos usuários.

---

## 🔌 API REST

O projeto disponibiliza uma API REST desenvolvida com **Django REST Framework (DRF)**, permitindo que os recursos de gerenciamento do estoque sejam acessados por meio de requisições HTTP.

A API contempla os principais módulos da aplicação, utilizando serializers para transformar os dados dos modelos Django em representações JSON.

### Recursos disponibilizados

| Recurso | Endpoint |
|---|---|
| Marcas | `/api/v1/brands/` |
| Categorias | `/api/v1/categories/` |
| Produtos | `/api/v1/products/` |
| Fornecedores | `/api/v1/suppliers/` |
| Entradas | `/api/v1/inflows/` |
| Saídas | `/api/v1/outflows/` |

### Operações HTTP

Os endpoints utilizam as classes genéricas do Django REST Framework para disponibilizar operações de consulta, criação, atualização e exclusão.

| Método HTTP | Operação |
|---|---|
| GET | Listar ou consultar registros |
| POST | Criar registros |
| PUT | Atualizar registros |
| PATCH | Atualizar parcialmente registros |
| DELETE | Excluir registros |

### Exemplos de endpoints

**Produtos:**

```http
GET    /api/v1/products/
POST   /api/v1/products/

GET    /api/v1/products/{id}/
PUT    /api/v1/products/{id}/
PATCH  /api/v1/products/{id}/
DELETE /api/v1/products/{id}/
```

**Entradas:**

```http
GET    /api/v1/inflows/
POST   /api/v1/inflows/

GET    /api/v1/inflows/{id}/
PUT    /api/v1/inflows/{id}/
PATCH  /api/v1/inflows/{id}/
DELETE /api/v1/inflows/{id}/
```

**Saídas:**

```http
GET    /api/v1/outflows/
POST   /api/v1/outflows/

GET    /api/v1/outflows/{id}/
PUT    /api/v1/outflows/{id}/
PATCH  /api/v1/outflows/{id}/
DELETE /api/v1/outflows/{id}/
```

O mesmo padrão de operações é utilizado nos recursos de marcas, categorias e fornecedores.

---

## 🔐 Autenticação e controle de permissões

A API utiliza autenticação baseada em **JSON Web Token (JWT)**, implementada com a biblioteca SimpleJWT.

O Django REST Framework está configurado globalmente para utilizar JWT como mecanismo de autenticação e exigir autenticação e permissões de modelo nos endpoints.

### Mecanismos de segurança

- Autenticação JWT.
- Geração de Access Token e Refresh Token.
- Verificação de tokens.
- Proteção dos endpoints.
- Controle de acesso com `IsAuthenticated`.
- Controle de permissões de modelo com `DjangoModelPermissions`.

### Endpoints de autenticação

**Obter tokens:**

```http
POST /api/v1/authentication/token/
```

Exemplo de requisição:

```json
{
    "username": "seu_usuario",
    "password": "sua_senha"
}
```

**Atualizar Access Token:**

```http
POST /api/v1/authentication/token/refresh/
```

Exemplo:

```json
{
    "refresh": "SEU_REFRESH_TOKEN"
}
```

**Verificar token:**

```http
POST /api/v1/authentication/token/verify/
```

Exemplo:

```json
{
    "token": "SEU_ACCESS_TOKEN"
}
```

### Validade dos tokens

| Token | Validade |
|---|---|
| Access Token | 1 dia |
| Refresh Token | 7 dias |

### Autorização das requisições

Após obter o Access Token, envie-o no cabeçalho HTTP das requisições protegidas:

```http
Authorization: Bearer SEU_ACCESS_TOKEN
Content-Type: application/json
```

---

## 🛠️ Tecnologias e ferramentas

| Tecnologia | Utilização |
|---|---|
| Python | Linguagem principal do backend |
| Django 6.1.1 | Framework de desenvolvimento web |
| Django REST Framework 3.18.3 | Desenvolvimento da API REST |
| SimpleJWT 5.5.1 | Autenticação baseada em JWT |
| PostgreSQL | Banco de dados relacional |
| psycopg2 2.9.13 | Conexão com PostgreSQL |
| Django ORM | Mapeamento e manipulação de dados |
| Python Decouple 3.8 | Gerenciamento de variáveis de ambiente |
| HTML5 | Estrutura das interfaces |
| CSS3 | Estilização das interfaces |
| Bootstrap 5 | Construção de interfaces responsivas |
| JavaScript | Interatividade e gráficos |
| Git | Controle de versão |
| GitHub | Hospedagem do código-fonte |
| Postman | Testes e validação da API |
| Flake8 7.5.0 | Análise estática e padronização do código |

---

## 🏗️ Arquitetura do projeto

O SGE utiliza uma arquitetura modular baseada nas aplicações do Django, separando as funcionalidades de acordo com suas responsabilidades.

### Estrutura de diretórios

```text
sistema-gestao-estoque/
│
├── accounts/           # Cadastro e gerenciamento de usuários
│
├── app/                # Configurações principais do Django
│   ├── templates/      # Templates compartilhados
│   ├── settings.py     # Configurações do projeto
│   └── urls.py         # Roteamento principal
│
├── authentication/     # Autenticação e endpoints JWT
│
├── brands/             # Gerenciamento de marcas
│
├── categories/         # Gerenciamento de categorias
│
├── dashboards/         # Indicadores, métricas e gráficos
│
├── inflows/            # Controle de entradas de estoque
│
├── outflows/           # Controle de saídas de estoque
│
├── products/           # Gerenciamento de produtos
│
├── suppliers/          # Gerenciamento de fornecedores
│
├── .flake8             # Configurações do Flake8
├── .gitignore          # Arquivos ignorados pelo Git
├── manage.py           # Gerenciador de comandos Django
├── requirements.txt    # Dependências do projeto
└── requirements_dev.txt # Dependências de desenvolvimento
```

### Responsabilidade das aplicações

| Aplicação | Responsabilidade |
|---|---|
| `accounts` | Registro, login e logout de usuários |
| `app` | Configurações centrais, templates compartilhados e roteamento |
| `authentication` | Geração, atualização e verificação de tokens JWT |
| `brands` | Cadastro e gerenciamento de marcas |
| `categories` | Cadastro e gerenciamento de categorias |
| `dashboards` | Cálculo de métricas e apresentação de gráficos |
| `inflows` | Registro e gerenciamento de entradas |
| `outflows` | Registro e gerenciamento de saídas |
| `products` | Cadastro e gerenciamento de produtos |
| `suppliers` | Cadastro e gerenciamento de fornecedores |

### Modelagem e relacionamentos

O sistema utiliza Django ORM para representar as entidades e seus relacionamentos no banco de dados.

Entre os principais relacionamentos:

- Produtos possuem associação com marcas.
- Produtos possuem associação com categorias.
- Entradas estão relacionadas a produtos e fornecedores.
- Saídas estão relacionadas aos produtos comercializados.

Os relacionamentos entre as entidades utilizam `ForeignKey` e regras de integridade referencial.

Um detalhe importante da modelagem é a utilização de `on_delete=models.PROTECT` nos relacionamentos de produtos, marcas, categorias, fornecedores e movimentações, evitando a exclusão de registros que ainda possuem referências relacionadas.

---

## ⚙️ Instalação e execução

Siga as instruções abaixo para executar o projeto localmente.

### Pré-requisitos

- Python compatível com as dependências do projeto.
- Git instalado.
- PostgreSQL instalado e configurado.
- Pip disponível.

### 1. Clone o repositório

```bash
git clone https://github.com/MatheusSixxter/sistema-gestao-estoque.git
```

Entre no diretório:

```bash
cd sistema-gestao-estoque
```

### 2. Crie o ambiente virtual

```bash
python -m venv venv
```

### 3. Ative o ambiente virtual

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

Para instalar as dependências de desenvolvimento:

```bash
pip install -r requirements_dev.txt
```

### 5. Configure as variáveis de ambiente

O projeto utiliza Python Decouple para carregar configurações sensíveis.

Crie um arquivo `.env` na raiz do projeto:

```env
SECRET_KEY=sua_chave_secreta

DB_NAME=nome_do_banco
DB_USER=usuario_postgres
DB_PASSWORD=sua_senha
DB_HOST=localhost
DB_PORT=5432
```

Configure os valores de acordo com seu ambiente PostgreSQL.

**Importante:** não compartilhe credenciais, senhas ou chaves secretas no repositório.

### 6. Execute as migrações

```bash
python manage.py migrate
```

### 7. Crie um superusuário

```bash
python manage.py createsuperuser
```

Siga as instruções do terminal para cadastrar o usuário administrativo.

### 8. Execute o servidor

```bash
python manage.py runserver
```

A aplicação estará disponível em:

```text
http://127.0.0.1:8000/
```

---

## 🧪 Qualidade de código

O projeto utiliza Flake8 para análise estática e padronização do código Python.

As configurações estão centralizadas no arquivo `.flake8`.

Para executar a análise:

```bash
flake8 .
```

---

## 🔒 Segurança

O projeto utiliza recursos do Django e Django REST Framework para implementar autenticação e controle de acesso.

Entre os mecanismos utilizados:

- Autenticação de usuários.
- Proteção de páginas por autenticação.
- Controle de permissões nas operações da aplicação web.
- Autenticação JWT na API.
- Permissões de modelo com DjangoModelPermissions.
- Validação de senhas com os validadores nativos do Django.

Para utilização em produção, configure adequadamente `DEBUG`, `ALLOWED_HOSTS`, HTTPS, chaves secretas e credenciais do banco de dados.

---

## 🤝 Contribuição

Sugestões e contribuições são bem-vindas.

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

6. Abra um Pull Request descrevendo as modificações realizadas.

---

## 📄 Licença

Este projeto ainda não possui uma licença de distribuição definida.

A utilização, modificação e redistribuição do código devem respeitar os direitos do autor até que uma licença seja formalmente definida.

---

## 👨‍💻 Desenvolvedor

**Matheus Andrade de Souza**

Estudante de Análise e Desenvolvimento de Sistemas, com foco em desenvolvimento Backend utilizando Python e Django.

Interesses em desenvolvimento de aplicações web, APIs REST, modelagem de dados, regras de negócio e arquitetura de sistemas.

- **GitHub:** [MatheusSixxter](https://github.com/MatheusSixxter)
- **LinkedIn:** [Matheus Andrade](https://www.linkedin.com/in/matheus-andrade-de-souza-a31145423/)

---

<p align="center">
  Desenvolvido com Python, Django e dedicação. 🚀
</p>
