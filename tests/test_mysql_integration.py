"""Optional live test for the Sofia MySQL primary and replica."""

import os
import time
from uuid import uuid4

import mysql.connector
import pytest

from cadastro import CadastroPessoas
from repositorio_pessoas_mysql import RepositorioPessoasMySQL

pytestmark = [
    pytest.mark.integration,
    pytest.mark.skipif(
        os.getenv("RUN_MYSQL_INTEGRATION") != "1",
        reason="Set RUN_MYSQL_INTEGRATION=1 to use the isolated MySQL services.",
    ),
]


def test_mysql_crud_replicates_with_gtid():
    """Persists a synthetic record and waits for its altered copy on replica."""
    cadastro = CadastroPessoas(RepositorioPessoasMySQL())
    nome = f"SOFIA-PI-SYNTHETIC-{uuid4().hex}"
    email = f"{uuid4().hex}@example.test"
    nome_alterado = f"{nome}-ALTERADO"
    email_alterado = f"alterado-{uuid4().hex}@example.test"

    cadastro.cadastrar(nome, 24, email)
    inserida = cadastro.buscar_por_nome(nome)

    assert inserida is not None
    assert (inserida.get_idade(), inserida.get_email()) == (24, email)

    alterada = cadastro.alterar(nome, nome_alterado, 25, email_alterado)

    assert alterada is not None
    assert cadastro.buscar_por_nome(nome) is None

    prazo = time.monotonic() + 30
    replica_porta = int(os.getenv("MYSQL_REPLICA_PORT", "3312"))
    while time.monotonic() < prazo:
        conexao = mysql.connector.connect(
            host=os.getenv("MYSQL_HOST", "127.0.0.1"),
            port=replica_porta,
            user=os.getenv("MYSQL_USER", "cadastro_app"),
            password=os.getenv("MYSQL_PASSWORD"),
            database=os.getenv("MYSQL_DATABASE", "cadastro"),
        )
        try:
            cursor = conexao.cursor()
            try:
                cursor.execute(
                    "SELECT idade, email FROM pessoa WHERE nome = %s LIMIT 1",
                    (nome_alterado,)
                )
                resultado = cursor.fetchone()
            finally:
                cursor.close()
        finally:
            conexao.close()

        if resultado == (25, email_alterado):
            print(f"Replicated synthetic record: {nome_alterado}")
            return
        time.sleep(0.5)

    pytest.fail("The altered synthetic record did not reach the replica.")
