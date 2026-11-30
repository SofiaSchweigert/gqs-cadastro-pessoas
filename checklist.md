# Checklist final — enunciado oficial, seções 9–19

Base: leitura integral de `Enunciado_Oficial_Projeto_Integrador_GQS.md`, encontrado em `C:\Users\Usuário\Downloads` (fora da raiz e do índice do repositório). Estados refletem o repositório local e evidências consultadas; `[ ]` identifica requisito não comprovado ou entrega ainda pendente, não uma atividade presumida.

## 9. Escopo obrigatório

- [x] Cadastro de Pessoas modularizado, com funções, classes, responsabilidades separadas e funcionalidades de cadastro, consulta, alteração, listagem e análise.
- [x] RADON, Pylint, pre-commit e PyTest configurados e executados; resultados reproduzíveis registrados em `docs/evidencias/validacao-final.md`.
- [x] DAO/repositórios em memória e MySQL, Docker Compose e replicação MySQL configurados; replicação GTID documentada como evidência adicional.
- [x] Git/GitHub, branches, integração e colaboração evidenciados por histórico e PRs existentes.
- [x] Selenium explicitamente excluído do escopo da entrega final; os scripts anteriores permanecem no repositório, mas não são critério de atendimento.
- [x] JMeter não aparece como requisito obrigatório no enunciado final; a atividade entregue pela estudante foi registrada como evidência complementar, sem apresentá-la como requisito do aplicativo.

## 10. Histórico semanal de commits — NÃO ATENDIDO

- [ ] Mínimo de um commit próprio em cada uma das 17 semanas letivas.
- Evidência observável antes desta atualização documental: a branch local continha nove commits individuais não-merge de Sofia: cinco históricos (um datado de 11/11/2026 e quatro de 30/11/2026) e quatro da conclusão técnica, todos em 30/11/2026. Os commits documentais desta revisão também são datados de 30/11/2026 e não comprovam semanas anteriores. Não há evidência no histórico disponível para 17 semanas distintas.
- Commits de Fabiana, do professor Juliano e merges de integração não foram contabilizados como commits próprios de atividade semanal.
- O requisito não pode ser corrigido honestamente após o período letivo por commits retroativos ou artificiais. Nenhum histórico foi reescrito.

## 11. Organização profissional

- [x] Código-fonte, testes, infraestrutura, documentação, dependências e configurações estão separados em diretórios/arquivos próprios.
- [x] `.gitignore` exclui `.venv/`, caches e `.env`; credenciais locais não são versionadas.
- [x] Estão presentes `README.md`, `CONTRIBUTING.md`, `.pylintrc`, `.pre-commit-config.yaml`, `pytest.ini`, `requirements.txt` e Compose em `infra/`.

## 12. Documentação

- [x] README identifica o projeto, funcionalidades, diretórios, tecnologias, preparação, execução, Docker/MySQL, testes e práticas de qualidade.
- [x] CONTRIBUTING descreve ambiente, verificações, padrões de commits, branches, Pull Requests, revisão e integração.
- [x] Configurações e finalidade das ferramentas estão descritas; evidências registram as execuções reais.

## 13. Colaboração entre estudantes

- [x] PR #1 no repositório `fabilorensoni/gqs-cadastro-pessoas`: Sofia contribuiu a partir de seu repositório/fork; Fabiana registrou `APPROVED` em 11/11/2026 e o PR foi integrado.
- [x] PR #2 no repositório `SofiaSchweigert/gqs-cadastro-pessoas`: contribuição de Fabiana para MySQL integrada em 12/11/2026. Esse PR não tem reviews registradas.
- [x] PRs e resultados foram consultados no GitHub. A colaboração anterior comprovada não precisa ser repetida.

## 14. Gerência de configuração e rastreabilidade

- [x] Histórico original, autores e datas foram preservados; alterações de Sofia são distinguidas das contribuições de colegas e docente.
- [x] `main` e `backup/pre-implementacao-20261130` permanecem no baseline `60a435e`; as alterações desta conclusão estão separadas em `integracao/projeto-final`.
- [x] Commits e PRs anteriores estão relacionados à implementação e às evidências.
- [ ] A branch local `integracao/projeto-final` ainda não foi publicada no GitHub; nenhuma branch remota com esse nome existe.

## 15. Funcionamento e reprodutibilidade

- [x] PyTest padrão: 31 aprovados, 1 ignorado (integração MySQL opt-in).
- [x] Integração MySQL ao vivo: 1 aprovado, incluindo inserção, consulta, alteração e leitura da réplica.
- [x] Pylint: 10,00/10 com `fail-under=10`; Radon: média de complexidade A e MI A em todos os módulos; pre-commit aprovado.
- [x] Aplicação, MySQL principal/réplica e persistência após reiniciar os containers da Sofia foram validados. O container do Kauã em 3306 não foi alterado.
- [x] README contém comandos para reproduzir o ambiente e as verificações.

## 16. Autoria

- [x] Commits preexistentes mantêm as autorias de Sofia, Fabiana e Juliano; contribuições alheias não foram atribuídas a Sofia.
- [x] Identidade local Git é `Sofia Emanuelli Perotti Schweigert <sschweigert@alunos.utfpr.edu.br>`. O endereço está associado à conta no GitHub; não foi possível consultar a lista privada de e-mails verificados com o escopo disponível no CLI.
- [x] Os commits desta conclusão foram criados com a identidade local de Sofia. A autoria não prova a exigência semanal que falta.

## 17. Critérios de avaliação

- [x] Evolução funcional, estrutura, documentação, qualidade, testes, persistência, infraestrutura, colaboração e autoria têm evidências, conforme os itens acima e `docs/evidencias/validacao-final.md`.
- [ ] O critério quantitativo de commits próprios semanais continua não atendido.
- [ ] A publicação dos commits locais no GitHub está pendente de autorização para push.

## 18. Entrega

- [x] Repositório individual existente: `SofiaSchweigert/gqs-cadastro-pessoas`.
- [ ] Publicar a branch `integracao/projeto-final` no GitHub para disponibilizar as mudanças desta conclusão.
- [x] Relatório técnico em PDF gerado em `docs/Relatorio_Tecnico_GQS.pdf`, com identidade visual própria, fontes de evidência da Sofia, procedimentos de reprodução e resultados JMeter complementares.
- [x] Capturas autênticas do relatório JMeter foram incluídas em `docs/evidencias/imagens/`, sem expor o conteúdo da página de perfil ao fundo.

## 19. Disposições finais

- [x] Não foram fabricados commits, datas, autoria, atividades semanais ou resultados.
- [x] Replicação MySQL mantida como evidência adicional; Selenium e JMeter não foram tratados como requisitos.

## Próximas ações

1. Publicar a branch `integracao/projeto-final` no GitHub e verificar o commit remoto.
2. Manter a ressalva do requisito de 17 semanas; não é possível suprir retroativamente a ausência de evidências sem registros autênticos.
