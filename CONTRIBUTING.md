# Guia de Contribuição

## Ambiente Python

Use o ambiente virtual local do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Não instale dependências no projeto de outra pessoa nem altere a configuração global do Git.

## Identidade e branches

Configure a identidade Git apenas neste repositório e confira antes de criar commits:

```powershell
git config --local user.name
git config --local user.email
git status --short --branch
```

Use branches específicas, mensagens descritivas e commits separados para mudanças de código, infraestrutura e documentação. Preserve autores e datas dos commits existentes.

## Verificações antes do commit

Com `.venv` ativado, execute:

```powershell
python -m pytest -v
python -m pylint src
python -m radon cc src -a -s
python -m radon mi src -s
python -m pre_commit run --all-files
```

O Pylint usa o limite `fail-under=10` configurado em `.pylintrc`. Não desabilite verificações para alcançar a nota.

Os testes que dependem dos servidores MySQL da Sofia são explicitamente opcionais:

```powershell
$env:RUN_MYSQL_INTEGRATION = "1"
python -m pytest -m integration -s -v
Remove-Item Env:RUN_MYSQL_INTEGRATION
```

Os scripts Selenium fazem requisições ao Google e ao site público de demonstração `the-internet.herokuapp.com`; eles não testam o cadastro de terminal e não são executados automaticamente pelo conjunto unitário.

## MySQL e Docker

Crie o `.env` local a partir de `.env.example`, gere senhas únicas e não versione o arquivo. A senha de replicação deve respeitar o limite de 32 caracteres do MySQL.

Utilize sempre o projeto Compose `sofia-gqs`:

```powershell
docker compose --env-file .env --project-directory . -p sofia-gqs -f infra/compose.yaml up -d --wait
```

O principal usa a porta 3311 e a réplica usa 3312. Containers, rede e volumes têm nomes exclusivos da Sofia. Antes de iniciar os serviços, verifique se as portas estão livres. Não pare, reinicie, remova ou altere serviços de outros projetos, e não remova volumes para limpar dados.

## Documentação e evidências

Registre somente atividades executadas e resultados reproduzidos. Diferencie autoria individual de trabalho em dupla e cite PRs/revisões existentes sem atribuir contribuições de colegas ou docentes à Sofia. Não crie evidências retroativas para semanas sem registro.
