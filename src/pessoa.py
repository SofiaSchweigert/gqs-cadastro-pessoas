"""Modelo e validacao dos dados de uma pessoa."""


class Pessoa:
    """Representa uma pessoa com dados cadastrais validados."""

    def __init__(self, nome: str, idade: int, email: str) -> None:
        self.__nome = self.__validar_nome(nome)
        self.__idade = self.__validar_idade(idade)
        self.__email = self.__validar_email(email)

    @staticmethod
    def __validar_nome(nome: str) -> str:
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome nao pode ser vazio.")
        return nome.strip()

    @staticmethod
    def __validar_idade(idade: int) -> int:
        if isinstance(idade, bool) or not isinstance(idade, int) or idade < 0:
            raise ValueError("A idade deve ser um numero inteiro nao negativo.")
        return idade

    @staticmethod
    def __validar_email(email: str) -> str:
        if not isinstance(email, str):
            raise ValueError("O e-mail deve ser texto.")

        email = email.strip()
        local, separador, dominio = email.partition("@")
        if (
            not separador
            or not local
            or not dominio
            or email.count("@") != 1
            or any(caractere.isspace() for caractere in email)
        ):
            raise ValueError("Informe um e-mail com formato valido.")
        return email

    def get_nome(self) -> str:
        """Retorna o nome."""
        return self.__nome

    def get_idade(self) -> int:
        """Retorna a idade."""
        return self.__idade

    def get_email(self) -> str:
        """Retorna o e-mail."""
        return self.__email

    def set_nome(self, nome: str) -> None:
        """Atualiza o nome depois de valida-lo."""
        self.__nome = self.__validar_nome(nome)

    def set_idade(self, idade: int) -> None:
        """Atualiza a idade depois de valida-la."""
        self.__idade = self.__validar_idade(idade)

    def set_email(self, email: str) -> None:
        """Atualiza o e-mail depois de valida-lo."""
        self.__email = self.__validar_email(email)
