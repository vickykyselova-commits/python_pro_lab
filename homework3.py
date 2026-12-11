class ProgrammingLanguage:
    def __init__(self):
        super().__init__()
        self.name = "Python"

    def print_greeting(self):
        print("привіт, це", self.name)


class Java(ProgrammingLanguage):
    def __init__(self):
        super().__init__()
        self.name = "Java"


class Cpp(ProgrammingLanguage):
    def __init__(self):
        super().__init__()
        self.name = "C++"


python = ProgrammingLanguage()
java = Java()
cpp = Cpp()

python.print_greeting()
java.print_greeting()
cpp.print_greeting()
