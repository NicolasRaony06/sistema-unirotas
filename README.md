# UniRota

Sistema web para organizar a gestão do transporte universitário e o acompanhamento de suas viagens. O UniRota reúne estudantes, motoristas e gestores municipais em torno de linhas, rotas, frota, paradas e informações operacionais.

> Projeto acadêmico desenvolvido para a disciplina Projeto Integrador do curso de Análise e Desenvolvimento de Sistemas do IFRN.

## O projeto

O transporte universitário envolve informações que costumam ficar distribuídas entre estudantes, motoristas e responsáveis municipais. O UniRota propõe centralizar esses dados, apoiar a organização das linhas e registrar o andamento das viagens. Estudantes consultam linhas e participam das viagens; motoristas e estudantes moderadores registram o atendimento das paradas; gestores mantêm os recursos e usuários do município.

O sistema foi desenvolvido por <a href="https://github.com/rootAlvim">Francisco Álvaro</a>, <a href="https://github.com/keventapi">Keven Lohan</a>, <a href="https://github.com/NicolasRaony06">Nicolas Raony</a> e <a href="https://github.com/Janduijr">Janduí Serafim</a>.

## Funcionalidades disponíveis

As funcionalidades abaixo foram identificadas no código e nas telas atuais do projeto:

- **Acesso e conta:** autenticação por e-mail e senha, cadastro iniciado por convite, redefinição e alteração de senha e edição de informações e foto de perfil.
- **Estudantes:** consulta de linhas e rotas associadas à instituição, inscrição e cancelamento em viagens de ida e volta, confirmação de presença e consulta do andamento das paradas.
- **Motoristas:** consulta das viagens designadas, início, pausa e conclusão de viagem, consulta dos estudantes inscritos, registro ou reversão do atendimento de paradas e envio de notificações para participantes da viagem.
- **Estudante moderador:** um estudante inscrito pode ser designado pelo motorista para apoiar a viagem. O moderador pode consultar participantes e registrar ou reverter o atendimento de paradas.
- **Gestão municipal:** gerenciamento de linhas e rotas, ônibus, paradas, instituições, estudantes e motoristas; convites de cadastro; configuração de municípios relacionados e visualização de informações de gestão.
- **Administração geral:** cadastro e oferta de municípios, associação e gerenciamento de gestores municipais e emissão de convites para gestores.
- **Notificações e estimativa:** notificações internas para usuários e viagens. O sistema registra tempos e distâncias de trechos atendidos e usa esses dados para apresentar uma estimativa de chegada nas telas de linhas quando há métricas disponíveis. Não há rastreamento GPS em tempo real implementado.

## Perfis de acesso

| Perfil | Responsabilidade no sistema |
| --- | --- |
| Administrador Geral | Administra municípios e gestores municipais e controla a oferta de municípios. |
| Gestor Municipal | Organiza os recursos de transporte associados ao município e convida estudantes e motoristas. |
| Motorista | Opera as viagens de suas linhas, acompanha estudantes e registra o atendimento das paradas. |
| Estudante | Consulta linhas, participa das viagens e confirma presença. |
| Estudante Moderador | Função temporária atribuída a um estudante inscrito; apoia o acompanhamento e o registro das paradas da viagem. |

O moderador não é um tipo de conta separado: é uma atribuição por viagem. No modelo de usuário, os papéis de conta são Administrador, Gestor, Motorista e Estudante.

## Tecnologias

- **Backend:** Python 3 e Django 6.1.1.
- **Interface web:** templates do Django, HTML, CSS e JavaScript.
- **Banco de dados:** SQLite por padrão; PostgreSQL pode ser configurado pela variável `DATABASE_URL` (com `dj-database-url` e `psycopg2-binary`).
- **Dependências relevantes:** `django-filter`, `django-multiselectfield`, `Pillow`, `qrcode`, `pyUFbr` e WhiteNoise. A lista completa e suas versões está em [`requirements.txt`](requirements.txt).
- **Testes:** há testes Django nos aplicativos `authentication`, `management`, `operation`, `metrics` e `notifications`.

## Organização do repositório

```text
.
├── authentication/   # Usuários, autenticação, convites e recuperação de senha
├── core/             # Configurações Django e rotas principais
├── management/       # Municípios e recursos de gestão do transporte
├── metrics/          # Registro de trechos e cálculo de previsão de chegada
├── notifications/    # Notificações internas
├── operation/        # Linhas, viagens, participantes e paradas
├── templates/        # Templates compartilhados
├── static/           # CSS e imagens compartilhados
├── docs/             # Especificação do produto e diagramas
├── media/            # Arquivos enviados, como fotos de perfil e de ônibus
├── manage.py
└── requirements.txt
```

Os aplicativos Django mantêm seus próprios templates, arquivos estáticos, testes e migrações. O repositório também inclui o modelo lógico e diagramas de atividade e sequência em `docs/` e na raiz.

## Requisitos

- Python compatível com Django 6.1.1;
- `pip`.

## Instalação e execução local

Na raiz do repositório, crie e ative um ambiente virtual e instale as dependências:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

No Windows, caso `py` não esteja disponível, use `python` no lugar. Em sistemas Unix/macOS, os comandos equivalentes para criar e ativar o ambiente são:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

O projeto usa SQLite quando `DATABASE_URL` não está definida. Aplique as migrações e inicie o servidor de desenvolvimento:

```bash
python manage.py migrate
python manage.py runserver
```

Acesse <http://127.0.0.1:8000/>. A página inicial encaminha para a tela de autenticação. Para criar uma conta administrativa local:

```bash
python manage.py createsuperuser
```

O projeto não inclui um arquivo `.env.example`. Para usar PostgreSQL, defina `DATABASE_URL` no ambiente do processo antes de iniciar o Django; a configuração habilita SSL para essa conexão. `core/settings.py` lê `EMAIL_HOST_USER` e `EMAIL_HOST_PASSWORD` de um arquivo `.env` para os parâmetros SMTP declarados no projeto. Os convites de cadastro são gerados como links assinados apresentados pela interface, não enviados automaticamente por e-mail.

## Testes automatizados

Para executar a suíte Django:

```bash
python manage.py test
```

## Documentação e diagramas

- Especificação do produto: [`docs/UniRota_Documento_Projeto_Integrador_2_Finalizado.pdf`](docs/UniRota_Documento_Projeto_Integrador_2_Finalizado.pdf)
- Modelo lógico: [`docs/diagramas/modelo-logico-final.png`](docs/diagramas/modelo-logico-final.png)
- Diagramas de casos de uso, atividade e sequência: diretório [`docs/diagramas/`](docs/diagramas/)
