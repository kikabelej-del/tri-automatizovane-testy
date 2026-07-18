"""
Automatizované testy pro webovou stránku SauceDemo (https://www.saucedemo.com/)
napsané pomocí frameworku Playwright a knihovny pytest-playwright.
"""
import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(scope="function")
def page(page: Page):
    """Otvorí úvodnú stránku SauceDemo pred každým testom."""
    page.goto("https://www.saucedemo.com/")
    yield page


@pytest.fixture(scope="function")
def logged_in_page(page: Page):
    """Prihlási používateľa a vráti stránku pripravenú na ďalšie akcie."""
    page.fill('input[id="user-name"]', "standard_user")
    page.fill('input[id="password"]', "secret_sauce")
    page.click('input[id="login-button"]')
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    yield page


def test_prihlaseni(page: Page):
    """Test 1: Úspěšné přihlášení."""
    page.fill('input[id="user-name"]', "standard_user")
    page.fill('input[id="password"]', "secret_sauce")
    page.click('input[id="login-button"]')
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")


def test_pridani_do_kosiku(logged_in_page: Page):
    """Test 2: Přidání produktu do košíku."""
    logged_in_page.get_by_role("button", name="Add to cart").first.click()
    expect(logged_in_page.locator(".shopping_cart_badge")).to_have_text("1")


def test_odhlaseni(logged_in_page: Page):
    """Test 3: Odhlášení."""
    logged_in_page.get_by_role("button", name="Open Menu").click()
    logged_in_page.get_by_role("link", name="Logout").click()
    expect(logged_in_page).to_have_url("https://www.saucedemo.com/")