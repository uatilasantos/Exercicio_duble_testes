from abc import ABC, abstractmethod
from typing import Optional


# Interface do repositório
class IRepositorioUsuarios(ABC):

    @abstractmethod
    def adicionar_usuario(self, nome: str):
        pass

    @abstractmethod
    def buscar_usuario(self, nome: str) -> Optional[str]:
        pass


# Implementação FAKE (em memória)
class RepositorioUsuariosFake(IRepositorioUsuarios):

    def __init__(self):
        self.usuarios = {}

    def adicionar_usuario(self, nome: str):
        self.usuarios[nome] = nome

    def buscar_usuario(self, nome: str) -> Optional[str]:
        return self.usuarios.get(nome)


# Classe que vamos testar
class GerenciadorUsuarios:

    def __init__(self, repositorio: IRepositorioUsuarios):
        self.repositorio = repositorio

    def registrar_usuario(self, nome: str):
        self.repositorio.adicionar_usuario(nome)

    def encontrar_usuario(self, nome: str) -> Optional[str]:
        return self.repositorio.buscar_usuario(nome)