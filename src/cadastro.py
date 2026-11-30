
"""Gerenciamento do cadastro de pessoas."""

from pessoa import Pessoa
from repositorio_pessoas import RepositorioPessoas
from repositorio_pessoas_memoria import RepositorioPessoasMemoria


class CadastroPessoas:
    """Gerencia pessoas por meio de um repositorio substituivel."""

    def __init__(self, repositorio: RepositorioPessoas | None = None) -> None:
        """Inicializa com o repositorio informado ou um repositorio em memoria."""
        if repositorio is None:
            repositorio = RepositorioPessoasMemoria()
        self.__repositorio = repositorio

    def cadastrar(self, nome: str, idade: int, email: str) -> Pessoa:
        """Valida e cadastra uma pessoa."""
        pessoa = Pessoa(nome, idade, email)
        self.__repositorio.cadastrar(pessoa)
        return pessoa

    def buscar_por_nome(self, nome: str) -> Pessoa | None:
        """Busca uma pessoa pelo nome."""
        return self.__repositorio.buscar(nome)

    def listar(self) -> list[Pessoa]:
        """Lista todas as pessoas cadastradas."""
        return self.__repositorio.listar()

    def alterar(
        self,
        nome: str,
        novo_nome: str,
        nova_idade: int,
        novo_email: str,
    ) -> Pessoa | None:
        """Valida e substitui os dados de uma pessoa existente."""
        nova_pessoa = Pessoa(novo_nome, nova_idade, novo_email)

        if self.__repositorio.alterar(nome, nova_pessoa):
            return nova_pessoa

        return None
