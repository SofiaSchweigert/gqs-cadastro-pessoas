# Diário de desenvolvimento

## 2026-11-30 — conclusão técnica

- Revalidei a `main` limpa, consultei os PRs do repositório da Sofia e conferi a contribuição/revisão no repositório da Fabiana. Não reescrevi nem alterei o histórico existente.
- Criei `backup/pre-implementacao-20261130` e `integracao/projeto-final`. Configurei nome e e-mail Git somente no `.git/config` deste repositório; a API do GitHub associa o endereço histórico de Sofia à conta, mas a consulta direta à lista privada de e-mails verificados não foi autorizada pelo escopo disponível.
- Criei `.venv` e instalei as dependências já declaradas em `requirements.txt`.
- Corrigi os achados existentes do Pylint, alinhei os nomes dos métodos ao padrão Python, validei dados cadastrais e ampliei os testes unitários. A última execução reportou 10,00/10 e 31 testes unitários aprovados.
- Configurei serviços MySQL identificados como `sofia-gqs-*`, com portas 3311/3312, rede e volumes exclusivos. As senhas foram geradas localmente e mantidas no `.env` ignorado pelo Git.
- Configurei replicação GTID com auto-position. Um registro sintético foi inserido, consultado e alterado; a cópia alterada chegou à réplica. Depois reiniciei somente os dois containers da Sofia e confirmei o registro nos dois servidores e a retomada dos threads. O container do Kauã continuou em execução.
- Executei os três scripts Selenium existentes. Dois validaram o login válido/inválido no site público de demonstração e o terceiro obteve o título do Google; esses scripts não testam a aplicação de terminal e não integram os requisitos da entrega final.
- Não gerei PDF, conforme solicitado, e aguardava o modelo visual.

Esta entrada descreve somente o trabalho realizado nesta sessão; não é evidência retroativa das 17 semanas letivas.

## 2026-11-30 — confronto com a atualização final do enunciado

- Localizei e li integralmente o enunciado oficial, incluindo a atualização final das seções 9 a 19. O arquivo estava em `C:\Users\Usuário\Downloads`, fora da raiz do repositório.
- Confirmei que Selenium está explicitamente fora do escopo final e que JMeter não está listado como requisito obrigatório. A replicação GTID permanece documentada como evidência adicional.
- Consultei os PRs no GitHub. A contribuição de Sofia no PR #1 do repositório de Fabiana tem revisão `APPROVED` por Fabiana e foi integrada; o PR #2 de Fabiana no repositório da Sofia foi integrado sem reviews registradas.
- Comparei o requisito de um commit próprio em cada uma das 17 semanas com o histórico observável. No momento da comparação, antes do commit documental desta revisão, a branch local tinha nove commits individuais de Sofia em duas datas (11/11 e 30/11/2026), sem evidência para as 17 semanas. Não criei commits retroativos nem alterei o histórico.
- Atualizei README, CONTRIBUTING, checklist e evidências para registrar conformidades, exclusões de escopo e pendências. A branch final continua local e o PDF permanece aguardando o modelo visual.

## 2026-11-30 — relatório técnico e resultados complementares de desempenho

- Consultei o relatório técnico do Kauã somente para referência visual (paleta azul-marinho/verde-petróleo, organização de seções, tabelas e cabeçalho/rodapé); o conteúdo, os resultados e o histórico deste documento são exclusivamente da Sofia.
- Li o PDF `Relatorio_JMeter_Sofia_ABNT.docx.pdf` fornecido pela estudante. Transcrevi suas 24 medições de SELECT/INSERT para duas cargas e incluí a interpretação e as limitações sem atribuir esses números a um novo teste.
- Extraí e recortei as duas capturas originais do JMeter para remover a página de perfil ao fundo, mantendo visíveis o relatório agregado, as amostras e as métricas. As imagens estão em `docs/evidencias/imagens/`.
- Gerei o relatório técnico próprio em `docs/Relatorio_Tecnico_GQS.pdf`, com procedimentos reproduzíveis, resultados de qualidade e MySQL, histórico, colaboração, escopo do Selenium e a limitação dos commits semanais.
- O PDF não transforma as lacunas de evidência das 17 semanas em requisito atendido. Nenhuma senha, token ou `.env` foi incluído no relatório ou nos arquivos selecionados para publicação.

## 2026-11-30 — validação final e publicação

- Validei o PDF final com 14 páginas, conferi os elementos textuais e confirmei que a cópia em Downloads tem o mesmo SHA-256 do arquivo versionado.
- Reexecutei PyTest (31 aprovados, 1 integração MySQL ignorado no conjunto padrão), Pylint (10,00/10), RADON (49 blocos, média 2,20, todos os módulos com MI A) e pre-commit; todos passaram.
- Confirmei a identidade local de Sofia e que `.env` permanece ignorado e fora do commit. O primeiro push da branch `integracao/projeto-final` publicou o commit `abba718`; o SHA remoto conferiu com o local.
- A contagem histórica atual é 12 commits individuais atribuídos a Sofia em duas datas (11/11 e 30/11/2026), sem evidência para as 17 semanas. Nenhuma data ou autoria anterior foi reescrita.
