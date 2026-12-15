class _GeneratorConfig:
    """Store and validate internal maze generation parameters."""
    def __init__(
            self,
            width: int,
            height: int,
            entry: tuple[int, int],
            exit: tuple[int, int],
            perfect: bool,
            seed: int | None = None,
    ) -> None:
        """Initialize the internal generator configuration.

        Args:
            width: Maze width in cells.
            height: Maze height in cells.
            entry: Entrance coordinates (x, y).
            exit: Exit coordinates (x, y).
            perfect: Whether to generate a perfect maze.
            seed: Optional seed for reproducible generation.
        """
        self.width: int = width
        self.height: int = height
        self.entry: tuple[int, int] = entry
        self.exit: tuple[int, int] = exit
        self.perfect: bool = perfect
        self.seed: int | None = seed

    def validate(self) -> None:
        """Validate parameter types and maze constraints.

        Raises:
            TypeError: If a parameter has an invalid type.
            ValueError: If dimensions or coordinates are invalid.
        """
        if type(self.width) is not int:
            raise TypeError("WIDTH must be an integer.")
        if type(self.height) is not int:
            raise TypeError("HEIGHT must be an integer.")
        if (
                not isinstance(self.entry, tuple) or
                len(self.entry) != 2 or
                any(type(v) is not int for v in self.entry)):
            raise TypeError("ENTRY must be a tuple of two integers.")
        if (
                not isinstance(self.exit, tuple) or
                len(self.exit) != 2 or
                any(type(v) is not int for v in self.exit)):
            raise TypeError("EXIT must be a tuple of two integers.")
        if not isinstance(self.perfect, bool):
            raise TypeError("PERFECT must be a boolean.")
        if self.seed is not None and type(self.seed) is not int:
            raise TypeError("SEED must be an integer or None.")
        if (not self.width >= 3 or not self.height >= 3):
            raise ValueError("Error: Minimum maze size is 3x3.")
        if (
                not 0 <= self.entry[0] < self.width or
                not 0 <= self.entry[1] < self.height):
            raise ValueError("Error: ENTRY is out of bounds.")
        if (
                not 0 <= self.exit[0] < self.width or
                not 0 <= self.exit[1] < self.height):
            raise ValueError("Error: EXIT is out of bounds.")
        if self.entry == self.exit:
            raise ValueError("Error: ENTRY and EXIT must be different.")
