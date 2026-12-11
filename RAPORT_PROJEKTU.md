# RAPORT PROJEKTU – OrderAI

## 1. Wprowadzenie i opis problemu logistycznego

Celem projektu OrderAI było stworzenie aplikacji internetowej wspierającej zarządzanie zamówieniami logistycznymi z wykorzystaniem analizy danych oraz elementów sztucznej inteligencji.

W przedsiębiorstwach logistycznych duża liczba zamówień, różnorodność tras transportowych oraz zmienne terminy dostaw utrudniają bieżące monitorowanie realizacji transportu. Szczególnie istotnym problemem jest identyfikowanie zamówień zagrożonych opóźnieniem.

Aplikacja OrderAI umożliwia gromadzenie, przeglądanie i analizowanie danych dotyczących zamówień. Pomaga również identyfikować potencjalne problemy i wspiera podejmowanie decyzji operacyjnych.

## 2. Charakterystyka zastosowanego rozwiązania

OrderAI jest aplikacją internetową napisaną w języku Python z wykorzystaniem biblioteki Streamlit.

System składa się z czterech głównych modułów:

- **Panel główny** – prezentuje podstawowe statystyki dotyczące zamówień.
- **Lista zamówień** – umożliwia przeglądanie, wyszukiwanie i filtrowanie zamówień.
- **Analiza AI** – prezentuje ocenę ryzyka opóźnień i rekomendacje operacyjne.
- **Raporty** – przedstawiają zestawienia dotyczące przewoźników i statusów zamówień.

Dodatkowo aplikacja umożliwia importowanie danych z plików CSV i XLSX, sprawdzanie ich poprawności oraz eksportowanie wyników do plików CSV.

## 3. Zastosowane rozwiązania AI i analizy danych

Jednym z najważniejszych elementów projektu jest moduł Analiza AI.

Jego zadaniem jest wspieranie użytkownika w identyfikowaniu zamówień, które mogą być zagrożone opóźnieniem.

System prezentuje między innymi:
- poziom ryzyka zamówień,
- liczbę zamówień o wysokim i średnim ryzyku,
- zamówienia wymagające podjęcia działań,
- rekomendacje dotyczące kontaktu z przewoźnikiem i potwierdzenia terminu dostawy.

W projekcie wykorzystano również analizę danych do grupowania zamówień według statusów, obliczania statystyk przewoźników oraz przygotowywania raportów.

Ważne jest rozróżnienie między analizą opartą na regułach i wskaźnikach a modelem uczenia maszynowego. Projekt wykorzystuje ocenę ryzyka prezentowaną przez moduł AI, natomiast nie zakłada się tutaj, że został wytrenowany osobny model ML.

## 4. Opis wykorzystanych danych

Aplikacja wykorzystuje dane dotyczące zamówień logistycznych.

Najważniejsze pola obejmują:
- numer zamówienia,
- nazwę klienta,
- trasę transportową,
- przewoźnika,
- status zamówienia,
- datę zamówienia,
- termin dostawy,
- datę faktycznej dostawy,
- informację o terminowości,
- ryzyko AI,
- rodzaj ładunku,
- wagę i wartość zamówienia.

Dane mogą być wprowadzane poprzez import plików CSV oraz XLSX.

W aplikacji zastosowano mechanizmy walidacji danych. Sprawdzają one między innymi poprawność wymaganych pól, zakres wartości liczbowych oraz występowanie powtarzających się numerów zamówień.

Dodatkowo poprawiono obsługę dat i spójność danych po połączeniu danych demonstracyjnych z importowanymi.

## 5. Zastosowane technologie

W projekcie wykorzystano następujące technologie:

- **Python** – główny język programowania.
- **Streamlit** – budowa interfejsu internetowego.
- **Pandas** – przetwarzanie i analiza danych.
- **Plotly** – tworzenie wykresów i wizualizacji.
- **OpenPyXL** – obsługa plików Excel.
- **GitHub** – przechowywanie kodu i kontrola wersji.
- **GitHub Copilot** – wsparcie podczas implementacji, analizy i poprawiania kodu.

## 6. Wykorzystanie GitHub Copilot podczas tworzenia aplikacji

GitHub Copilot był wykorzystywany jako narzędzie wspierające proces programowania.

Pomagał w analizowaniu istniejącego kodu, proponowaniu zmian, wykrywaniu potencjalnych błędów oraz rozwijaniu funkcjonalności aplikacji.

Przykładem wykorzystania Copilota była poprawa obsługi importowanych danych. Analizowano problem związany z filtrowaniem danych po dacie zamówienia oraz spójnością agregacji po połączeniu danych demonstracyjnych i importowanych.

Copilot wspierał również poprawę walidacji danych oraz organizację wspólnego filtrowania danych wykorzystywanego przez poszczególne moduły.

Ostateczne zmiany były weryfikowane poprzez uruchamianie aplikacji i sprawdzanie jej działania.

## 7. Napotkane problemy i sposoby ich rozwiązania

Podczas realizacji projektu pojawiło się kilka problemów technicznych.

**Problem 1 – powtarzające się numery zamówień.**

Podczas importowania plików pojawiały się komunikaty o istniejących już numerach zamówień.

Rozwiązanie: zastosowano kontrolę duplikatów, aby ograniczyć możliwość wielokrotnego dodania tego samego zamówienia.

**Problem 2 – niepoprawne wartości danych.**

Przykładem był wskaźnik ryzyka AI wykraczający poza dopuszczalny zakres 0–100.

Rozwiązanie: zastosowano walidację wartości liczbowych przed zatwierdzeniem importu.

**Problem 3 – spójność filtrowania danych.**

Poszczególne moduły powinny korzystać z tych samych danych po zastosowaniu wybranego zakresu dat.

Rozwiązanie: wprowadzono wspólną funkcję filtrowania danych, której wynik jest wykorzystywany przez Panel główny, Listę zamówień, Analizę AI i Raporty.

**Problem 4 – obsługa dat po imporcie.**

Różne formaty dat mogły powodować problemy podczas filtrowania.

Rozwiązanie: zastosowano normalizację dat i obsługę niepoprawnych wartości.

## 8. Wnioski i możliwości dalszego rozwoju

Projekt OrderAI pokazuje, w jaki sposób analiza danych i elementy sztucznej inteligencji mogą wspierać zarządzanie procesami logistycznymi.

Najważniejszą zaletą aplikacji jest połączenie zarządzania zamówieniami, kontroli poprawności danych, oceny ryzyka oraz raportowania w jednym systemie.

Dalszy rozwój aplikacji może obejmować:
- wdrożenie i trenowanie modelu uczenia maszynowego przewidującego opóźnienia,
- prognozowanie czasu dostawy,
- rekomendowanie optymalnych tras transportowych,
- automatyczne powiadomienia o zagrożonych dostawach,
- integrację z zewnętrznymi systemami logistycznymi,
- rozwój modułu prognozowania popytu.

## 9. Podsumowanie

OrderAI jest aplikacją wspierającą zarządzanie zamówieniami logistycznymi poprzez wykorzystanie analizy danych, wizualizacji i oceny ryzyka.

Realizacja projektu pozwoliła połączyć wiedzę z zakresu programowania w Pythonie, przetwarzania danych, tworzenia aplikacji internetowych oraz wykorzystania narzędzi AI wspierających programowanie.

Projekt spełnia założenie stworzenia praktycznego rozwiązania informatycznego wspierającego podejmowanie decyzji w logistyce.