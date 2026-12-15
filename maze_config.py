from maze_colors import Theme, get_theme


class MazeConfig:
    """Manage the application configuration and validate its parameters."""
    def __init__(self) -> None:
        """Initialize configuration attributes with default values."""
        self.width: int | None = None
        self.height: int | None = None
        self.entry: tuple[int, int] | None = None
        self.exit: tuple[int, int] | None = None
        self.output_file: str | None = None
        self.perfect: bool | None = None
        self.seed: int | None = None
        self.theme: Theme = Theme.DEFAULT

    def parse(self, lines: list[str]) -> bool:
        """Parse configuration lines in KEY=VALUE format.

        Args:
            lines: Lines read from the configuration file.

        Returns:
            True if parsing succeeds and all mandatory parameters
            are present, otherwise False.
        """
        for line in lines:
            if not line or line[0] == '\n' or line[0] == '#':
                continue
            if line[-1] == '\n':
                line = line[:-1]
            if not (line.find("=") > 0 and not line[-1] == "="):
                print("Error: Missing key or value in the configuration file.")
                return False
            key = line[:line.find("=")].strip().lower()
            value = line[line.find("=") + 1:].strip().lower()
            if len(key) <= 0 or len(value) <= 0:
                print("Error: Empty key or value in the configuration file.")
                return False
            self.insert_key_value(key, value)
        return self.all_valid()

    def insert_key_value(self, key: str, value: str) -> None:
        """Convert and assign a configuration key-value pair.

        Args:
            key: Configuration parameter name.
            value: Configuration parameter value as a string.

        Invalid conversions are handled by displaying an error message.
        """
        try:
            if key == "width":
                self.width = int(value)
            elif key == "height":
                self.height = int(value)
            elif key == "entry":
                if value.count(",") != 1:
                    raise ValueError("Invalid coordinate format.")
                self.entry = (
                        int(value[:value.find(",")]),
                        int(value[value.find(",") + 1:]))
            elif key == "exit":
                if value.count(",") != 1:
                    raise ValueError("Invalid coordinate format.")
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
            elif key == "theme":
                self.theme = get_theme(value)
        except ValueError as e:
            print(e)

    def all_valid(self) -> bool:
        """Check whether all mandatory configuration attributes are set.

        Returns:
            True if all mandatory attributes are present, otherwise False.
        """
        valid = True
        if self.width is None:
            print("Error: Missing or invalid WIDTH.")
            valid = False
        if self.height is None:
            print("Error: Missing or invalid HEIGHT.")
            valid = False
        if self.entry is None:
            print("Error: Missing or invalid ENTRY.")
            valid = False
        if self.exit is None:
            print("Error: Missing or invalid EXIT.")
            valid = False
        if self.output_file is None:
            print("Error: Missing or invalid OUTPUT_FILE.")
            valid = False
        if self.perfect is None:
            print("Error: Missing or invalid PERFECT.")
            valid = False
        return valid

    def validate(self) -> bool:
        """Validate maze dimensions, coordinates and output filename.

        Returns:
            True if the configuration satisfies the checked constraints,
            otherwise False.
        """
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
            print("Error: ENTRY is out of bounds.")
            valid = False
        if (not self.width >= 3 or not self.height >= 3):
            print("Error: Minimum maze size is 3x3.")
            valid = False
        if (
                not 0 <= self.exit[0] < self.width or
                not 0 <= self.exit[1] < self.height):
            print("Error: EXIT is out of bounds.")
            valid = False
        if self.entry == self.exit:
            print("Error: ENTRY and EXIT must be different.")
            valid = False
        if self.output_file == "a_maze_ing.py":
            print("Error: Invalid OUTPUT_FILE name.")
            valid = False
        return valid

    def print_config(self) -> None:
        """Display configuration attributes, values and their types."""
        config_dict = vars(self)
        for key, value in config_dict.items():
            print(f"{key}: {value} | Type: {type(value)}")
