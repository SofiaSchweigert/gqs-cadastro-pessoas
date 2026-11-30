# Evidências da validação técnica

Registro de comandos e resultados observados em 30/11/2026. Não contém senhas, tokens ou credenciais. O arquivo `.env` permanece local e ignorado pelo Git.

## Ambiente e branches

- Python 3.14.7; Pytest 9.1.1; Pylint 4.1.3; Radon 6.0.1; Selenium 4.51.0.
- Dependências instaladas em `.venv` a partir de `requirements.txt`.
- Branches locais: `backup/pre-implementacao-20261130` (baseline `60a435e`) e `integracao/projeto-final`.
- Identidade Git configurada localmente como Sofia Emanuelli Perotti Schweigert, com o endereço já associado à conta pelo GitHub. A consulta privada a `user/emails` não foi autorizada pelo escopo disponível no GitHub CLI.
- A `main` original e seus commits não foram reescritos. O histórico contém 34 commits: 5 commits individuais não-merge de Sofia e 3 merges feitos por ela; os demais incluem 17 commits de Fabiana e 9 do professor Juliano. Essas autorias não foram alteradas.

## Qualidade

| Comando | Resultado observado |
|---|---|
| `python -m pytest -v` | 31 aprovados, 1 ignorado por ser integração MySQL opt-in |
| `python -m pylint src` | 10,00/10; limiar `fail-under=10` |
| `python -m radon cc src -a -s` | 49 blocos; complexidade média 2,20, classificação A |
| `python -m radon mi src -s` | todos os seis módulos classificados A |
| `python -m pre_commit run --all-files` | hooks trailing whitespace, end-of-file, check-yaml, pylint e pytest aprovados |
| `python -m py_compile` nos scripts Selenium e testes | aprovado |

O primeiro pre-commit removeu espaços finais do README e adicionou a quebra de arquivo final em `tests/test_cadastro.py`; a execução seguinte passou em todos os hooks.

## Integração MySQL e replicação

Com `RUN_MYSQL_INTEGRATION=1`, `python -m pytest -m integration -s -v` executou 1 teste: aprovado. O teste inseriu, consultou e alterou um registro sintético por meio do repositório MySQL e aguardou a leitura da alteração na réplica.

O teste registrou o nome sintético alterado `SOFIA-PI-SYNTHETIC-4e258fe8bf97483b8e51fbb7f19987fb-ALTERADO`; ele permanece nos volumes de dados do projeto.

`docker compose ... config --quiet` passou. Os serviços ativos são:

- `sofia-gqs-mysql-principal`, publicado em `127.0.0.1:3311`.
- `sofia-gqs-mysql-replica`, publicado em `127.0.0.1:3312`.
- Rede exclusiva `sofia-gqs-network` e volumes `sofia-gqs-mysql-principal-data` / `sofia-gqs-mysql-replica-data`.

Após reiniciar somente os dois containers da Sofia, consultei o registro alterado via usuário de aplicação nas duas portas. A idade e o formato do e-mail sintético permaneceram corretos nos dois nós.

Resultado de `SHOW REPLICA STATUS` após reinício:

```text
Source_Host: principal
Replica_IO_Running: Yes
Replica_SQL_Running: Yes
Seconds_Behind_Source: 0
Last_IO_Error:
Last_SQL_Error:
Auto_Position: 1
```

O container `atividade_refatoracao_kaua-mysql-1` permaneceu em execução, publicado em 3306. Nenhum comando de parada, reinício, remoção ou alteração foi executado contra ele. Nenhum volume, rede ou container do projeto do Kauã foi removido.

## Selenium existente

| Script | Resultado |
|---|---|
| `selenium_login_valido.py` | `CT-001 APROVADO`; login válido no site público de demonstração |
| `selenium_login_invalido.py` | `CT-002 APROVADO`; senha inválida recusada pelo site de demonstração |
| `test_selenium.py` | título `Google` obtido |

Esses scripts não automatizam a aplicação de cadastro, que é executada em terminal.

## Colaboração e itens não comprováveis

- `SofiaSchweigert/gqs-cadastro-pessoas#2`: PR de Fabiana para persistência MySQL, integrado na `main`; sem review ou comentário registrado nesse PR.
- `fabilorensoni/gqs-cadastro-pessoas#1`: PR de Sofia no repositório de Fabiana; revisão `APPROVED` por `fabilorensoni` em 11/11/2026.
- O repositório não contém o enunciado oficial do Projeto Integrador. A citação de JMeter no README antigo como atividade “prevista” não demonstra que o requisito seja obrigatório; nenhum plano ou resultado JMeter foi criado.
- Os commits disponíveis não comprovam atividade individual da Sofia em cada uma das 17 semanas letivas. Nenhuma atividade ou evidência foi retrodatada.
- Nenhum relatório PDF foi gerado.
