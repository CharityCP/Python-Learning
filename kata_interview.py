colors = {
    "red" : (255, 0, 0),
    "green" : (0, 255, 0),
    "blue" : (0, 0, 255),
    "yellow" : (255, 255, 0),
    "orange" : (255, 165, 0),
    "teal" : (0, 128, 128),
}

def high_green(color_dict) :
    """return colors that has a green value of at least 128"""
    names = []
    for name, color in color_dict.items() :
        if color[1] >=128 :
            names.append(name)
    return names
print(high_green(colors))
assert high_green(colors) == ['green', 'yellow', 'orange', 'teal']
print("test passed")