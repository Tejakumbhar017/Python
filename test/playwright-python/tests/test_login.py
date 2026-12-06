from playwright.sync_api import Page, expect


def test_login_page_is_available(page: Page, base_url: str) -> None:

    page.goto(f"{base_url}/Auth/Login")
    expect(page).to_have_title("Login - PortalApp")
    expect(page.get_by_label("Username")).to_be_visible()
    expect(page.get_by_label("Password")).to_be_visible()
    expect(page.get_by_role("button",name="Login")).to_be_enabled()


def test_Register_page_is_available(page: Page, base_url: str) -> None:

    page.goto(f"{base_url}/Auth/Register")
    expect(page).to_have_title("Register - PortalApp")
    expect(page.get_by_label("Username")).to_be_visible()
    expect(page.get_by_label("Email")).to_be_visible()
    expect(page.get_by_label("Password", exact=True)).to_be_visible()
    expect(page.get_by_label("Confirm Password")).to_be_visible()
    expect(page.get_by_role("button", name="Register")).to_be_enabled()
