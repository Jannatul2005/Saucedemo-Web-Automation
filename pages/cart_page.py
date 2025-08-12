class CartPage:
    def __init__(self, page):
        self.page = page
        self.remove_buttons = ".cart_item .cart_button"
        self.checkout_button = "#checkout"

    def remove_product_by_index(self, index):
        self.page.locator(self.remove_buttons).nth(index).click()

    def proceed_to_checkout(self):
        self.page.click(self.checkout_button)
