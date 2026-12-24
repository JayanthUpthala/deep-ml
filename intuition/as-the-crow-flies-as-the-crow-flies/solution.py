import math
def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    total = 0
    for x, y in zip(a,b):
        total += (x-y)**2
    return math.sqrt(total)
    
