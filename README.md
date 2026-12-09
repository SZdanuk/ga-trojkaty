# ga-trojkaty

Nauka algorytmów genetycznych: odtwarzanie obrazka za pomocą półprzezroczystych trójkątów.

## Cel projektu

Algorytm genetyczny ewoluuje zestaw kolorowych, półprzezroczystych trójkątów tak,
aby po nałożeniu na siebie jak najlepiej przypominały obraz docelowy (`cel.png`).

## Uruchomienie

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Pliki

- `main.py` – punkt startowy programu
- `cel.png` – przykładowy obraz docelowy (100×100 px), można podmienić na własny
- `requirements.txt` – zależności (numpy, Pillow)
