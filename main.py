# ga-trojkaty: odtwarzanie obrazka z półprzezroczystych trójkątów
# za pomocą algorytmu genetycznego.
#
# TODO: tu zacznij pisać swój kod :)


from functions import losowy_trojkat, losowy_osobnik, narysuj, fitness, mutuj  # nasze funkcje z functions.py
import numpy as np                 # obliczenia na tablicach liczb
from PIL import Image              # wczytywanie i zapisywanie obrazków
import random                      # losowanie liczb




def main():
    """Główny program: hill climbing (wspinaczka na wzgórze).

    Startujemy od jednego losowego osobnika i w kółko próbujemy go
    poprawić małą zmianą (mutacją). Zmianę zatrzymujemy tylko wtedy,
    gdy daje lepszy (mniejszy) wynik fitness.
    """
    # --- wczytanie obrazka docelowego ---
    obraz = Image.open("cel.png").convert("RGB")   # otwórz cel.png jako zwykłe RGB (bez alfy)
    cel = np.array(obraz)                          # zamień na tablicę liczb 100×100×3
    
    # --- start: jeden losowy osobnik i jego ocena ---
    najlepszy = losowy_osobnik()                   # najlepszy znaleziony dotąd osobnik
    najlepszy_wynik = fitness(najlepszy, cel)      # jego błąd (im mniej, tym lepiej)
    klatki = list()                                # pusta lista na klatki animacji (obrazki)
    
    # --- pętla hill climbing ---
    for krok in range(500000):                     # 500 000 prób poprawy
        mutant = mutuj(najlepszy)                  # kopia z jednym podmienionym trójkątem
        wynik = fitness(mutant, cel)               # ocena mutanta
        if wynik < najlepszy_wynik:                # mutant lepszy (mniejszy błąd)?
            najlepszy = mutant                     # tak: zostaje nowym najlepszym
            najlepszy_wynik = wynik                # i zapamiętujemy jego wynik
        # jeśli gorszy, nic nie robimy: mutant przepada
        # % to reszta z dzielenia, np. 1000 % 500 == 0, a 1234 % 500 == 234;
        # reszta 0 wychodzi tylko co 500 kroków: 0, 500, 1000, ...
        if krok % 500 == 0:
            klatki.append(narysuj(najlepszy))      # zapisz obrazek najlepszego jako kolejną klatkę
    print(najlepszy_wynik)                         # końcowy błąd najlepszego osobnika
    narysuj(najlepszy).save("wynik.png")           # zapisz najlepszy rysunek do pliku
    # zapis animacji GIF: pierwsza klatka "zabiera" ze sobą resztę
    # - save_all=True: zapisz wiele klatek, a nie tylko jeden obrazek
    # - append_images=klatki[1:]: pozostałe klatki (od drugiej do końca)
    # - duration=100: każda klatka wyświetla się 100 ms (10 klatek na sekundę)
    # - loop=0: animacja zapętla się w nieskończoność
    klatki[0].save("ewolucja.gif", save_all=True, append_images=klatki[1:], duration=100, loop=0)
        
        
    # --- linijki testowe z wcześniejszych kroków ---
    # krok 4: fitness trzech losowych osobników, dla porównania z wynikiem powyżej
    print(fitness(losowy_osobnik(), cel))
    print(fitness(losowy_osobnik(), cel))
    print(fitness(losowy_osobnik(), cel))
    
    # krok 1: sprawdzenie wczytanego obrazka
    print(cel.shape)         # wymiary tablicy: (100, 100, 3)
    print(cel.dtype)         # typ liczb: uint8, czyli 0–255
    print(cel[0, 0])         # kolor lewego górnego piksela [R, G, B]
    print("------------------")
    # krok 3: narysuj losowego osobnika i zapisz, żeby zobaczyć, jak wygląda
    narysuj(losowy_osobnik()).save("test.png")

if __name__ == "__main__":   # uruchom main() tylko, gdy odpalamy ten plik bezpośrednio
    main()
