
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:

    # Step 1: Navigate to OrangeHRM login page
    page.goto(
        "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
    )

    # Step 2: Enter username and password   
    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_role("textbox", name="Password").fill("admin123")

    # Step 3: Click Login
    page.get_by_role("button", name="Login").click()

    # Step 4: Verify successful login
    expect(page).to_have_url(
        "https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index"
    )

    # Step 5: Verify Dashboard heading
    expect(
        page.get_by_role("heading", name="Dashboard")
    ).to_be_visible()

    # Step 6: Verify Time at Work widget
    expect(
        page.get_by_text("Time at Work", exact=True)
    ).to_be_visible()

    # Step 7: Verify My Actions widget
    expect(
        page.get_by_text("My Actions", exact=True)
    ).to_be_visible()

    # Step 8: Verify pending actions status
    expect(
        page.get_by_text(
            "No Pending Actions to Perform",
            exact=True
        )
    ).to_be_visible()

    # Step 9: Print test results
    print("\nLogin successful")
    print("Dashboard verified")
    print("Time at Work widget verified")
    print("My Actions widget verified")
    print("Pending actions message verified")
