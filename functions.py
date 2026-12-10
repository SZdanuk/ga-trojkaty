import random                      # losowanie liczb
from PIL import Image, ImageDraw   # tworzenie obrazków i rysowanie po nich
import numpy as np                 # szybkie obliczenia na tablicach liczb


def losowy_trojkat():
    """Tworzy jeden losowy trójkąt, czyli jeden „gen”.

    Zwraca parę: (lista 3 punktów, kolor).
    - punkty: [(x1, y1), (x2, y2), (x3, y3)], każda współrzędna 0–99,
      więc trójkąt mieści się w obrazku 100×100,
    - kolor: (r, g, b, a), każda wartość 0–255,
      gdzie a (alfa) to krycie: 0 = niewidoczny, 255 = w pełni kryjący.
    """
    # 3 wierzchołki trójkąta: losowe pozycje na obrazku
    x1 = random.randint(0, 99)
    y1 = random.randint(0, 99)
    x2 = random.randint(0, 99)
    y2 = random.randint(0, 99)
    x3 = random.randint(0, 99)
    y3 = random.randint(0, 99)
    # losowy kolor: czerwony, zielony, niebieski i przezroczystość
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    a = random.randint(0, 255)
    return [(x1, y1), (x2, y2), (x3, y3)], (r, g, b, a)


def losowy_osobnik():
    """Tworzy jednego losowego „osobnika”, czyli kandydata na rozwiązanie.

    Osobnik (genom) to lista 50 trójkątów. Narysowane jeden na drugim,
    tworzą obrazek, który algorytm będzie stopniowo poprawiał.
    """
    osobnik = []                           # zaczynamy od pustej listy
    for i in range(50):                    # powtórz 50 razy
        osobnik.append(losowy_trojkat())   # dodaj nowy losowy trójkąt
    return osobnik                         # po pętli zwróć gotową listę


def narysuj(osobnik):
    """Zamienia osobnika (listę trójkątów) na obrazek.

    To tłumaczenie „genotypu” (liczb) na „fenotyp” (to, co widać).
    Trójkąty rysowane później leżą na wierzchu, a dzięki alfie
    przenikają się z tymi pod spodem.
    """
    img = Image.new("RGB", (100, 100), (0, 0, 0))   # czarne tło 100×100
    draw = ImageDraw.Draw(img, "RGBA")              # pędzel obsługujący przezroczystość

    for punkty, kolor in osobnik:                   # dla każdego trójkąta...
        draw.polygon(punkty, fill=kolor)            # ...narysuj go wypełnionego kolorem

    return img


def fitness(osobnik, cel):
    """Ocenia, jak bardzo rysunek osobnika różni się od obrazka docelowego.

    Im MNIEJSZY wynik, tym lepiej (0 = idealna kopia).
    Liczymy sumę kwadratów różnic wszystkich pikseli i kolorów.
    """
    # rysunek jako tablica liczb 100×100×3; int, żeby odejmowanie nie „zawijało się”
    rysunek = np.array(narysuj(osobnik)).astype(int)
    cel_int = cel.astype(int)
    roznica = rysunek - cel_int     # różnica dla każdego piksela i koloru naraz
    roznica = roznica ** 2          # kwadrat: znika minus, duże błędy ważą więcej
    return np.sum(roznica)          # jedna liczba: łączny błąd
    
def mutuj(osobnik):
    """Tworzy „mutanta”: kopię osobnika z jednym trójkątem wymienionym na nowy.

    Oryginał zostaje nietknięty, więc jeśli mutant okaże się gorszy,
    możemy go po prostu wyrzucić i dalej mieć poprzedniego osobnika.
    """
    kopia = list(osobnik)           # nowa lista z tymi samymi trójkątami (oryginał bez zmian)
    i = random.randint(0, 49)       # wylosuj numer trójkąta do podmiany (0–49)
    kopia[i] = losowy_trojkat()     # wstaw w to miejsce zupełnie nowy losowy trójkąt
    return kopia