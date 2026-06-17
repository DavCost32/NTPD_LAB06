# NTPD LAB06 - CI/CD dla modelu ML

## Opis projektu

Projekt zawiera prostą aplikację API we Flasku, która korzysta z modelu uczenia maszynowego dla zbioru **Iris**.

Model znajduje się w pliku `model.py`, a aplikacja API znajduje się w pliku `app.py`.

W projekcie przygotowano również testy jednostkowe oraz konfigurację GitHub Actions do automatycznego uruchamiania testów.

## Technologie

* Python
* Flask
* scikit-learn
* numpy
* pytest
* GitHub Actions
* Docker

## Struktura projektu

```text
NTPD_LAB06/
├── .github/
│   └── workflows/
│       └── python-tests.yml
├── tests/
│   ├── test_api.py
│   └── test_model.py
├── .gitignore
├── app.py
├── Dockerfile
├── model.py
├── pytest.ini
├── README.md
└── requirements.txt
```

## Instalacja zależności

Po otwarciu projektu w PyCharmie należy uruchomić terminal i wpisać:

```bash
pip install -r requirements.txt
```

## Uruchomienie aplikacji lokalnie

Aplikację można uruchomić komendą:

```bash
python app.py
```

Po uruchomieniu aplikacja działa pod adresem:

```text
http://localhost:5000
```

## Sprawdzenie działania API

Sprawdzenie endpointu `/health`:

```bash
curl.exe http://localhost:5000/health
```

Przykładowa predykcja dla modelu Iris:

```bash
curl.exe -X POST "http://localhost:5000/predict" -H "Content-Type: application/json" --% -d "{\"features\":[5.1,3.5,1.4,0.2]}"
```

Przykładowe dane wejściowe:

```json
{
  "features": [5.1, 3.5, 1.4, 0.2]
}
```

## Testy jednostkowe

Testy znajdują się w folderze `tests`.

Uruchomienie testów:

```bash
pytest -v
```

W projekcie przygotowano testy sprawdzające:

* czy predykcje nie są puste,
* czy liczba predykcji jest poprawna,
* czy predykcje mieszczą się w zakresie klas `0`, `1`, `2`,
* czy dokładność modelu wynosi minimum `70%`,
* czy endpoint `/health` działa poprawnie,
* czy endpoint `/predict` zwraca predykcję.

Lokalny wynik testów:

```text
6 passed
```

## GitHub Actions

W folderze `.github/workflows` znajduje się plik:

```text
python-tests.yml
```

Workflow uruchamia się automatycznie przy każdym `push` oraz `pull_request` do gałęzi `main`.

Workflow wykonuje:

1. pobranie kodu z repozytorium,
2. instalację Pythona,
3. instalację zależności z pliku `requirements.txt`,
4. uruchomienie testów jednostkowych przez `pytest`.

## Docker

Projekt zawiera plik `Dockerfile`, który pozwala zbudować obraz aplikacji.

Budowanie obrazu Dockera:

```bash
docker build -t ntpd-lab06 .
```

Uruchomienie kontenera:

```bash
docker run -p 5000:5000 ntpd-lab06
```

Po uruchomieniu kontenera aplikacja jest dostępna pod adresem:

```text
http://localhost:5000
```

## Komendy użyte do wysłania projektu na GitHub

Inicjalizacja repozytorium Git:

```bash
git init
```

Dodanie plików:

```bash
git add .
```

Utworzenie commita:

```bash
git commit -m "Dodanie projektu LAB06"
```

Ustawienie gałęzi `main`:

```bash
git branch -M main
```

Dodanie zdalnego repozytorium:

```bash
git remote add origin https://github.com/DavCost32/NTPD_LAB06.git
```

Wysłanie projektu na GitHub:

```bash
git push -u origin main
```

## Podsumowanie

W ramach laboratorium przygotowano prostą aplikację ML API, testy jednostkowe, plik `requirements.txt`, konfigurację GitHub Actions oraz plik `Dockerfile`.
