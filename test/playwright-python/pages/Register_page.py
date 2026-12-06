from playwright.sync_api import Page


class LoginPage:

    def __init__(self, page: Page) -> None:
        self.page = page
        self.username = page.get_by_label("Username")
        self.email = page.get_by_label("Email")
        self.password = page.get_by_label("Password")
        self.confirm_password = page.get_by_label("Confirm Password")
        self.sign_in_button = page.get_by_role("button",name="Login")

    def open(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/Auth/Register")

    def submit(self,username: str,password: str) -> None:
        self.username.fill(username)
        self.email.fill(email)
        self.password.fill(password)
        self.confirm_password.fill(confirm_password)
        self.sign_in_button.click()