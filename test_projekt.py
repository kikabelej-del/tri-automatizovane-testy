import pytest
from playwright.sync_api import Page, expect

# Fixture pro SauceDemo
@pytest.fixture(scope="function")
def page(page: Page):
    page.goto("https://www.saucedemo.com/")
    yield page

def test_prihlaseni(page: Page):
    """Test 1: Úspěšné přihlášení."""
    page.fill('input[id="user-name"]', "standard_user")
    page.fill('input[id="password"]', "secret_sauce")
    page.click('input[id="login-button"]')
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

def test_pridani_do_kosiku(page: Page):
    """Test 2: Přidání produktu do košíku."""
    page.fill('input[id="user-name"]', "standard_user")
    page.fill('input[id="password"]', "secret_sauce")
    page.click('input[id="login-button"]')
    page.get_by_role("button", name="Add to cart").first.click()
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")

def test_odhlaseni(page: Page):
    """Test 3: Odhlášení."""
    page.fill('input[id="user-name"]', "standard_user")
    page.fill('input[id="password"]', "secret_sauce")
    page.click('input[id="login-button"]')
    page.get_by_role("button", name="Open Menu").click()
    page.get_by_role("link", name="Logout").click()
    expect(page).to_have_url("https://www.saucedemo.com/")