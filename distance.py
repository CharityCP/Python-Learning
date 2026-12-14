import math
from palette import colors 
def distance_2d(p, q) :
    """Return the straight-line distance between two 2D point"""
    dx = q[0]-p[0]
    dy = q[1]-p[1]
    return math.sqrt(dx**2 + dy**2)
print (distance_2d((0,0), (3,4)))

def distance_3d(p, q) :
    """Return the straight-line distance between two 3D points"""
    dx = q[0]-p[0]
    dy = q[1]-p[1]
    dz = q[2]-p[2]
    return math.sqrt(dx**2 + dy**2+ dz**2)
print (distance_3d((0,0,0), (2, 3, 6)))
print (distance_3d(colors["red"], colors["orange"]))
print (distance_3d(colors["blue"], colors["orange"]))
print (distance_3d(colors["red"], colors["blue"]))

red = colors["red"]
for name, color in colors.items() :
    d = distance_3d(red, color)
    print(f"{name};{ d:.1f}")

def distances_from(target, color_dict) :
    """Return the distance from a target color to every color in the dictionary"""
    distances = []
    for name, color in color_dict.items() :
        d = distance_3d(target, color)
        distances.append(round(d, 1))
    return distances
print(distances_from(red, colors))

def within(target, color_dict, limit) :
    """Return the names of colors within the specified distance of the target"""
    names = []
    for name, color in color_dict.items() :
            d = distance_3d(target, color)
            if d <= limit :
                names.append(name)
    return names
print(within(red, colors, 200))
print(within(colors["blue"], colors, 200))

def first_high_red(color_dict):
    """Return the name of the first color whose red channel is above 200, or None."""
    for name, color in color_dict.items():
        if color[0] > 200:
            return name
    return None


print(first_high_red(colors))

def first_within(target, color_dict, limit) :
    """Return the names of the first color within the specified distance, or none"""
    for name, color in color_dict.items() :
        d = distance_3d(target, color)
        if d <= limit :
            return name
    return None
print (first_within(colors["teal"], colors, 200))
print (first_within((128, 128, 128), colors, 100))