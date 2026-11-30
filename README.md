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

## Organização do repositório

- `src/`: aplicação, entidade Pessoa e contratos/implementações dos repositórios.
- `tests/`: testes automatizados e teste de integração MySQL opt-in.
- `infra/`: Docker Compose e scripts de inicialização dos servidores MySQL.
- `docs/`: diário e evidências desta conclusão.
- `.pylintrc`, `.pre-commit-config.yaml`, `pytest.ini` e `requirements.txt`: configurações e dependências das ferramentas de qualidade.
- `README.md`, `CONTRIBUTING.md` e `checklist.md`: execução, colaboração e situação dos requisitos.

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

## Escopo das automações independentes

O enunciado final exclui os exercícios independentes de Selenium do escopo desta entrega. Os scripts já existentes são preservados como artefatos anteriores, mas não testam o Cadastro de Pessoas e não são requisito de validação do projeto. Apache JMeter também não consta entre os requisitos finais; a atividade entregue pela estudante é apresentada apenas como evidência complementar na seção seguinte.

## Resultados desta validação

O [relatório técnico em PDF](./docs/Relatorio_Tecnico_GQS.pdf) apresenta a evolução, os procedimentos de reprodução, os resultados de qualidade e a evidência complementar de JMeter. Os resultados de testes e MySQL também estão detalhados em [docs/evidencias/validacao-final.md](./docs/evidencias/validacao-final.md). Os resultados Selenium são mantidos apenas como registro suplementar de exercícios fora do escopo final.

## Evidência complementar de desempenho

O documento de atividade de Apache JMeter fornecido pela estudante registra 24 medições das operações SELECT e INSERT em dois experimentos, com 0% de erros reportados. As tabelas transcritas e recortes das capturas originais do JMeter estão em `docs/evidencias/validacao-final.md` e `docs/evidencias/imagens/`. JMeter não é um requisito expresso do enunciado final; os resultados são suplementares e não substituem o teste funcional nem constituem uma medição reproduzível da configuração atual do Docker.

## Colaboração e histórico

- [PR #1 de Sofia no repositório de Fabiana](https://github.com/fabilorensoni/gqs-cadastro-pessoas/pull/1): contribuição enviada a partir do repositório/fork de Sofia, revisada e aprovada por Fabiana e integrada em 11/11/2026.
- [PR #1 no repositório da Sofia](https://github.com/SofiaSchweigert/gqs-cadastro-pessoas/pull/1): implementação em memória, autoria de Sofia, integrada em 12/11/2026; sem reviews registradas.
- [PR #2 no repositório da Sofia](https://github.com/SofiaSchweigert/gqs-cadastro-pessoas/pull/2): persistência MySQL, autoria de Fabiana Lorensoni, integrada em 12/11/2026; sem reviews registradas nesse PR.
- [PR #3 no repositório da Sofia](https://github.com/SofiaSchweigert/gqs-cadastro-pessoas/pull/3): atualização de qualidade e documentação, autoria de Sofia, integrada em 30/11/2026.

Os commits originais e suas datas/autorias foram preservados. Os registros históricos de Fabiana e do professor Juliano não são atribuídos a Sofia. O requisito de um commit próprio em cada uma das 17 semanas não é comprovado: as alterações individuais verificáveis de Sofia no histórico disponível estão datadas em 11/11 e 30/11/2026, sem evidência para as 17 semanas. Nenhuma atividade foi retrodatada ou inventada; veja o [checklist](./checklist.md).

## Estado da entrega

O relatório técnico foi gerado em `docs/Relatorio_Tecnico_GQS.pdf` a partir do histórico e das evidências deste repositório. A branch [`integracao/projeto-final`](https://github.com/SofiaSchweigert/gqs-cadastro-pessoas/tree/integracao/projeto-final) foi publicada no GitHub. O [checklist final](./checklist.md) diferencia requisitos atendidos, não comprovados e pendentes, incluindo a ressalva verificável sobre os commits das 17 semanas.
