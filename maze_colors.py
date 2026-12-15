from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from maze_config import MazeConfig

from enum import Enum


class Color():
    """Define ANSI escape codes for terminal colors and text styles."""
    BACKGROUND = "\033[48;2;107;039;055m"

    WINE = "\033[38;2;107;039;055m"
    WINE_BG = "\033[48;2;107;039;055m"
    RED = "\033[38;2;255;000;000m"
    GREEN = "\033[38;2;000;255;000m"
    LIGHT_GREEN = "\033[38;2;179;222;193m"
    DARK_GREEN = "\033[38;2;068;156;062m"
    BLUE = "\033[38;2;144;213;255m"
    YELLOW = "\033[38;2;248;244;166m"
    WHITE = "\033[38;2;255;255;255m"
    ORANGE = "\033[38;2;224;142;045m"
    ORANGE_BG = "\033[48;2;224;142;045m"
    PURPLE = "\033[38;2;180;020;194m"

    SPRING_BLUE = "\033[38;2;127;180;202m"
    SUMI_INK_BG = "\033[48;2;031;031;040m"
    SPRING_GREEN = "\033[38;2;152;187;108m"
    SAKURA_PINK = "\033[38;2;226;109;127m"
    FUWA = "\033[38;2;220;215;186m"

    MIDNIGHT_NAVY_BG = "\033[48;2;026;027;046m"
    PERIWINKLE_BLUE = "\033[38;2;122;162;247m"
    YOUNG_GREEN = "\033[38;2;158;206;106m"
    CORAL_PINK = "\033[38;2;247;118;142m"
    WISTERIA_PURPLE = "\033[38;2;187;154;247m"

    DEEP_VIOLET_BG = "\033[48;2;038;020;058m"
    HOT_PINK = "\033[38;2;255;105;180m"
    NEON_TURQUOISE = "\033[38;2;000;245;212m"
    ELECTRIC_YELLOW = "\033[38;2;255;220;090m"
    PALE_LAVENDER = "\033[38;2;190;170;230m"

    CHARCOAL_PURPLE_BG = "\033[48;2;040;042;054m"
    PALE_CYAN = "\033[38;2;139;233;253m"
    NEON_GREEN = "\033[38;2;080;250;123m"
    BRIGHT_PINK = "\033[38;2;255;121;198m"
    GHOST_WHITE = "\033[38;2;248;248;242m"

    FOREST_CHARCOAL_BG = "\033[48;2;039;046;051m"
    MUTED_GOLD = "\033[38;2;219;188;127m"
    SAGE_GREEN = "\033[38;2;167;192;128m"
    MUTED_CORAL = "\033[38;2;230;126;128m"
    WARM_BEIGE = "\033[38;2;211;198;170m"

    GRUVBOX_BLACK_BG = "\033[48;2;040;040;040m"
    GRUVBOX_ORANGE = "\033[38;2;254;128;025m"
    GRUVBOX_GREEN = "\033[38;2;184;187;038m"
    GRUVBOX_RED = "\033[38;2;251;073;052m"
    GRUVBOX_CREAM = "\033[38;2;235;219;178m"

    BOLD = "\033[1m"
    RESET = "\033[0m"


class Theme(Enum):
    """Define predefined color themes for maze visualization."""
    DEFAULT = {
        "wall_chars": Color.ORANGE,
        "background": Color.WINE_BG,
        "snake_body": Color.GREEN,
        "snake_head": Color.RED,
        "hexa_chars": Color.ORANGE,
    },
    KANAGAWA = {
        "wall_chars": Color.SPRING_BLUE,
        "background": Color.SUMI_INK_BG,
        "snake_body": Color.SPRING_GREEN,
        "snake_head": Color.SAKURA_PINK,
        "hexa_chars": Color.FUWA,
    },
    TOKYO_NIGHT = {
        "wall_chars": Color.PERIWINKLE_BLUE,
        "background": Color.MIDNIGHT_NAVY_BG,
        "snake_body": Color.YOUNG_GREEN,
        "snake_head": Color.CORAL_PINK,
        "hexa_chars": Color.WISTERIA_PURPLE,
    },
    SYNTHWAVE = {
        "wall_chars": Color.HOT_PINK,
        "background": Color.DEEP_VIOLET_BG,
        "snake_body": Color.NEON_TURQUOISE,
        "snake_head": Color.ELECTRIC_YELLOW,
        "hexa_chars": Color.PALE_LAVENDER,
    },
    DRACULA = {
        "wall_chars": Color.PALE_CYAN,
        "background": Color.CHARCOAL_PURPLE_BG,
        "snake_body": Color.NEON_GREEN,
        "snake_head": Color.BRIGHT_PINK,
        "hexa_chars": Color.GHOST_WHITE,
    },
    EVERFOREST = {
        "wall_chars": Color.MUTED_GOLD,
        "background": Color.FOREST_CHARCOAL_BG,
        "snake_body": Color.SAGE_GREEN,
        "snake_head": Color.MUTED_CORAL,
        "hexa_chars": Color.WARM_BEIGE,
    },
    GRUVBOX = {
        "wall_chars": Color.GRUVBOX_ORANGE,
        "background": Color.GRUVBOX_BLACK_BG,
        "snake_body": Color.GRUVBOX_GREEN,
        "snake_head": Color.GRUVBOX_RED,
        "hexa_chars": Color.GRUVBOX_CREAM,
    },


themes = list(Theme.__members__.keys())


def get_theme(theme: str) -> Theme:
    """Retrieve a theme by its name.

    Args:
        theme: Theme name, case-insensitive.

    Returns:
        The corresponding theme, or the default theme if not found.
    """
    theme = theme.upper()
    if theme in themes:
        return Theme[theme]
    else:
        return Theme.DEFAULT


def get_colors(theme: Theme) -> dict[str, str]:
    """Retrieve the color settings of a selected theme.

    Args:
        theme: Selected color theme.

    Returns:
        A dictionary mapping visual elements to ANSI color codes.
    """
    return theme.value[0]


def themes_menu(config: MazeConfig) -> None:
    """Display available themes and update the selected theme.

    Args:
        config: Application configuration to modify.
    """
    print("=== Themes ===")
    for i, theme in enumerate(themes):
        print(f"{i + 1}: {str(theme).capitalize()}")
    while True:
        choice = input("Select a theme: ")
        try:
            int(choice)
        except ValueError:
            print("Invalid. Not a number.")
            continue
        index = int(choice) - 1
        if index < 0 or index >= len(themes):
            print("Invalid choice.")
        else:
            break
    config.theme = Theme[themes[index]]
