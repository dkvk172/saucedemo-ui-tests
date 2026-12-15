import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui

def test_sort_name_az(authed_inventory):
    names = authed_inventory.item_names()
    authed_inventory.sort_by("az")
    expect(authed_inventory.item_names_locator).to_have_text(sorted(names))

def test_sort_name_za(authed_inventory):
    names = authed_inventory.item_names()
    authed_inventory.sort_by("za")
    expect(authed_inventory.item_names_locator).to_have_text(sorted(names, reverse=True))

def test_sort_price_low_to_high(authed_inventory):
    prices = authed_inventory.item_prices()
    authed_inventory.sort_by("lohi")
    expect(authed_inventory.item_prices_locator).to_have_text(
        [f"${p:.2f}" for p in sorted(prices)]
    )

def test_sort_price_high_to_low(authed_inventory):
    prices = authed_inventory.item_prices()
    authed_inventory.sort_by("hilo")
    expect(authed_inventory.item_prices_locator).to_have_text(
        [f"${p:.2f}" for p in sorted(prices, reverse=True)]
    )