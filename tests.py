def clamp(n) :
    """Return n kept between 0 and 255"""
    if n < 0 :
        return 0
    elif n > 255 :
        return 255
    else:
        return n

def invert(color):
    """Return the opposite color: each channel taken away from 255."""
    inverted = []
    for channel in color:
        inverted.append(255 - channel)
    return inverted

def dim(color) :
    """Dims any RGB color without repeating logic"""
    dimmed = []
    for channel in color :
        dimmed_channel = channel // 2
        dimmed.append(dimmed_channel)
    return dimmed

def darken(color, amount):
    """Return the color with amount taken from every channel."""
    darkened = []
    for channel in color :
        darkened_channel = channel - amount
        darkened.append(darkened_channel)
    return darkened



assert clamp(300) == 255
assert clamp(-10) == 0
assert clamp(128) == 128
assert invert([255, 127, 80]) == [0, 128, 175]
assert dim([255, 165, 0]) == [127, 82, 0]
assert dim([128, 128, 128]) == [64, 64, 64]
assert dim([0, 128, 128]) == [0, 64, 64]
assert darken ([255, 255, 255], 55) == [200,200,200]
assert darken ([200, 100, 50], 50) == [150,50,0]
print("All tests passed")