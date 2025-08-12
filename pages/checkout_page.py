class CheckoutPage:
    def __init__(self, page):
        self.page = page
        self.first_name = "#first-name"
        self.last_name = "#last-name"
        self.postal_code = "#postal-code"
        self.continue_button = "#continue"
        self.finish_button = "#finish"
        self.menu_button = "#react-burger-menu-btn"
        self.logout_link = "#logout_sidebar_link"

    def fill_info_and_continue(self, fname, lname, postal):
        self.page.fill(self.first_name, fname)
        self.page.fill(self.last_name, lname)
        self.page.fill(self.postal_code, postal)
        self.page.click(self.continue_button)

    def finish_checkout(self):
        self.page.click(self.finish_button)

    def logout(self):
        self.page.click(self.menu_button)
        # small wait for menu
        self.page.wait_for_selector(self.logout_link)
        self.page.click(self.logout_link)
