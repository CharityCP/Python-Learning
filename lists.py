from rich.console import Console
console = Console(highlight=False)
# Tuples and immutability
orange = (255, 165, 0)

print (orange)
print(orange[0])
print(orange[1])
print(len(orange))
for channel in orange:
    print(channel)

def brightness(color):
    """Calculate the color sum"""
    total = 0

    for channel in color:
        total = total + channel
    return (total)   
print(brightness(orange))
print(sum(orange))
console.print("orange", style="rgb(255,165,0)")
console.print("teal", style="rgb(0,128,128)")
teal = [0,128,128]
def show(name,color) :
    """Displays colors name and RGB values in it's actual color"""
    r, g, b = color
    rgb_style = (f"rgb({r},{g},{b})")
    console.print(f"{name} {color}", style=rgb_style)
show("orange", orange)
show("teal", teal)

# Map pattern
dimmed = []
for channel in orange :
    dimmed_channel =  channel // 2
    print(dimmed_channel)
    dimmed.append(dimmed_channel)
print(dimmed)

def dim(color) :
    """Dims any RGB color without repeating logic"""
    dimmed = []
    for channel in color :
        dimmed_channel = channel // 2
        dimmed.append(dimmed_channel)
    return dimmed
show("dim orange", dim(orange))
show("dim teal", dim(teal))

def lighten(color) :
    """Lightens and RGB color without repeating logic"""
    lightened = []
    for channel in color :
        lightened_channel = channel + (255 - channel) // 2
        lightened.append(lightened_channel)
    return lightened
show("lighten orange" , lighten(orange))
show("lighten teal" , lighten(teal))

def invert(color) :
    """inverts RGB colors to its opposite"""
    inverted = []
    for channel in color :
        inverted_channel = 255 - channel
        inverted.append(inverted_channel)
    return inverted
show("inverted orange" , invert(orange))
show("inverted teal" , invert(teal))

# AI translation - list comprehension
from_ai = [255 - channel for channel in orange]
print(invert(orange) == from_ai)

#Custom color transformation - Deep shade
def deep_shade(color) :
    """Turns light RGB blues into deeper versions"""
    shaded = []
    for channel in color :
        shaded_channel = channel // 3
        shaded.append(shaded_channel)
    return shaded
powder_blue = [176, 224, 230]
light_sky_blue = [135, 206, 250]
pale_blue = [171, 205, 239]
show("shaded Powder Blue" , deep_shade(powder_blue))
show("shaded Light Sky Blue" , deep_shade(light_sky_blue))
show("shaded Paler Blue" , deep_shade(pale_blue))
show("shaded Orange" , deep_shade(orange))
show("shaded Teal" , deep_shade(teal))


