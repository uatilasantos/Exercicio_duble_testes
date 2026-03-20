import pytest
from app import GerenciadorUsuarios, RepositorioUsuariosFake

@pytest.fixture
def repositorio_fake():
    return RepositorioUsuariosFake()


@pytest.fixture
def gerenciador(repositorio_fake):
    return GerenciadorUsuarios(repositorio_fake)

def test_registrar_e_encontrar_usuario(gerenciador):
    gerenciador.registrar_usuario("João")

    usuario = gerenciador.encontrar_usuario("João")

    assert usuario == "João"

def test_buscar_usuario_inexistente(gerenciador):
    usuario = gerenciador.encontrar_usuario("Maria")

    assert usuario is None