# ga-trojkaty: odtwarzanie obrazka z półprzezroczystych trójkątów
# za pomocą algorytmu genetycznego.
#
# TODO: tu zacznij pisać swój kod :)


from functions import losowy_trojkat, losowy_osobnik, narysuj, fitness
import numpy as np
from PIL import Image
import random




def main():
    obraz = Image.open("cel.png").convert("RGB")
    cel = np.array(obraz)
    
    print(fitness(losowy_osobnik(), cel))
    print(fitness(losowy_osobnik(), cel))
    print(fitness(losowy_osobnik(), cel))
    
    print(cel.shape)
    print(cel.dtype)
    print(cel[0, 0])
    print("------------------")
    narysuj(losowy_osobnik()).save("test.png")

if __name__ == "__main__":
    main()
