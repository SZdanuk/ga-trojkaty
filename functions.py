import random
from PIL import Image, ImageDraw


def losowy_trojkat():
    x1 = random.randint(0, 99)
    y1 = random.randint(0, 99)
    x2 = random.randint(0, 99)
    y2 = random.randint(0, 99)
    x3 = random.randint(0, 99)
    y3 = random.randint(0, 99)
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    a = random.randint(0, 255)
    return [(x1, y1), (x2, y2), (x3, y3)], (r, g, b, a)

def losowy_osobnik():
    osobnik = []
    for i in range(50):
        osobnik.append(losowy_trojkat())
    return osobnik

def narysuj(osobnik):
    img = Image.new("RGB", (100, 100), (0, 0, 0))
    draw = ImageDraw.Draw(img, "RGBA")
        
    for punkty, kolor in osobnik:
        draw.polygon(punkty, fill=kolor)
        
    return img