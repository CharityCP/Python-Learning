from rich.console import Console
console = Console(highlight=False)

colors = {
    "red": (255, 0, 0),
    "green": (0, 255, 0),
    "blue": (0, 0, 255),
    "yellow": (255, 255, 0),
    "orange": (255, 165, 0),
    "purple": (128, 0, 128),
    "teal": (0, 128, 128),
    "coral": (255, 127, 80)
}

def show(name, color) :
    """Displays color name and RGB value in corresponding color in terminal"""
    r, g, b = color
    rgb_style = (f"rgb({r},{g},{b})")
    console.print(f"{name} {color}", style=rgb_style)
