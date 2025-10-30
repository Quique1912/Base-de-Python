import math


def area_circulo(r):
    area = math.pi*(r)**2
    return area

def volumen_cilindro(r,h):
    volumen = area_circulo(r)*h
    return volumen

print(area_circulo(12))
print(volumen_cilindro(12, 19))