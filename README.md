# Projeto Integrador — Gestão da Qualidade de Software

- **Estudante:** Sofia Emanuelli Perotti Schweigert
- **Curso:** 4º período, 2º semestre de 2026
- **Instituição:** UTFPR — Campus Medianeira

Aplicação de cadastro de pessoas em Python, desenvolvida para praticar modularização, orientação a objetos, testes, análise estática, persistência MySQL e versionamento colaborativo.

## Funcionalidades

- Cadastro, consulta, alteração e listagem de pessoas.
- Validação de nome, idade e formato básico de e-mail.
- Análise da faixa etária, do provedor de e-mail e da situação de contato.
- Repositório substituível, com implementação em memória e implementação MySQL.
- Replicação MySQL assíncrona baseada em GTID para validação de persistência.

## Requisitos

- Python 3.14 (validado com Python 3.14.7).
- Docker Desktop com o daemon em execução.
- Chrome para executar os scripts Selenium.

## Preparar o ambiente Python

No PowerShell, na raiz do repositório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edite o `.env` local e substitua as senhas de exemplo por valores aleatórios. A senha do usuário de replicação deve ter no máximo 32 caracteres, limite do `CHANGE REPLICATION SOURCE`. O `.env` é ignorado pelo Git e não deve ser compartilhado.

## Iniciar o MySQL isolado da Sofia

As portas do host são `3311` para o principal e `3312` para a réplica. Os containers, a rede e os volumes têm nomes exclusivos `sofia-gqs-*`; os serviços só publicam em `127.0.0.1`.

```powershell
docker compose --env-file .env --project-directory . -p sofia-gqs -f infra/compose.yaml up -d --wait
python src/main.py
```

A aplicação usa `MYSQL_PORT=3311` por padrão. Para encerrar os serviços da Sofia sem remover dados:

```powershell
docker compose --env-file .env --project-directory . -p sofia-gqs -f infra/compose.yaml stop
```

Não use comandos Compose sem o nome de projeto `sofia-gqs` neste ambiente compartilhado. Não remova volumes para reiniciar os serviços.

## Testes e qualidade

```powershell
python -m pytest -v
python -m pylint src
python -m radon cc src -a -s
python -m radon mi src -s
python -m pre_commit run --all-files
```

O Pylint exige `10.00/10` por meio de `fail-under=10` em `.pylintrc`; as verificações não desabilitam regras para atingir a pontuação. Os testes MySQL ao vivo são opcionais no conjunto padrão e requerem os dois serviços da Sofia:

```powershell
$env:RUN_MYSQL_INTEGRATION = "1"
python -m pytest -m integration -s -v
Remove-Item Env:RUN_MYSQL_INTEGRATION
```

## Replicação e persistência

O serviço `principal` cria o banco, o usuário da aplicação e o usuário de replicação. A `replica` usa `SOURCE_AUTO_POSITION=1`; ambos os servidores habilitam GTID e identificação própria. O script `infra/mysql/replica-init.sh` configura a origem e mantém a réplica somente para leitura.

Para inspecionar os threads e o auto-position:

```powershell
docker compose --env-file .env --project-directory . -p sofia-gqs -f infra/compose.yaml exec replica mysql -uroot -p -e "SHOW REPLICA STATUS\G"
```

Confirme `Replica_IO_Running: Yes`, `Replica_SQL_Running: Yes` e `Auto_Position: 1`. A validação de persistência reinicia os containers da Sofia e consulta o registro sintético nos dois servidores; não remove os volumes.

## Selenium: escopo dos scripts existentes

Os scripts `selenium_login_valido.py` e `selenium_login_invalido.py` automatizam o formulário de demonstração em `the-internet.herokuapp.com/login`; `test_selenium.py` apenas lê o título de `google.com`. Eles não exercitam a interface do cadastro, que é uma aplicação de terminal.

```powershell
python selenium_login_valido.py
python selenium_login_invalido.py
python test_selenium.py
```

## Resultados desta validação

Os resultados observados nesta conclusão estão registrados em [docs/evidencias/validacao-final.md](./docs/evidencias/validacao-final.md). Incluem Pytest, Pylint, Radon, pre-commit, os cenários Selenium, os estados reais da réplica e a persistência após reiniciar os serviços.

## Colaboração e histórico

- [PR #1 no repositório da Sofia](https://github.com/SofiaSchweigert/gqs-cadastro-pessoas/pull/1): repositório em memória, autoria de Sofia.
- [PR #2 no repositório da Sofia](https://github.com/SofiaSchweigert/gqs-cadastro-pessoas/pull/2): persistência MySQL, autoria de Fabiana Lorensoni e integração na `main`.
- [PR #3 no repositório da Sofia](https://github.com/SofiaSchweigert/gqs-cadastro-pessoas/pull/3): atualização de qualidade e documentação, autoria de Sofia.
- [PR #1 no repositório de Fabiana](https://github.com/fabilorensoni/gqs-cadastro-pessoas/pull/1): contribuição de Sofia revisada e aprovada por Fabiana no GitHub.

Os commits originais e suas datas/autorias foram preservados. Os registros históricos de Fabiana e do professor Juliano não são atribuídos a Sofia. O Git disponível não comprova atividade individual da Sofia em cada uma das 17 semanas letivas; o diário registra somente o trabalho efetivamente realizado nesta conclusão.

## JMeter e enunciado oficial

O repositório menciona Apache JMeter como atividade de desempenho prevista, mas não contém plano JMeter nem o enunciado oficial da disciplina. A aplicabilidade e os critérios exigidos não podem ser confirmados sem esse documento; nenhum resultado JMeter é declarado.
