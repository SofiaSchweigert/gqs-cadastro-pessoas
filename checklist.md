# Checklist de conclusão do Projeto Integrador

## Implementação e qualidade

- [x] Modularização, classes e contrato comum de repositório.
- [x] Cadastro, consulta, alteração, listagem e análises existentes.
- [x] Validação de nome, idade e formato básico de e-mail; entrada numérica inválida solicita nova entrada.
- [x] Repositório em memória e repositório MySQL com parâmetros de conexão configuráveis.
- [x] Pytest cobre operações, entradas inválidas, limites de faixa etária e saídas das análises.
- [x] Pylint executado em `src`, sem desabilitar verificações; resultado medido: 10,00/10.
- [x] `fail-under=10` configurado no `.pylintrc`.
- [x] Radon executado: complexidade média A; índice de manutenibilidade A em todos os módulos.
- [x] Configuração do pre-commit validada; execução real dos hooks registrada em `docs/evidencias/validacao-final.md`.

## Selenium e desempenho

- [x] Cenário de login válido executado contra o site de demonstração e aprovado.
- [x] Cenário de senha inválida executado contra o site de demonstração e aprovado.
- [x] Smoke test existente do Google executado; o título esperado foi obtido.
- [x] Escopo Selenium documentado: os scripts atuais não automatizam a interface de cadastro, que é de terminal.
- [ ] Confirmar os requisitos com o enunciado oficial, que não está versionado nem foi fornecido nesta etapa.
- [ ] Determinar se JMeter é obrigatório; o repositório apenas o cita como atividade prevista e não contém plano ou resultados. Não declarar teste de desempenho realizado.

## MySQL e isolamento

- [x] Portas 3311 e 3312 verificadas antes de iniciar os serviços; usadas somente pelos containers nomeados da Sofia.
- [x] Containers, rede e volumes da Sofia são separados dos recursos do Kauã; seus serviços publicam apenas em loopback.
- [x] Credenciais aleatórias da Sofia mantidas somente em `.env`, ignorado pelo Git; nenhuma senha é registrada neste checklist.
- [x] Aplicação alinhada à porta 3311; Compose configura principal 3311 e réplica 3312.
- [x] GTID e auto-position configurados; `Replica_IO_Running=Yes`, `Replica_SQL_Running=Yes`, `Auto_Position=1`, atraso observado 0.
- [x] Cadastro, consulta e alteração de registro sintético verificados no principal e na réplica.
- [x] Os containers da Sofia foram reiniciados sem remoção de volumes; o registro alterado continuou consultável nos dois servidores.
- [x] O container do Kauã permaneceu em execução e não foi parado, reiniciado, alterado ou removido.

## Documentação, colaboração e histórico

- [x] README, CONTRIBUTING e este checklist atualizados.
- [x] Diário de desenvolvimento e evidências dos resultados reais adicionados em `docs/`.
- [x] Colaboração documentada por PRs existentes; revisão APPROVED de Fabiana identificada no PR #1 do repositório dela. PR #2 no repositório da Sofia não tem reviews registradas.
- [x] Histórico anterior mantido; contribuições de Fabiana e do professor Juliano não foram atribuídas à Sofia.
- [ ] A atividade individual da Sofia em cada uma das 17 semanas letivas não é demonstrada pelo histórico Git disponível; não foram criados registros retroativos.
- [ ] Gerar PDF somente após receber e seguir o modelo visual solicitado.

## Identidade e commits

- [x] Criadas as branches `backup/pre-implementacao-20261130` e `integracao/projeto-final`; a `main` original foi preservada.
- [x] Nome e e-mail Git definidos apenas localmente neste repositório. A API associa o e-mail histórico da Sofia à conta; a lista privada de e-mails verificados não foi consultável pelo token do GitHub CLI disponível.
- [x] Commits separados por código/qualidade, MySQL/GTID e documentação, todos na branch `integracao/projeto-final` e atribuídos localmente a Sofia.
