from professor import Professor
from aluno import Aluno
from disciplina import Disciplina


class SistemaAcademico:
    def __init__(self):
        # Repositórios centrais do sistema
        self.professores = {}  # chave: registro
        self.alunos = {}       # chave: matrícula
        self.disciplinas = {}  # chave: código

    # ─── CADASTROS ───────────────────────────────────────────

    def cadastrar_professor(self, professor):
        if professor.registro in self.professores:
            print(f"Professor {professor.nome} já cadastrado.")
            return
        self.professores[professor.registro] = professor
        print(f"Professor {professor.nome} cadastrado com sucesso.")

    def cadastrar_aluno(self, aluno):
        if aluno.matricula in self.alunos:
            print(f"Aluno {aluno.nome} já cadastrado.")
            return
        self.alunos[aluno.matricula] = aluno
        print(f"Aluno {aluno.nome} cadastrado com sucesso.")

    def cadastrar_disciplina(self, disciplina):
        if disciplina.codigo in self.disciplinas:
            print(f"Disciplina {disciplina.nome} já cadastrada.")
            return
        self.disciplinas[disciplina.codigo] = disciplina
        print(f"Disciplina {disciplina.nome} cadastrada com sucesso.")

    # ─── MATRÍCULA ───────────────────────────────────────────

    def matricular_aluno_em_disciplina(self, matricula, codigo):
        # Valida se aluno existe
        aluno = self.alunos.get(matricula)
        if not aluno:
            print(f"Aluno com matrícula {matricula} não encontrado.")
            return

        # Valida se disciplina existe
        disciplina = self.disciplinas.get(codigo)
        if not disciplina:
            print(f"Disciplina com código {codigo} não encontrada.")
            return

        # Delega a lógica de matrícula para a Disciplina
        disciplina.matricular_aluno(aluno)
        print(f"Aluno {aluno.nome} matriculado em {disciplina.nome}.")

    # ─── LISTAGENS ───────────────────────────────────────────

    def listar_professores(self):
        print("\n=== PROFESSORES ===")
        if not self.professores:
            print("Nenhum professor cadastrado.")
            return
        for professor in self.professores.values():
            print(professor)

    def listar_alunos(self):
        print("\n=== ALUNOS ===")
        if not self.alunos:
            print("Nenhum aluno cadastrado.")
            return
        for aluno in self.alunos.values():
            print(aluno)

    def listar_disciplinas(self):
        print("\n=== DISCIPLINAS ===")
        if not self.disciplinas:
            print("Nenhuma disciplina cadastrada.")
            return
        for disciplina in self.disciplinas.values():
            print(disciplina)
            print(f"  Alunos: {disciplina.listar_alunos()}")