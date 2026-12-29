from enum import Enum

class Color(Enum):
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"

class Style(Enum):
    BOLD = "\033[1m"

RESET = "\033[0m"

def style_text(text: str, *args, color: Color = None, style: Style = None):
    return color.value + text + RESET