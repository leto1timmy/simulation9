# Symulacja Tłumu - Zagadka Społeczna

Program symulujący znane zagadnienie społeczne, w którym każda osoba w tłumie wybiera inną osobę i próbuje stanąć za jej plecami.

## 📁 Projekt dostępny na GitHub
Projekt znajduje się na: https://github.com/leto1timmy/simulation9

## 🚀 Jak uruchomić program

### Sposób 1: Uruchomienie lokalne z Pythona
```bash
# Klonuj repozytorium
git clone https://github.com/leto1timmy/simulation9.git
cd simulation9

# Zainstaluj pygame
pip install pygame

# Uruchom program
python simulation.py
```

### Sposób 2: Skompilowana wersja dla macOS
W folderze `dist/` znajduje się gotowy program do uruchomienia:
- `SymulacjaTłumu` - plik wykonywalny dla macOS
- `SymulacjaTłumu.app` - aplikacja macOS

Wystarczy dwukrotnie kliknąć plik, aby uruchomić symulację.

## 🎮 Jak to działa

1. Każda osoba (kolorowe kółko) losowo wybiera inną osobę jako swój cel
2. Po naciśnięciu "Start" wszystkie osoby zaczynają się poruszać w kierunku swoich celów
3. Gdy osoba dotrze do celu, zatrzymuje się tuż za nim
4. Po zakończeniu symulacji można obserwować powstały wzór

## 🎛️ Funkcje programu

- **Start** - rozpoczyna symulację
- **Reset** - przywraca początkowe ustawienie osób
- **Połączenia** - włącza/wyłącza wyświetlanie linii pokazujących, kto do kogo zmierza
- **Liczba osób** - suwak do regulacji liczby uczestników (5-50)

## 🧠 Ciekawostki

Symulacja pokazuje jak proste reguły indywidualnego wyboru mogą prowadzić do złożonych i nieprzewidywalnych wzorów na poziomie grupy. To doskonały przykład emergencji w systemach społecznych.

## 💻 Wymagania techniczne

- Python 3.7+
- Pygame (dla wersji źródłowej)
- macOS (dla skompilowanej wersji)

## 📄 Licencja

Program został stworzony na potrzeby kursu i może być udostępniany zgodnie z ustaleniami z autorem.