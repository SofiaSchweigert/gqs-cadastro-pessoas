"""Testes das operações de cadastro."""

import pytest

from cadastro import CadastroPessoas
from main import (
    analisar_contato,
    analisar_email,
    analisar_faixa_etaria,
    analisar_pessoa,
    cadastrar_pessoa,
    exibir_menu,
)
from pessoa import Pessoa


def test_cadastrar_pessoa():
    """Confere armazenamento e quantidade."""
    cadastro = CadastroPessoas()
    cadastro.cadastrar("Ana", 20, "ana@example.com")

    pessoas = cadastro.listar()

    assert len(pessoas) == 1
    assert pessoas[0].get_nome() == "Ana"
    assert pessoas[0].get_idade() == 20
    assert pessoas[0].get_email() == "ana@example.com"


def test_buscar_por_nome():
    """Encontra uma pessoa já cadastrada."""
    cadastro = CadastroPessoas()
    cadastro.cadastrar("Ana", 20, "ana@example.com")

    encontrada = cadastro.buscar_por_nome("Ana")

    assert encontrada is not None
    assert encontrada.get_nome() == "Ana"
    assert encontrada.get_idade() == 20
    assert encontrada.get_email() == "ana@example.com"


def test_buscar_nome_inexistente_retorna_none():
    """Retorna None quando nao ha correspondencia."""
    assert CadastroPessoas().buscar_por_nome("Inexistente") is None


def test_listar_vazio_retorna_lista_vazia():
    """Permite listar um cadastro sem registros."""
    assert CadastroPessoas().listar() == []


def test_listar_preserva_ordem_e_nao_expoe_lista_interna():
    """Lista na ordem de cadastro sem permitir alteracao da lista interna."""
    cadastro = CadastroPessoas()
    cadastro.cadastrar("Ana", 20, "ana@example.com")
    cadastro.cadastrar("Bia", 21, "bia@example.com")

    pessoas = cadastro.listar()
    pessoas.clear()

    assert [pessoa.get_nome() for pessoa in cadastro.listar()] == ["Ana", "Bia"]


def test_alterar_pessoa():
    """Verifica a alteração e o armazenamento dos novos dados."""
    cadastro = CadastroPessoas()
    cadastro.cadastrar("Ana", 20, "ana@example.com")

    alterada = cadastro.alterar(
        "Ana",
        "Maria",
        25,
        "maria@example.com"
    )

    assert alterada is not None
    assert cadastro.buscar_por_nome("Ana") is None

    encontrada = cadastro.buscar_por_nome("Maria")

    assert encontrada is not None
    assert encontrada.get_nome() == "Maria"
    assert encontrada.get_idade() == 25
    assert encontrada.get_email() == "maria@example.com"
    assert len(cadastro.listar()) == 1


def test_alterar_nome_inexistente_retorna_none():
    """Nao cria registros quando o nome original nao existe."""
    cadastro = CadastroPessoas()

    assert cadastro.alterar(
        "Ausente",
        "Maria",
        25,
        "maria@example.com"
    ) is None
    assert cadastro.listar() == []


@pytest.mark.parametrize(
    ("nome", "idade", "email"),
    [
        (" ", 20, "ana@example.com"),
        ("Ana", -1, "ana@example.com"),
        ("Ana", True, "ana@example.com"),
        ("Ana", 20, "anaexample.com"),
        ("Ana", 20, "ana@@example.com"),
        ("Ana", 20, "ana @example.com"),
    ],
)
def test_cadastrar_rejeita_dados_invalidos(nome, idade, email):
    """Rejeita nomes, idades e e-mails malformados sem gravar registro."""
    cadastro = CadastroPessoas()

    with pytest.raises(ValueError):
        cadastro.cadastrar(nome, idade, email)

    assert cadastro.listar() == []


def test_pessoa_setters_validam_sem_substituir_valor_valido():
    """Preserva o valor anterior quando um setter recebe dado invalido."""
    pessoa = Pessoa("Ana", 20, "ana@example.com")

    with pytest.raises(ValueError):
        pessoa.set_nome("")
    with pytest.raises(ValueError):
        pessoa.set_idade(-1)
    with pytest.raises(ValueError):
        pessoa.set_email("invalido")

    assert (pessoa.get_nome(), pessoa.get_idade(), pessoa.get_email()) == (
        "Ana",
        20,
        "ana@example.com",
    )


@pytest.mark.parametrize(
    ("idade", "faixa"),
    [
        (11, "crianca"),
        (12, "adolescente"),
        (17, "adolescente"),
        (18, "adulto"),
        (59, "adulto"),
        (60, "idoso"),
    ],
)
def test_analisar_faixa_etaria(idade, faixa, capsys):
    """Classifica corretamente limites das faixas etarias."""
    analisar_faixa_etaria(idade)

    assert faixa in capsys.readouterr().out


@pytest.mark.parametrize(
    ("idade", "email", "resultado"),
    [
        (18, "ana@example.com", "Contato: completo"),
        (18, "invalido", "Contato: e-mail invalido"),
        (17, "ana@example.com", "Contato: menor de idade"),
    ],
)
def test_analisar_contato(idade, email, resultado, capsys):
    """Apresenta a situacao de contato de acordo com idade e e-mail."""
    analisar_contato(idade, email)

    assert resultado in capsys.readouterr().out


@pytest.mark.parametrize(
    ("email", "resultado"),
    [
        ("invalido", "E-mail invalido"),
        ("ana@gmail.com", "Provedor: Gmail"),
        ("ana@outlook.com", "Provedor: Outlook"),
        ("ana@example.com", "Provedor: outro"),
    ],
)
def test_analisar_email(email, resultado, capsys):
    """Identifica formato invalido e provedores tratados pela aplicacao."""
    analisar_email(email)

    assert resultado in capsys.readouterr().out


def test_analisar_pessoa_exibe_analise(monkeypatch, capsys):
    """Analisa os dados da pessoa encontrada pelo nome."""
    cadastro = CadastroPessoas()
    cadastro.cadastrar("Ana", 20, "ana@gmail.com")
    monkeypatch.setattr("builtins.input", lambda _: "Ana")

    analisar_pessoa(cadastro)

    resultado = capsys.readouterr().out
    assert "Faixa etaria: adulto" in resultado
    assert "Provedor: Gmail" in resultado
    assert "Contato: completo" in resultado


def test_exibir_menu_repete_entrada_nao_numerica(monkeypatch, capsys):
    """Solicita nova opcao depois de entrada nao numerica."""
    entradas = iter(("x", "6"))
    monkeypatch.setattr("builtins.input", lambda _: next(entradas))

    assert exibir_menu() == 6
    assert "Entrada invalida" in capsys.readouterr().out


def test_cadastrar_pessoa_informa_dados_invalidos(monkeypatch, capsys):
    """Nao armazena pessoa quando os dados informados sao invalidos."""
    cadastro = CadastroPessoas()
    entradas = iter((" ", "20", "ana@example.com"))
    monkeypatch.setattr("builtins.input", lambda _: next(entradas))

    cadastrar_pessoa(cadastro)

    assert "Dados invalidos" in capsys.readouterr().out
    assert cadastro.listar() == []


def test_cadastrar_pessoa_repete_idade_nao_numerica(monkeypatch, capsys):
    """Solicita novamente a idade quando a entrada nao e numerica."""
    cadastro = CadastroPessoas()
    entradas = iter(("Ana", "vinte", "20", "ana@example.com"))
    monkeypatch.setattr("builtins.input", lambda _: next(entradas))

    cadastrar_pessoa(cadastro)

    assert cadastro.buscar_por_nome("Ana") is not None
    assert "Entrada invalida" in capsys.readouterr().out
