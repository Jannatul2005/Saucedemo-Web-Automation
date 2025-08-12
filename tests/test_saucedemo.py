import time
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def take_screenshot(page, name):
    page.screenshot(path=f"reports/screenshots/{name}.png", full_page=True)

def test_saucedemo_flow(page):
    login = LoginPage(page)
    inventory = InventoryPage(page)
    cart = CartPage(page)
    checkout = CheckoutPage(page)

    # 1. Login
    login.navigate()
    login.login("standard_user", "secret_sauce")
    time.sleep(2)
    assert "inventory" in page.url, "Login failed!"
    take_screenshot(page, "01_login_success")

    # 2. Sort by Name (A-Z)
    inventory.sort_by("az")
    time.sleep(2)
    take_screenshot(page, "02_sort_by_name")

    # 3. Sort by Price (Low to High)
    inventory.sort_by("lohi")
    time.sleep(2)
    take_screenshot(page, "03_sort_by_price")

    # 4. Add 3 products
    inventory.add_product_by_index(0)
    inventory.add_product_by_index(1)
    inventory.add_product_by_index(2)
    time.sleep(2)
    take_screenshot(page, "04_products_added")

    # 5. Remove 2nd product from cart
    inventory.open_cart()
    cart.remove_product_by_index(1)
    time.sleep(2)
    take_screenshot(page, "05_removed_second_product")

    # 6. Proceed to checkout
    cart.proceed_to_checkout()
    checkout.fill_info_and_continue("Jannatul", "Nuri", "1205")
    checkout.finish_checkout()
    time.sleep(2)
    assert "checkout-complete" in page.url, "Checkout did not complete!"
    take_screenshot(page, "06_checkout_complete")

    # 7. Logout
    checkout.logout()
    time.sleep(2)
    assert "saucedemo" in page.url or "login" in page.url, "Logout failed!"
    take_screenshot(page, "07_logout_success")
