class InventoryPage:
    def __init__(self, page):
        self.page = page
        self.sort_dropdown = ".product_sort_container"
        self.add_to_cart_buttons = ".inventory_item .pricebar .btn_inventory"
        self.cart_icon = ".shopping_cart_link"

    def sort_by(self, option_value):
        self.page.select_option(self.sort_dropdown, option_value)

    def add_product_by_index(self, index):
        self.page.locator(self.add_to_cart_buttons).nth(index).click()

    def open_cart(self):
        self.page.click(self.cart_icon)
