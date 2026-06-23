import unittest


class Aluno:
    def __init__(self, nome: str):
        self.nome = nome
        self.__notas: list[float] = []

    def adicionar_nota(self, nota: float):
        if not (0.0 <= nota <= 10.0):
            raise ValueError(f"Nota inválida: {nota}. Deve estar entre 0 e 10.")
        self.__notas.append(nota)

    def media(self) -> float:
        if not self.__notas:
            raise ValueError("Nenhuma nota registrada para calcular a média.")
        return sum(self.__notas) / len(self.__notas)

    def situacao(self) -> str:
        m = self.media()
        if m >= 7.0:
            return "Aprovado"
        elif m >= 5.0:
            return "Recuperação"
        else:
            return "Reprovado"

    def __repr__(self):
        return f"Aluno('{self.nome}')"


class TestAluno(unittest.TestCase):
    def setUp(self):
        self.aluno = Aluno("Carlos")

    def test_media_sem_notas_levanta_erro(self):
        with self.assertRaises(ValueError):
            self.aluno.media()

    def test_media_com_notas(self):
        self.aluno.adicionar_nota(8.0)
        self.aluno.adicionar_nota(6.0)
        self.assertEqual(self.aluno.media(), 7.0)

    def test_nota_invalida(self):
        with self.assertRaises(ValueError):
            self.aluno.adicionar_nota(11.0)

    def test_situacao_aprovado(self):
        self.aluno.adicionar_nota(9.0)
        self.assertEqual(self.aluno.situacao(), "Aprovado")

    def test_situacao_recuperacao(self):
        self.aluno.adicionar_nota(6.0)
        self.assertEqual(self.aluno.situacao(), "Recuperação")

    def test_situacao_reprovado(self):
        self.aluno.adicionar_nota(3.0)
        self.assertEqual(self.aluno.situacao(), "Reprovado")


if __name__ == "__main__":
    aluno = Aluno("Carlos")
    aluno.adicionar_nota(8.0)
    aluno.adicionar_nota(6.5)
    aluno.adicionar_nota(9.0)
    print(f"Média: {aluno.media():.2f} — {aluno.situacao()}")

    print("\nRodando testes TDD...")
    unittest.main(verbosity=2)