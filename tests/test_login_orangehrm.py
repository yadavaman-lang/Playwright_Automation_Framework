
import pytest
from playwright.sync_api import expect

from test_data.login_data import login_test_data


@pytest.mark.parametrize(
    "username, password, expected_result, required_count",
    login_test_data
)
def test_login_scenarios(
    login_page,
    page,
    username,
    password,
    expected_result,
    required_count
):

    # Step 1: Enter login credentials
    login_page.login(username, password)

    # Step 2: Verify expected result
    if expected_result == "success":

        expect(page).to_have_url(
            "https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index"
        )

    elif expected_result == "invalid":

        expect(
            page.get_by_text("Invalid credentials")
        ).to_be_visible()

    elif expected_result == "required":

        expect(
            page.get_by_text("Required")
        ).to_have_count(required_count)
