from professor import Professor
from aluno import Aluno
from disciplina import Disciplina
from sistemaacademico import SistemaAcademico


def main():
    sistema = SistemaAcademico()

    prof = Professor(          # ✅ renomeado para não conflitar
        nome="Mariana Souza",
        cpf="111.222.333-44",
        registro="PROF001",
        area="Programacao",
    )

    aluno_1 = Aluno(
        nome="Felipe Santos",
        cpf="555.666.777-88",
        matricula="2026001",
        curso="Sistemas de Informacao",
    )
    aluno_2 = Aluno(
        nome="Ana Lima",
        cpf="999.888.777-66",
        matricula="2026002",
        curso="Ciencia da Computacao",
    )

    disc = Disciplina(         # ✅ renomeado para não conflitar
        nome="Programacao Orientada a Objetos",
        codigo="POO101",
        carga_horaria=80,
        professor=prof,
    )

    sistema.cadastrar_professor(prof)
    sistema.cadastrar_aluno(aluno_1)
    sistema.cadastrar_aluno(aluno_2)
    sistema.cadastrar_disciplina(disc)

    sistema.matricular_aluno_em_disciplina("2026001", "POO101")
    sistema.matricular_aluno_em_disciplina("2026002", "POO101")

    sistema.listar_professores()
    sistema.listar_alunos()
    sistema.listar_disciplinas()


if __name__ == "__main__":
    main()