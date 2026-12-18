from palette import colors , show
from plots import plot_colors
colors["gold"] = (255,215, 0)
colors["navy"] = (0, 0, 128)

print(colors["orange"])
print(colors["orange"][1])
print(colors["teal"])
print(colors["teal"])
print(len(colors))

for name in colors :
    """print onl names and RGB values"""
    print(name)
for name, color in colors.items() :
    show(name, color)
def high_red(color_dict) :
    """"Return the names of colors whose red channel is greater than 200"""
    names = []
    for name, color in color_dict.items() :
        if color[0] > 200 :
            names.append(name)
    return names
print(high_red(colors))

def high_green(color_dict) :
    """"Return the names of colors whose green channel is greater than 200"""
    names = []
    for name, color in color_dict.items() :
        if color[1] >= 128 :
            names.append(name)
    return names
print(high_green(colors))

def dark_colors(color_dict) :
    """"Return the names of colors whose combined RGB channel totals less than 300"""
    names = []
    for name, color in color_dict.items() :
        if sum(color)  < 300 :
            names.append(name)
    return names
print(dark_colors(colors))

def high_red_short(color_dict) :
    """"Return the names of colors whose red channel is greater than 200"""
    return [name for name, color in color_dict.items()  
        if color[0] > 200]
print(high_red(colors) == high_red_short(colors))

def high_green_short(color_dict) :
    """Return the names of colors whose green channel is at least 128"""
    return [name for name, color in color_dict.items() 
        if color[1] >= 128 ] 
print(high_green(colors) == high_green_short(colors))
plot_colors(colors, "colors3d.png")

print(f"High red keeps {len(high_red(colors))} colors.")
print(f"High green keeps {len(high_green(colors))} colors.")
print(f"Dark colors keeps {len(dark_colors(colors))} colors.")
