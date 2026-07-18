# Tři automatizované testy

Projekt do kurzu Engeto – tři automatizované testy napsané pomocí frameworku **Playwright** (Python, `pytest-playwright`).

## Testovaná stránka

[SauceDemo](https://www.saucedemo.com/) – demo e-shop určený na testování.

## Testy

1. **test_prihlaseni** – ověřuje úspěšné přihlášení uživatele.
2. **test_pridani_do_kosiku** – ověřuje přidání produktu do košíku.
3. **test_odhlaseni** – ověřuje úspěšné odhlášení uživatele.

## Jak spustit testy

```bash
pip install pytest pytest-playwright
playwright install
pytest test_projekt.py -v
```