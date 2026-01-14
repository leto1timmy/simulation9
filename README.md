# Symulacja Tłumu - Zagadka Społeczna

Program symulujący znane zagadnienie społeczne, w którym każda osoba w tłumie wybiera inną osobę i próbuje stanąć za jej plecami.

## Jak to działa

1. Każda osoba (kolorowe kółko) losowo wybiera inną osobę jako swój cel
2. Po naciśnięciu "Start" wszystkie osoby zaczynają się poruszać w kierunku swoich celów
3. Gdy osoba dotrze do celu, zatrzymuje się tuż za nim
4. Po zakończeniu symulacji można obserwować powstały wzór

## Funkcje programu

- **Start** - rozpoczyna symulację
- **Reset** - przywraca początkowe ustawienie osób
- **Połączenia** - włącza/wyłącza wyświetlanie linii pokazujących, kto do kogo zmierza
- **Liczba osób** - suwak do regulacji liczby uczestników (5-50)

## Uruchomienie

### Z pliku źródłowego
```bash
pip install pygame
python simulation.py
```

### Z pliku wykonywalnego
W folderze `dist/` znajduje się skompilowany program:
- `SymulacjaTłumu` - plik wykonywalny dla macOS
- `SymulacjaTłumu.app` - aplikacja macOS

## Ciekawostki

Symulacja pokazuje jak proste reguły indywidualnego wyboru mogą prowadzić do złożonych i nieprzewidywalnych wzorów na poziomie grupy. To doskonały przykład emergencji w systemach społecznych.

## Wymagania

- Python 3.7+
- Pygame (dla wersji źródłowej)