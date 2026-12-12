# Hashflix
 
Plataforma de streaming de cursos inspirada na Netflix, feita com **Django**. Projeto pessoal e educacional para praticar back-end, modelagem de dados, autenticação de usuários e organização de uma aplicação web completa.
 
> 🎥 **Demonstração em vídeo:**
https://lnkd.in/p/dRKMMHJQ
 
## Funcionalidades
 
- Cadastro, login, logout e redirecionamento dinâmico após o login
- **Login de demonstração** com um clique ("Entrar como Usuário de Teste"), que funciona mesmo com o banco vazio
- Edição de perfil e troca de senha, com cada usuário podendo editar **apenas o próprio perfil**
- Usuário personalizado (`AbstractUser`) com histórico de filmes assistidos
- Páginas bloqueadas para usuários não autenticados
- Catálogo com **filmes e episódios** (relacionamento por chave estrangeira)
- Filme em destaque na home e carrosséis de "Novo", "Em Alta" e "Continuar Assistindo"
- Contagem de visualizações por filme
- Campo de pesquisa
- Player de episódios com vídeos embutidos (YouTube)
- Layout responsivo (Bootstrap 5 + Tailwind CSS) e barra de navegação que muda conforme o estado de login e a página atual
- Gerenciamento de conteúdo pelo Django Admin
- Ambiente reproduzível com **Docker Compose + PostgreSQL**
 
## Tecnologias
 
| Camada | Tecnologias |
| --- | --- |
| Back-end | Python, Django 4.2, Django Crispy Forms |
| Banco de dados | PostgreSQL (Docker) · SQLite (modo simples, sem Docker) |
| Front-end | HTML5, CSS3, JavaScript, Bootstrap 5, Tailwind CSS |
| Infraestrutura | Docker, Docker Compose, WhiteNoise, Gunicorn |
| Mídia (opcional) | Cloudinary |
| Versionamento | Git e GitHub |
 
## Como rodar
 
### Opção 1 — Docker (recomendada)
 
Pré-requisitos: [Docker Desktop](https://www.docker.com/products/docker-desktop/) aberto e Git.
 
```bash
git clone https://github.com/GustavoSoaresbcge/django-streaming-app.git
cd django-streaming-app
```
 
Crie o arquivo `.env` a partir do exemplo e preencha os valores:
 
```bash
cp .env.example .env          # Windows: copy .env.example .env
```
 
```env
POSTGRES_PASSWORD=uma_senha_qualquer
EMAIL_ADMIN=admin@exemplo.com
SENHA_ADMIN=uma_senha_para_o_admin
```
 
Suba tudo:
 
```bash
docker compose up --build
```
 
Na primeira vez o Docker baixa as imagens e instala as dependências (alguns minutos). Quando aparecer `Starting development server at http://0.0.0.0:8000/`, acesse:
 
| O quê | Endereço |
| --- | --- |
| Site | http://localhost:8000 |
| Admin | http://localhost:8000/admin |
 
**Login do admin:** usuário `admin01` e a senha definida em `SENHA_ADMIN`.
 
Na primeira execução o banco é criado, as migrations são aplicadas e os filmes de demonstração (`fixtures/demo.json`) são carregados automaticamente. Nas próximas execuções os dados ficam guardados no volume do PostgreSQL.
 
### Opção 2 — Sem Docker (SQLite)
 
Se nenhuma variável `DATABASE_URL` estiver definida, o projeto usa SQLite automaticamente.
 
```bash
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata fixtures/demo.json
python manage.py createsuperuser
python manage.py runserver
```
 
### Explorar sem criar conta
 
Na tela de login, clique em **Entrar como Usuário de Teste**. Se o usuário de demonstração ainda não existir, ele é criado na hora e você entra direto, sem precisar de senha. Funciona logo depois das migrations, nas duas opções acima.
 
## Variáveis de ambiente
 
| Variável | Para que serve | Obrigatória |
| --- | --- | --- |
| `POSTGRES_PASSWORD` | Senha do PostgreSQL no Docker | Sim (Docker) |
| `EMAIL_ADMIN` / `SENHA_ADMIN` | Criam o superusuário `admin01` automaticamente após as migrations | Não |
| `DATABASE_URL` | Se existir, o Django usa esse banco em vez do SQLite (o `compose.yaml` já define) | Não |
| `CLOUD_NAME`, `API_KEY`, `API_SECRET` | Armazenam as imagens no Cloudinary. Sem elas, as imagens ficam na pasta `media/` | Não |
| `TOKEN_CSRF` | Chave secreta para uso em produção | Não |
 
Nenhum segredo é versionado: o `.env` está no `.gitignore` e só o `.env.example` vai para o repositório.
 
## Comandos úteis (Docker)
 
```bash
docker compose up -d                 # sobe em segundo plano
docker compose logs -f web           # acompanha os logs
docker compose exec web python manage.py createsuperuser
docker compose down                  # para os containers (mantém os dados)
docker compose down -v               # para e APAGA o banco (recarrega a demo no próximo up)
```
 
## Estrutura
 
```
├── filme/               # app principal (models, views, urls, templates, context processors)
├── hashflix/            # configurações do projeto (settings, urls, wsgi)
├── templates/           # templates base
├── static/              # arquivos estáticos
├── media/thumb_filmes/  # capas dos filmes de demonstração
├── fixtures/demo.json   # dados de demonstração (filmes e episódios)
├── Dockerfile
├── compose.yaml         # aplicação + PostgreSQL
└── .env.example
```
 
## Decisões de projeto
 
- **SQLite por padrão, PostgreSQL via Docker:** quem clona o projeto consegue rodar sem instalar nada, e o ambiente "de produção" fica a um comando de distância.
- **Sem segredos no código:** banco, chaves do Cloudinary e credenciais do admin vêm do ambiente.
- **Admin criado por sinal `post_migrate`:** o superusuário só é criado depois que as tabelas existem, evitando consultas ao banco durante a inicialização.
- **Login de demonstração sem senha:** uma view própria cria o usuário de teste sob demanda (`get_or_create`) com senha inutilizável e faz o login direto. Assim não há credenciais no HTML, ninguém entra nessa conta pelo formulário normal e a troca de senha dela fica bloqueada.
- **Edição de perfil restrita ao dono:** a view de perfil filtra o queryset pelo usuário logado, então acessar `/editarperfil/<id>` de outra pessoa retorna 404.
- **Mídia local ou em nuvem:** com as variáveis do Cloudinary o projeto usa armazenamento em nuvem; sem elas, usa a pasta `media/`.
 
## Observações
 
- Projeto criado para fins educacionais. O `DEBUG` está ligado e o servidor usado é o de desenvolvimento do Django, então esta configuração **não** é pensada para produção.
- Os vídeos dos episódios são links do YouTube embutidos no player.
 
## Autor
 
**Gustavo Soares** · [LinkedIn](https://www.linkedin.com/in/devgustavosoares) · [gustavosoaresbcge@gmail.com](mailto:gustavosoaresbcge@gmail.com)
 