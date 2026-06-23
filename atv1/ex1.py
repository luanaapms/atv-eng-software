class Livro:
    def __init__(self, titulo):
        self.titulo = titulo
        self.disponivel = True

    def __repr__(self):
        status = "disponível" if self.disponivel else "emprestado"
        return f"Livro('{self.titulo}', {status})"

class Usuario:
    def __init__(self, nome):
        self.nome = nome
        self.emprestimos = []

    def __repr__(self):
        return f"Usuario('{self.nome}', {len(self.emprestimos)} empréstimo(s))"

class Emprestimo:
    def __init__(self, usuario, livro):
        self.usuario = usuario
        self.livro = livro
        self.livro.disponivel = False
        self.usuario.emprestimos.append(self)

    def devolver(self):
        self.livro.disponivel = True
        self.usuario.emprestimos.remove(self)


if __name__ == "__main__":
    livro1 = Livro("Engenharia de Software")
    usuario1 = Usuario("Ana")
    print(livro1)        # Livro('Engenharia de Software', disponível)
    emprestimo1 = Emprestimo(usuario1, livro1)
    print(livro1)        # Livro('Engenharia de Software', emprestado)
    print(usuario1)      # Usuario('Ana', 1 empréstimo(s))
    emprestimo1.devolver()
    print(livro1)        # Livro('Engenharia de Software', disponível)
    print(usuario1)      # Usuario('Ana', 0 empréstimo(s))