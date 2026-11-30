
"""Contrato comum para repositorios de pessoas."""

from abc import ABC, abstractmethod

from pessoa import Pessoa


class RepositorioPessoas(ABC):
    """Define operacoes de persistencia do cadastro."""

    @abstractmethod
    def cadastrar(self, pessoa: Pessoa) -> None:
        """Armazena uma pessoa."""
        raise NotImplementedError

    @abstractmethod
    def buscar(self, nome: str) -> Pessoa | None:
        """Busca uma pessoa pelo nome."""
        raise NotImplementedError

    @abstractmethod
    def listar(self) -> list[Pessoa]:
        """Retorna as pessoas armazenadas."""
        raise NotImplementedError

    @abstractmethod
    def alterar(self, nome: str, nova_pessoa: Pessoa) -> bool:
        """Substitui a pessoa identificada pelo nome."""
        raise NotImplementedError
