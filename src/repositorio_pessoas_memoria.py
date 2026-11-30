
"""Repositorio em memoria para testes e execucoes locais."""

from repositorio_pessoas import RepositorioPessoas
from pessoa import Pessoa


class RepositorioPessoasMemoria(RepositorioPessoas):
    """Armazena pessoas em uma lista durante a execucao."""

    def __init__(self) -> None:
        self.__pessoas = []

    def cadastrar(self, pessoa: Pessoa) -> None:
        """Adiciona uma pessoa ao repositorio."""
        self.__pessoas.append(pessoa)

    def buscar(self, nome: str) -> Pessoa | None:
        """Retorna a primeira pessoa com o nome informado."""
        for pessoa in self.__pessoas:
            if pessoa.get_nome() == nome:
                return pessoa
        return None

    def listar(self) -> list[Pessoa]:
        """Retorna uma copia da lista de pessoas."""
        return self.__pessoas.copy()

    def alterar(self, nome: str, nova_pessoa: Pessoa) -> bool:
        """Substitui os dados da pessoa identificada pelo nome."""
        pessoa = self.buscar(nome)

        if pessoa is None:
            return False

        indice = self.__pessoas.index(pessoa)
        self.__pessoas[indice] = nova_pessoa
        return True
