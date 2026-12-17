# Memória Potiguar
Projeto da disciplina POAS baseado no projeto de PP "Memória Potiguar"
- Documento de entrega do Projeto: https://docs.google.com/document/d/1bv4WLWdiYqjpeUPR8TDGBTE3JwD8pSyYuF0EVzFqtvg/edit?usp=sharing

## Equipe:
- Lídia Maria de Medeiros Santos (Líder)
- César da Silva Santos
- Godofredo Dantas de Medeiros Maia

## Tema:
Escolhemos trabalhar em cima do nosso PP (Prática Profissional), pois a ideia do nosso site é bastante interessante de ser desenvolvida. O projeto consiste em um site que ressalta a importância de divulgar pontos turísticos pouco conhecidos no RN. Além disso, já possuímos familiaridade com o projeto, o que facilita o desenvolvimento e a construção desta nova etapa.

## Frontend:
Escolhemos o framework **React** pois não impõe estrutura de backend, permitindo que você construa uma API REST separada facilmente e ferramentas como Create React App ou Vite simplificam a configuração inicial. VueJS também funcionaria bem, mas o React tem mais exemplos de integração com APIs REST, e o NextJS embora seja excelente, adiciona complexidade desnecessária para o nosso projeto e oferece SSR e outras funcionalidades que não serão necessárias.

## Arquitetura e banco de dados

O backend utiliza uma arquitetura de quatro camadas:

- **Apresentação:** `backend/app/api`, responsáveis pelas rotas HTTP, validação de entrada e respostas FastAPI.
- **Aplicação:** `backend/app/services`, responsáveis pelos casos de uso e regras de negócio.
- **Domínio:** `backend/app/domain`, responsáveis pelas entidades da aplicação.
- **Infraestrutura:** `backend/app/database` e `backend/app/repositories`, responsáveis pela sessão SQLModel/SQLAlchemy e pelo acesso ao banco.

As alterações estruturais do banco são controladas pelo Alembic. Antes de iniciar o backend pela primeira vez:

```bash
cd backend
python -m alembic upgrade head
python -m uvicorn main:app --reload
```

### Executar e publicar com Docker

O Docker constrói o React, instala o FastAPI, aplica as migrations ao iniciar e serve a aplicação em um único container. Para configurar uma chave JWT local:

```powershell
Copy-Item .env.example .env
```

Edite `.env` e substitua `SECRET_KEY` por uma chave aleatória longa. Depois, na raiz do projeto:

```bash
docker compose up --build -d
```

A aplicação fica disponível em `http://localhost:8000` e a documentação da API em `http://localhost:8000/docs`. O banco SQLite persiste no volume `app-data`; para parar a aplicação sem apagar os dados, execute `docker compose down`.

Os endpoints públicos `GET /content/historias` e `GET /content/gastronomias` alimentam as páginas de conteúdo. Quando ainda não há registros no banco, o site apresenta o conteúdo curado incluído no frontend; falhas de comunicação com a API são exibidas na página.

### Testes

```bash
cd frontend
npm run test:run
cd ../backend
python -m pytest
```

As migrations ficam em `backend/alembic/versions`. Para criar uma nova migration após alterar as entidades:

```bash
python -m alembic revision --autogenerate -m "descricao da alteração"
python -m alembic upgrade head
```

# Cronograma do Projeto

## Etapa 1 (Março) – Planejamento e Organização Inicial ✅

### Atividades
- Definição das regras do sistema;
- Levantamento dos requisitos do projeto;
- Escolha do layout e identidade visual;
- Criação do repositório público;
- Elaboração do README com as informações do projeto.

### Requisitos relacionados
- Levantamento e especificação de todos os requisitos funcionais (RF01 ao RF13).

---

## Etapa 2 (Abril) – Configuração do Ambiente e Estrutura Base

### Atividades
- Instalação e configuração do ambiente de desenvolvimento;
- Configuração do projeto em React (Vite);
- Criação da estrutura de componentes e pastas;
- Configuração das rotas principais;
- Criação da estrutura inicial do backend;
- Implementação do modelo de banco de dados.

### Requisitos relacionados
- RF01 – Criar conta;
- RF02 – Tipo de conta;
- RF11 – Visualização de materiais (estrutura de permissões);
- RF13 – Página de Destaques (estrutura inicial).

---

## Etapa 3 (Maio) – Desenvolvimento Inicial do Frontend

### Atividades
- Desenvolvimento das telas principais;
- Criação de componentes reutilizáveis;
- Estilização inicial da interface;
- Configuração da comunicação entre frontend e API.

### Requisitos relacionados
- RF11 – Visualização de materiais;
- RF13 – Página de Destaques;
- RF09 – Sistema responsivo (início da implementação);
- RF10 – Práticas de acessibilidade (início da implementação).

---

## Etapa 4 (Junho) – Autenticação e Controle de Acesso

### Atividades
- Implementação do sistema de login e cadastro;
- Configuração da autenticação JWT;
- Criação das telas de login e cadastro;
- Implementação do armazenamento de token;
- Configuração de rotas protegidas;
- Melhorias de layout e usabilidade.

### Requisitos relacionados
- RF01 – Criar conta;
- RF02 – Tipo de conta;
- RF03 – Desconectar;
- RF11 – Controle de permissões entre visitante e administrador.

---

## Etapa 5 (Julho) – Gerenciamento de Pontos Turísticos

### Atividades
- Desenvolvimento do CRUD de pontos turísticos;
- Tela de cadastro e edição de pontos turísticos;
- Integração entre frontend e backend;
- Atualização dinâmica dos dados.

### Requisitos relacionados
- RF04 – Formulário de novos lugares/eventos;
- RF05 – Gerenciamento de conteúdos;
- RF06 – Organização dos conteúdos em categorias.

---

## Etapa 6 (Agosto) – Eventos e Funcionalidades Complementares

### Atividades
- Desenvolvimento do CRUD de eventos;
- Tela de gerenciamento de eventos;
- Implementação de busca e filtros por cidade;
- Refinamento da experiência do usuário.

### Requisitos relacionados
- RF04 – Formulário de novos lugares/eventos;
- RF05 – Gerenciamento de conteúdos;
- RF06 – Organização dos conteúdos;
- RF07 – Filtrar conteúdo;
- RF08 – Palavras-chave;
- RF12 – Busca Inteligente.

---

## Etapa 7 (Setembro) – Infraestrutura e Integração Final

### Atividades
- Configuração do Docker;
- Integração completa entre frontend e backend;
- Testes das funcionalidades implementadas;
- Correção de bugs e inconsistências.

### Requisitos relacionados
- Integração e validação de todos os requisitos funcionais (RF01 ao RF13).

---

## Etapa 8 (Outubro) – Testes e Ajustes Finais

### Atividades
- Revisão geral do sistema;
- Testes completos de usabilidade e funcionalidades;
- Ajustes de responsividade;
- Melhorias de desempenho;
- Atualização da documentação técnica.

### Requisitos relacionados
- RF09 – Sistema responsivo;
- RF10 – Práticas de acessibilidade;
- Validação final dos requisitos RF01 ao RF13.

---

## Etapa 9 (Novembro – Dezembro) – Finalização e Entrega

### Atividades
- Correção dos erros identificados nos testes finais;
- Refinamento das funcionalidades;
- Finalização da documentação do projeto;
- Preparação da versão final para apresentação e entrega.

### Requisitos relacionados
- Homologação e entrega de todos os requisitos funcionais (RF01 ao RF13).

---

| Requisito | Etapa(s) |
|------------|-----------|
| RF01 – Criar conta | Abril e Junho |
| RF02 – Tipo de conta | Abril e Junho |
| RF03 – Desconectar | Junho |
| RF04 – Formulário de novos lugares/eventos | Julho e Agosto |
| RF05 – Gerenciamento de conteúdos | Julho e Agosto |
| RF06 – Organização dos conteúdos | Julho e Agosto |
| RF07 – Filtrar conteúdo | Agosto |
| RF08 – Palavras-chave | Agosto |
| RF09 – Sistema responsivo | Maio e Outubro |
| RF10 – Práticas de acessibilidade | Maio e Outubro |
| RF11 – Visualização de materiais | Abril, Maio e Junho |
| RF12 – Busca Inteligente | Agosto |
| RF13 – Página de Destaques | Abril e Maio |
