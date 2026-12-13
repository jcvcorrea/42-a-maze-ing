from random import seed
from time import sleep
from maze_colors import Theme, get_theme


class MazeConfig:
    def __init__(self) -> None:
        self.width: int | None = None
        self.height: int | None = None
        self.entry: tuple[int, int] | None = None
        self.exit: tuple[int, int] | None = None
        self.output_file: str | None = None
        self.perfect: bool | None = None
        self.seed: int | None = None
        self.animation: bool | None = None
        self.theme: Theme = Theme.DEFAULT

    def parse(self, lines: list[str]) -> bool:
        for line in lines:
            if not line or line[0] == '\n' or line[0] == '#':
                continue
            if line[-1] == '\n':
                line = line[:-1]
            if not (line.find("=") > 0 and not line[-1] == "="):
                print("Ausência de chave ou valor em uma das "
                      "linhas no arquivo de configuração")
                return False
            key = line[:line.find("=")].strip().lower()
            value = line[line.find("=") + 1:].strip().lower()
            if len(key) <= 0 or len(value) <= 0:
                print("Chave ou valor vazio no arquivo de configuração")
                return False
            self.insert_key_value(key, value)
        return self.all_valid()

    def insert_key_value(self, key: str, value: str) -> None:
        try:
            if key == "width":
                self.width = int(value)
            elif key == "height":
                self.height = int(value)
            elif key == "entry":
                self.entry = (
                        int(value[:value.find(",")]),
                        int(value[value.find(",") + 1:]))
            elif key == "exit":
                self.exit = (
                        int(value[:value.find(",")]),
                        int(value[value.find(",") + 1:]))
            elif key == "output_file":
                self.output_file = value
            elif key == "perfect":
                if value == "true":
                    self.perfect = bool(1)
                elif value == "false":
                    self.perfect = bool(0)
            elif key == "seed":
                self.seed = int(value)
            elif key == "animation":
                if value == "true":
                    self.animation = True
                elif value == "false":
                    self.animation = False
                else:
                    raise ValueError("Valor de Animation inválido. "
                                     "Voltando para o default. "
                                     "Animation False.")
            elif key == "theme":
                self.theme = get_theme(value)
        except ValueError as e:
            print(e)
            sleep(1.2)

    def all_valid(self) -> bool:
        valid = True
        if self.width is None:
            print("Faltando width válido")
            valid = False
        if self.height is None:
            print("Faltando height válido")
            valid = False
        if self.entry is None:
            print("Faltando entry válido")
            valid = False
        if self.exit is None:
            print("Faltando exit válido")
            valid = False
        if self.output_file is None:
            print("Faltando output_file válido")
            valid = False
        if self.perfect is None:
            print("Faltando perfect válido")
            valid = False
        return valid

    def validate(self) -> bool:
        if (
                self.width is None or
                self.height is None or
                self.entry is None or
                self.exit is None or
                self.output_file is None):
            return False
        valid = True
        if (
                not 0 <= self.entry[0] < self.width or
                not 0 <= self.entry[1] < self.height):
            print("Erro de Configuração - Entrada impossível")
            valid = False
        if (not self.width >= 3 or not self.height >= 3):
            print("Erro de Configuração - Maze menor que mínimo 3x3")
            valid = False
        if (
                not 0 <= self.exit[0] < self.width or
                not 0 <= self.exit[1] < self.height):
            print("Erro de Configuração - Saída impossível")
            valid = False
        if self.entry == self.exit:
            print("Erro de Configuração - Entrada e Saída iguais")
            valid = False
        if self.output_file == "a_maze_ing.py":
            print("Erro de Configuração - Nome de Output File inválido")
            valid = False

        if self.seed is not None:
            seed(self.seed)
        return valid

    def print_config(self) -> None:
        config_dict = vars(self)
        for key, value in config_dict.items():
            print(f"{key}: {value} | Tipo: {type(value)}")
