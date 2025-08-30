from typing import List, Optional


class Pessoa:
    def __init__(self, nome: str, idade: int):
        self.nome = nome
        self.idade = idade

    def __str__(self):
        return f"Nome: {self.nome}, Idade: {self.idade}"


class PessoaRepository:
    def __init__(self):
        self._pessoas: List[Pessoa] = []

    def adicionar(self, pessoa: Pessoa):
        self._pessoas.append(pessoa)

    def listar(self) -> List[Pessoa]:
        return self._pessoas

    def buscar_por_nome(self, nome: str) -> Optional[Pessoa]:
        for pessoa in self._pessoas:
            if pessoa.nome == nome:
                return pessoa
        return None

    def atualizar(self, nome: str, novo_nome: str, nova_idade: int) -> bool:
        pessoa = self.buscar_por_nome(nome)
        if pessoa:
            pessoa.nome = novo_nome
            pessoa.idade = nova_idade
            return True
        return False

    def remover(self, nome: str) -> bool:
        pessoa = self.buscar_por_nome(nome)
        if pessoa:
            self._pessoas.remove(pessoa)
            return True
        return False


class PessoaService:
    def __init__(self, repo: PessoaRepository):
        self.repo = repo

    def criar_pessoa(self, nome: str, idade: int):
        if self.repo.buscar_por_nome(nome):
            print("Pessoa já cadastrada.")
            return
        pessoa = Pessoa(nome, idade)
        self.repo.adicionar(pessoa)
        print("Pessoa cadastrada com sucesso.")

    def listar_pessoas(self):
        pessoas = self.repo.listar()
        if not pessoas:
            print("Nenhuma pessoa cadastrada.")
        for pessoa in pessoas:
            print(pessoa)

    def atualizar_pessoa(self, nome: str, novo_nome: str, nova_idade: int):
        if self.repo.atualizar(nome, novo_nome, nova_idade):
            print("Pessoa atualizada com sucesso.")
        else:
            print("Pessoa não encontrada.")

    def remover_pessoa(self, nome: str):
        if self.repo.remover(nome):
            print("Pessoa removida com sucesso.")
        else:
            print("Pessoa não encontrada.")


def menu():
    print("\n--- CRUD de Pessoa ---")
    print("1. Cadastrar pessoa")
    print("2. Listar pessoas")
    print("3. Atualizar pessoa")
    print("4. Remover pessoa")
    print("5. Sair")


def main():
    repo = PessoaRepository()
    service = PessoaService(repo)

    while True:
        menu()
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            nome = input("Nome: ")
            try:
                idade = int(input("Idade: "))
            except ValueError:
                print("Idade inválida.")
                continue
            service.criar_pessoa(nome, idade)
        elif opcao == "2":
            service.listar_pessoas()
        elif opcao == "3":
            nome = input("Nome da pessoa a atualizar: ")
            novo_nome = input("Novo nome: ")
            try:
                nova_idade = int(input("Nova idade: "))
            except ValueError:
                print("Idade inválida.")
                continue
            service.atualizar_pessoa(nome, novo_nome, nova_idade)
        elif opcao == "4":
            nome = input("Nome da pessoa a remover: ")
            service.remover_pessoa(nome)
        elif opcao == "5":
            print("Saindo...")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
