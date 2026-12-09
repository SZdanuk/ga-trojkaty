# ga-trojkaty: odtwarzanie obrazka z półprzezroczystych trójkątów
# za pomocą algorytmu genetycznego.
#
# TODO: tu zacznij pisać swój kod :)

import numpy as np
from PIL import Image

def main():
    obraz = Image.open("cel.png").convert("RGB")
    cel = np.array(obraz)
    print(cel.shape)
    print(cel.dtype)
    print(cel[0, 0])

if __name__ == "__main__":
    main()
