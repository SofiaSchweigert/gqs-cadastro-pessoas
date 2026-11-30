\# gqs-cadastro-pessoas



Projeto evolutivo de cadastro de pessoas em Python, desenvolvido na disciplina de Gestão da Qualidade de Software.



\## Objetivo



Aplicar conceitos de qualidade de software, modularização, versionamento, testes automatizados, análise estática e persistência de dados.



\## Tecnologias utilizadas



\- Python

\- Git e GitHub

\- Pytest

\- Pylint

\- Pre-commit

\- Selenium

\- Radon

\- Docker

\- MySQL

\- Apache JMeter (testes de desempenho previstos)



\## Funcionalidades



\- Cadastro de pessoas.

\- Consulta por nome.

\- Alteração de dados.

\- Listagem de pessoas.

\- Análise de dados cadastrais.

\- Persistência em memória e MySQL.



\## Execução do projeto



Instalar as dependências:



```bash

pip install -r requirements.txt

```



Executar a aplicação após configurar o MySQL e as variáveis de ambiente:



```bash

python src/main.py

```



\## Testes automatizados



```bash

python -m pytest tests -v

```



Foram executados três testes automatizados em memória, todos aprovados: cadastro, busca e alteração de pessoas.



\## Análise de qualidade



```bash

python -m radon cc src -a -s

python -m radon mi src -s

```



Resultados obtidos:



\- 43 blocos de código analisados.

\- Complexidade ciclomática média de 1,86.

\- Classificação média A.

\- Todos os arquivos classificados como A no índice de manutenibilidade.



\## Banco de dados MySQL



O ambiente utiliza Docker Compose com dois servidores MySQL.



| Servidor | Porta |

|---|---|

| Principal | 3311 |

| Réplica | 3312 |



A replicação foi configurada utilizando GTID e validada por meio da consulta dos registros nos dois servidores.



Resultados da verificação:



\- Replica\_IO\_Running: Yes

\- Replica\_SQL\_Running: Yes

\- Seconds\_Behind\_Source: 0

\- Nenhum erro de replicação identificado.



\## Segurança



As credenciais do banco de dados são armazenadas em arquivos .env locais, que não devem ser versionados no GitHub.

