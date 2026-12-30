
from playwright.sync_api import Page


class LoginPage:

    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.username = page.get_by_role(
            "textbox", name="Username"
        )

        self.password = page.get_by_role(
            "textbox", name="Password"
        )

        self.login_button = page.get_by_role(
            "button", name="Login"
        )

    def navigate_to_login_page(self):
        self.page.goto(
            "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
        )

    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()
