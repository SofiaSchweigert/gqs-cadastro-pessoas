"""Interface do sistema de cadastro de pessoas."""

from cadastro import CadastroPessoas
from pessoa import Pessoa
from repositorio_pessoas_mysql import RepositorioPessoasMySQL


def _ler_inteiro(mensagem: str) -> int:
    """Solicita um numero inteiro e repete diante de entrada nao numerica."""
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada invalida. Informe um numero inteiro.")


def exibir_menu() -> int:
    """Exibe o menu principal."""
    print("=========================")
    print(" CADASTRO DE PESSOAS")
    print("=========================")
    print("1 - Cadastrar pessoa")
    print("2 - Consultar pessoa")
    print("3 - Alterar pessoa")
    print("4 - Listar pessoas")
    print("5 - Avaliar cadastro")
    print("6 - Sair")

    return _ler_inteiro("Escolha uma opcao: ")


def cadastrar_pessoa(cadastro: CadastroPessoas) -> None:
    """Cadastra uma nova pessoa."""
    nome = input("Informe o nome: ")
    idade = _ler_inteiro("Informe a idade: ")
    email = input("Informe o email: ")

    try:
        cadastro.cadastrar(nome, idade, email)
    except ValueError as erro:
        print(f"Dados invalidos: {erro}")
        return

    if idade >= 18:
        print("Situacao: Maior de idade")
    else:
        print("Situacao: Menor de idade")


def exibir_pessoa(pessoa: Pessoa) -> None:
    """Exibe os dados de uma pessoa."""
    print("Nome: " + pessoa.get_nome())
    print("Idade: " + str(pessoa.get_idade()))
    print("Email: " + pessoa.get_email())

    if pessoa.get_idade() >= 18:
        print("Situacao: Maior de idade")
    else:
        print("Situacao: Menor de idade")


def consultar_pessoa(cadastro: CadastroPessoas) -> None:
    """Consulta uma pessoa pelo nome."""
    procurado = input("Nome para consulta: ")
    pessoa = cadastro.buscar_por_nome(procurado)

    if pessoa is None:
        print("Nao encontrado")
    else:
        exibir_pessoa(pessoa)


def alterar_pessoa(cadastro: CadastroPessoas) -> None:
    """Altera os dados de uma pessoa."""
    procurado = input("Nome para alterar: ")
    pessoa = cadastro.buscar_por_nome(procurado)

    if pessoa is None:
        print("Nao encontrado")
    else:
        novo_nome = input("Novo nome: ")
        nova_idade = _ler_inteiro("Nova idade: ")
        novo_email = input("Novo email: ")

        try:
            pessoa_alterada = cadastro.alterar(
                procurado,
                novo_nome,
                nova_idade,
                novo_email
            )
        except ValueError as erro:
            print(f"Dados invalidos: {erro}")
            return

        if pessoa_alterada is not None:
            print("Pessoa alterada!")
            exibir_pessoa(pessoa_alterada)
        else:
            print("Nao foi possivel alterar a pessoa.")


def listar_pessoas(cadastro: CadastroPessoas) -> None:
    """Lista todas as pessoas cadastradas."""
    pessoas = cadastro.listar()

    if len(pessoas) == 0:
        print("Nenhuma pessoa cadastrada")

    for pessoa in pessoas:
        exibir_pessoa(pessoa)
        print("-------------------------------------------------")

    print("Total: " + str(len(pessoas)))


def analisar_faixa_etaria(idade: int) -> None:
    """Analisa a faixa etaria de uma pessoa."""
    if idade < 12:
        print("Faixa etaria: crianca")
    elif idade < 18:
        print("Faixa etaria: adolescente")
    elif idade < 60:
        print("Faixa etaria: adulto")
    else:
        print("Faixa etaria: idoso")


def analisar_contato(idade: int, email: str) -> None:
    """Analisa a situacao do contato."""
    if idade >= 18 and "@" in email:
        print("Contato: completo")
    elif idade >= 18:
        print("Contato: e-mail invalido")
    else:
        print("Contato: menor de idade")


def analisar_email(email: str) -> None:
    """Analisa o endereco de e-mail."""
    if (
        email.count("@") != 1
        or email.startswith("@")
        or email.endswith("@")
        or any(caractere.isspace() for caractere in email)
    ):
        print("E-mail invalido")
    elif email.endswith("@gmail.com"):
        print("Provedor: Gmail")
    elif email.endswith("@outlook.com"):
        print("Provedor: Outlook")
    else:
        print("Provedor: outro")


def analisar_pessoa(cadastro: CadastroPessoas) -> None:
    """Analisa os dados de uma pessoa."""
    procurado = input("Nome para analisar: ")
    pessoa = cadastro.buscar_por_nome(procurado)

    if pessoa is None:
        print("Pessoa nao encontrada")
    else:
        analisar_faixa_etaria(pessoa.get_idade())
        analisar_email(pessoa.get_email())
        analisar_contato(
            pessoa.get_idade(),
            pessoa.get_email()
        )


def executar() -> None:
    """Executa o menu principal da aplicacao."""
    cadastro = CadastroPessoas(RepositorioPessoasMySQL())
    op = 0

    while op != 6:
        op = exibir_menu()

        if op == 1:
            cadastrar_pessoa(cadastro)
        elif op == 2:
            consultar_pessoa(cadastro)
        elif op == 3:
            alterar_pessoa(cadastro)
        elif op == 4:
            listar_pessoas(cadastro)
        elif op == 5:
            analisar_pessoa(cadastro)
        elif op == 6:
            print("Saindo...")
        else:
            print("Opcao invalida")


if __name__ == "__main__":
    executar()
