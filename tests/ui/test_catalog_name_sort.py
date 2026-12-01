"""Check catalogue sorting by product name."""
import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = pytest.mark.ui


@pytest.mark.parametrize("order", ["name,asc", "name,desc"])
def test_catalog_sort_by_name_orders_visible_products(page, order):
    """Goal: sort by name. Precondition: a populated catalogue.
    Expected: visible names follow the selected alphabetical order."""
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    home.sort_by(order)
    expect(home.sorting_completed).to_be_visible()
    expect(home.product_names.first).to_be_visible()
    names = [name.strip().casefold() for name in home.product_names.all_inner_texts()]
    assert len(set(names)) > 1, "sorting needs at least two distinct product names"
    assert names == sorted(names, reverse=order == "name,desc"), names
