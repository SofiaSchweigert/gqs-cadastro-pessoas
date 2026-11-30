# Guia de Contribuição

## Padrões de código

- Utilizar nomes claros e descritivos.
- Utilizar indentação de quatro espaços.
- Documentar funções e classes.
- Manter o código organizado e legível.
- Evitar duplicação de código.

## Verificação de qualidade

Antes de realizar um commit, executar:

```bash
python -m pylint src
python -m pytest tests -v
python -m radon cc src -a -s
python -m radon mi src -s
```

## Versionamento

- Criar branches específicas para cada alteração.
- Utilizar mensagens de commit descritivas.
- Realizar testes antes de enviar alterações.
- Utilizar Pull Requests para integrar mudanças.

## Segurança

Não versionar senhas, credenciais, ambientes virtuais ou arquivos .env.

## Banco de dados

Verificar a conexão com o MySQL e o funcionamento da replicação antes de realizar alterações relacionadas à persistência de dados.