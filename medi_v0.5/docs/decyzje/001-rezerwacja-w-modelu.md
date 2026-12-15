# 001 — Miejsce reguły rezerwacji i blokady zajętego terminu

* **Kontekst:** W aplikacji MediSlot ten sam wolny termin wizyty u lekarza nie może zostać zarezerwowany równocześnie przez dwa zapisy, a każda wizyta musi zapisać kwotę obowiązującą przy rezerwacji.
* **Rozważane opcje:**
  1. Sprawdzenie dostępności terminu i ustawienie `czy_wolny = 0` w kontrolerze (`wizyty_controller.py`).
  2. Umieszczenie całej reguły sprawdzania, zapisu wizyty i blokady terminu w modelu (`models/wizyta.py`).
* **Decyzja:** Wybieramy **opcję 2** — reguła dostępności terminu, zapis rekordu `Wizyta` oraz zmiana `czy_wolny` na `0` znajdują się w funkcji `zarezerwuj_termin` w `models/wizyta.py`.
* **Skutek:** Kontroler pozostaje cienką warstwą obsługującą żądanie HTTP, a regułę rezerwacji można łatwo zweryfikować testem bez uruchamiania przeglądarki czy widoku HTML.
