import colorsys
from rich.console import Console
console = Console(highlight=False)
#Monochromatic Color Harmony
royal_blue = [65, 105, 225]
def show(name,color) :
    """Displays colors name and RGB values in it's actual color"""
    r, g, b = color
    rgb_style = (f"rgb({r},{g},{b})")
    console.print(f"{name} {color}", style=rgb_style)

def shade(color, divisor) :
    """generate multiple RGB shades with one function"""
    harmony = []
    for channel in color :
        harmony_channel = channel // divisor
        harmony.append(harmony_channel)
    return harmony
show("Royal Blue", royal_blue)
divisors = [2, 3, 4, 5]
for numbers in divisors :
    show("Royal Blue", shade(royal_blue, numbers) )

def tint(color,divisor) :
    """Generate multiple RGB tints moving towards white"""
    tinted = []
    for channel in color :
        tint_channel = (255-channel) // divisor + channel
        tinted.append(tint_channel)
    return tinted
for numbers in divisors :
    show("Royal Blue", tint(royal_blue, numbers))

#Analogous Color-Harmony
def normalize(color) :
    """Change numerical scale while preserving the color proportions"""
    normalized = []
    for channel in color :
        normalize_channel = channel / 255
        normalized.append(normalize_channel)
    return normalized
print(normalize(royal_blue))
r,g,b = normalize(royal_blue)
hue, lightness, saturation = colorsys.rgb_to_hls(r, g, b)
print(hue, lightness, saturation)
hue_offsets = [-30, -15, 0, 15, 30]
for offsets in hue_offsets :
    offsets_channel = offsets / 360 + hue 
    r, g, b = colorsys.hls_to_rgb(offsets_channel, lightness, saturation)
    analogous_color = [round(r * 255), round(g * 255), round(b * 255)]
    show("Analogous Royal Blue", analogous_color)