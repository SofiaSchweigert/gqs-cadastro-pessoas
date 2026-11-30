# Diário de desenvolvimento

## 2026-11-30 — conclusão técnica

- Revalidei a `main` limpa, consultei os PRs do repositório da Sofia e conferi a contribuição/revisão no repositório da Fabiana. Não reescrevi nem alterei o histórico existente.
- Criei `backup/pre-implementacao-20261130` e `integracao/projeto-final`. Configurei nome e e-mail Git somente no `.git/config` deste repositório; a API do GitHub associa o endereço histórico de Sofia à conta, mas a consulta direta à lista privada de e-mails verificados não foi autorizada pelo escopo disponível.
- Criei `.venv` e instalei as dependências já declaradas em `requirements.txt`.
- Corrigi os achados existentes do Pylint, alinhei os nomes dos métodos ao padrão Python, validei dados cadastrais e ampliei os testes unitários. A última execução reportou 10,00/10 e 31 testes unitários aprovados.
- Configurei serviços MySQL identificados como `sofia-gqs-*`, com portas 3311/3312, rede e volumes exclusivos. As senhas foram geradas localmente e mantidas no `.env` ignorado pelo Git.
- Configurei replicação GTID com auto-position. Um registro sintético foi inserido, consultado e alterado; a cópia alterada chegou à réplica. Depois reiniciei somente os dois containers da Sofia e confirmei o registro nos dois servidores e a retomada dos threads. O container do Kauã continuou em execução.
- Executei os três scripts Selenium existentes. Dois validaram o login válido/inválido no site público de demonstração e o terceiro obteve o título do Google; esses scripts não testam a aplicação de terminal.
- Atualizei README, CONTRIBUTING e checklist. A aplicabilidade do JMeter permanece pendente do enunciado oficial, ausente do repositório e não fornecido nesta etapa. Não gerei PDF.

Esta entrada descreve somente o trabalho realizado nesta sessão; não é evidência retroativa das 17 semanas letivas.
