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

Os scripts Selenium foram executados como artefatos de exercícios independentes já presentes no repositório. A atualização final do enunciado exclui esses exercícios do escopo da entrega; os resultados abaixo são apenas suplementares e não são usados para comprovar requisito do Cadastro de Pessoas.

| Script | Resultado |
|---|---|
| `selenium_login_valido.py` | `CT-001 APROVADO`; login válido no site público de demonstração |
| `selenium_login_invalido.py` | `CT-002 APROVADO`; senha inválida recusada pelo site de demonstração |
| `test_selenium.py` | título `Google` obtido |

Esses scripts não automatizam a aplicação de cadastro, que é executada em terminal.

## Apache JMeter — evidência complementar

Fonte: PDF fornecido pela estudante, `Relatorio_JMeter_Sofia_ABNT.docx.pdf` (3 páginas), que descreve 24 medições do Relatório Agregado do Apache JMeter e inclui capturas da interface. As duas capturas abaixo foram extraídas do documento e recortadas para mostrar apenas a janela do JMeter; não são capturas produzidas nesta validação.

Metodologia declarada na fonte: operações JDBC `SELECT` e `INSERT`; experimento A mantém 50 loops por thread; experimento B mantém 500 operações por teste distribuídas conforme o número de threads; tempo de inicialização (ramp-up) de 1 segundo. Cada operação tem seis configurações por experimento, totalizando 24 medições. O documento declara 0% de erros em todas elas.

### SELECT

| Threads | A: média (ms) | A: vazão (req/s) | B: loops | B: média (ms) | B: vazão (req/s) |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 909,1 | 500 | 0 | 2.252,3 |
| 5 | 0 | 288,7 | 100 | 0 | 588,2 |
| 10 | 0 | 526,9 | 50 | 0 | 530,8 |
| 25 | 3 | 1.032,2 | 20 | 1 | 505,6 |
| 50 | 0 | 2.465,5 | 10 | 1 | 503,0 |
| 100 | 0 | 4.878,0 | 5 | 2 | 499,5 |

### INSERT

| Threads | A: média (ms) | A: vazão (req/s) | B: loops | B: média (ms) | B: vazão (req/s) |
|---:|---:|---:|---:|---:|---:|
| 1 | 7 | 125,6 | 500 | 7 | 139,9 |
| 5 | 10 | 195,0 | 100 | 11 | 268,0 |
| 10 | 12 | 334,4 | 50 | 11 | 344,8 |
| 25 | 16 | 741,4 | 20 | 13 | 407,5 |
| 50 | 20 | 1.295,3 | 10 | 13 | 458,3 |
| 100 | 19 | 2.594,7 | 5 | 16 | 477,6 |

Na carga A, SELECT atingiu 4.878,0 req/s com 100 threads; INSERT atingiu 2.594,7 req/s. Na concorrência B, a vazão de SELECT caiu de 2.252,3 para 499,5 req/s entre 1 e 100 threads, enquanto INSERT subiu de 139,9 para 477,6 req/s. Médias `0 ms` são o arredondamento apresentado no relatório, não duração nula. O ramp-up curto pode afetar particularmente medições breves.

O relatório entregue não preserva os arquivos brutos JTL nem identifica detalhadamente o host, os recursos de hardware, a configuração completa do banco ou uma relação verificável com o Compose GTID deste projeto. Por isso, os valores são apresentados como resultados da atividade JMeter fornecida, não como benchmark que possa ser reproduzido ou comparado com a implantação atual. JMeter é evidência suplementar, não requisito obrigatório do enunciado final.

Capturas reais recortadas da janela do relatório agregado:

![JMeter: SELECT, experimento A, 100 threads e 5.000 amostras](imagens/jmeter-select-100-threads.png)

![JMeter: INSERT, experimento B, 100 threads e 500 amostras](imagens/jmeter-insert-100-threads.png)

Os recortes preservam as métricas exibidas pelo JMeter (inclusive `0.00%` de erro) e omitem apenas a página de perfil que aparecia atrás da janela do aplicativo na captura original.

## Enunciado oficial, colaboração e itens não comprováveis

- O enunciado completo foi consultado em `C:\Users\Usuário\Downloads\Enunciado_Oficial_Projeto_Integrador_GQS.md`; não está dentro da raiz do repositório. Sua atualização final exclui Selenium da entrega e não lista JMeter como requisito obrigatório.
- `SofiaSchweigert/gqs-cadastro-pessoas#2`: PR de Fabiana para persistência MySQL, integrado na `main`; sem reviews registradas nesse PR.
- `fabilorensoni/gqs-cadastro-pessoas#1`: PR de Sofia enviado a partir do repositório/fork de Sofia, integrado em 11/11/2026 e revisado `APPROVED` por `fabilorensoni`.
- No ponto de auditoria usado para esta entrega, a branch local contém 11 commits individuais não-merge de Sofia, datados em 11/11 (um) e 30/11/2026 (dez), além dos merges históricos de integração. A distribuição não comprova um commit próprio em cada uma das 17 semanas; nenhum registro foi retrodatado e nenhuma contribuição de colegas ou docente foi contabilizada como própria.
- O estado de publicação da branch é registrado no checklist e atualizado após a confirmação do push.
- O relatório técnico foi gerado em `docs/Relatorio_Tecnico_GQS.pdf`. O atendimento do histórico das 17 semanas continua não comprovado; o PDF não o apresenta como concluído.
