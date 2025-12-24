import math
def sum(x):
    area=math.pi*x*x
    circum=2*math.pi*x
    return area,circum

a,c=sum(2)
print("area",round(a,2),"circum",round(c,2))