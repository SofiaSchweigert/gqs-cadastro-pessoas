
"""Persistencia de pessoas em um servidor MySQL."""

from contextlib import contextmanager
import os

import mysql.connector
from dotenv import load_dotenv

from pessoa import Pessoa
from repositorio_pessoas import RepositorioPessoas


class RepositorioPessoasMySQL(RepositorioPessoas):
    """Implementa o contrato de repositorio usando MySQL."""

    def __init__(self) -> None:
        """Carrega configuracao e garante que a tabela exista."""
        load_dotenv()
        self.__host = os.getenv("MYSQL_HOST", "127.0.0.1")
        self.__port = int(os.getenv("MYSQL_PORT", "3311"))
        self.__usuario = os.getenv("MYSQL_USER", "cadastro_app")
        self.__senha = os.getenv("MYSQL_PASSWORD")
        self.__banco = os.getenv("MYSQL_DATABASE", "cadastro")

        if not self.__senha:
            raise RuntimeError("Configure MYSQL_PASSWORD no arquivo .env.")
        self.__criar_tabela()

    def __conectar(self):
        """Abre uma conexao com o banco configurado."""
        return mysql.connector.connect(
            host=self.__host,
            port=self.__port,
            user=self.__usuario,
            password=self.__senha,
            database=self.__banco
        )

    @contextmanager
    def __cursor(self):
        """Garante o fechamento do cursor e da conexao."""
        conexao = self.__conectar()
        try:
            cursor = conexao.cursor()
            try:
                yield conexao, cursor
            finally:
                cursor.close()
        finally:
            conexao.close()

    def __criar_tabela(self) -> None:
        """Cria a tabela de pessoas caso ainda nao exista."""
        with self.__cursor() as (_, cursor):
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS pessoa (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nome VARCHAR(255) NOT NULL,
                    idade INT NOT NULL,
                    email VARCHAR(255) NOT NULL
                )
            """)

    def cadastrar(self, pessoa: Pessoa) -> None:
        """Insere uma pessoa no banco."""
        with self.__cursor() as (conexao, cursor):
            cursor.execute(
                "INSERT INTO pessoa (nome, idade, email) VALUES (%s, %s, %s)",
                (pessoa.get_nome(), pessoa.get_idade(), pessoa.get_email())
            )
            conexao.commit()

    def buscar(self, nome: str) -> Pessoa | None:
        """Busca a primeira pessoa com o nome informado."""
        with self.__cursor() as (_, cursor):
            cursor.execute(
                "SELECT nome, idade, email FROM pessoa "
                "WHERE nome = %s ORDER BY id LIMIT 1",
                (nome,)
            )
            resultado = cursor.fetchone()

        if resultado is None:
            return None

        return Pessoa(resultado[0], resultado[1], resultado[2])

    def listar(self) -> list[Pessoa]:
        """Retorna as pessoas em ordem de cadastro."""
        with self.__cursor() as (_, cursor):
            cursor.execute(
                "SELECT nome, idade, email FROM pessoa ORDER BY id"
            )
            resultados = cursor.fetchall()

        return [Pessoa(nome, idade, email) for nome, idade, email in resultados]

    def alterar(self, nome: str, nova_pessoa: Pessoa) -> bool:
        """Atualiza a primeira pessoa com o nome informado."""
        with self.__cursor() as (conexao, cursor):
            cursor.execute(
                "SELECT id FROM pessoa WHERE nome = %s ORDER BY id LIMIT 1",
                (nome,)
            )
            resultado = cursor.fetchone()

            if resultado is None:
                return False

            cursor.execute(
                """
                UPDATE pessoa
                SET nome = %s, idade = %s, email = %s
                WHERE id = %s
                """,
                (
                    nova_pessoa.get_nome(),
                    nova_pessoa.get_idade(),
                    nova_pessoa.get_email(),
                    resultado[0]
                )
            )
            conexao.commit()

        return True
