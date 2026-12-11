# OrderAI

## 1. Opis projektu

OrderAI to aplikacja internetowa wspierająca zarządzanie zamówieniami logistycznymi. Jej celem jest analiza danych, monitorowanie realizacji dostaw oraz wczesne wykrywanie ryzyka opóźnień.

Aplikacja została przygotowana w języku Python z wykorzystaniem biblioteki Streamlit.

## 2. Główne funkcjonalności

- Panel główny z podsumowaniem zamówień.
- Lista zamówień z możliwością filtrowania i wyszukiwania.
- Import zamówień z plików CSV i XLSX.
- Walidacja poprawności importowanych danych.
- Wykrywanie błędów i duplikatów numerów zamówień.
- Analiza AI – ocena ryzyka opóźnień i rekomendacje operacyjne.
- Raporty dotyczące przewoźników i statusów zamówień.
- Eksport danych i raportów do plików CSV.

## 3. Zastosowane technologie

- Python – główny język programowania.
- Streamlit – interfejs aplikacji internetowej.
- Pandas – przetwarzanie i analiza danych.
- Plotly – wizualizacja danych.
- OpenPyXL – obsługa plików Excel.
- GitHub Copilot – wsparcie podczas implementacji i poprawiania kodu.

## 4. Uruchomienie aplikacji

1. Sklonuj repozytorium projektu.
2. Zainstaluj wymagane biblioteki:

   `pip install -r requirements.txt`

3. Uruchom aplikację:

   `streamlit run app.py`

4. Otwórz adres lokalny wyświetlony w terminalu.

## 5. Dane wejściowe

Aplikacja wykorzystuje dane dotyczące:
- numerów zamówień,
- klientów,
- tras transportowych,
- przewoźników,
- statusów realizacji,
- dat zamówień i dostaw,
- wagi i wartości ładunków,
- wskaźników ryzyka.

Dane można importować z plików CSV oraz XLSX.

## 6. Zastosowanie analityki danych

OrderAI wykorzystuje analizę danych logistycznych do:
- identyfikowania zamówień zagrożonych opóźnieniem,
- oceny poziomu ryzyka,
- tworzenia rekomendacji operacyjnych,
- porównywania efektywności przewoźników,
- generowania zestawień i raportów.

## 7. Wykorzystanie GitHub Copilot

GitHub Copilot wspierał proces tworzenia aplikacji, w szczególności:
- implementację funkcjonalności,
- poprawianie błędów w kodzie,
- rozwijanie modułu importu danych,
- poprawę spójności danych,
- optymalizację filtrowania i agregacji.

## 8. Możliwości dalszego rozwoju

W przyszłości aplikacja może zostać rozszerzona o:
- model uczenia maszynowego przewidujący opóźnienia,
- prognozowanie czasu dostawy,
- rekomendowanie optymalnych tras,
- integrację z zewnętrznymi systemami logistycznymi,
- automatyczne powiadomienia o zagrożonych dostawach.

## 9. Podsumowanie

OrderAI stanowi narzędzie wspierające podejmowanie decyzji w logistyce poprzez wykorzystanie analizy danych, wizualizacji oraz oceny ryzyka dostaw.