
from playwright.sync_api import expect

def test_ab_testing_navigation(page):

    print("\n===== TEST 3: A/B TESTING NAVIGATION =====")

    page.goto("https://the-internet.herokuapp.com/")

    link = page.get_by_role(
        "link",
        name="A/B Testing"
    )

    expect(link).to_be_visible()

    link.click()

    expect(page).to_have_url(
        "https://the-internet.herokuapp.com/abtest"
    )

    print("TEST 3 PASSED")


def test_add_remove_elements(page):

    print("\n===== TEST 4: ADD REMOVE ELEMENTS =====")

    page.goto(
        "https://the-internet.herokuapp.com/add_remove_elements/"
    )

    add_button = page.get_by_role(
        "button",
        name="Add Element"
    )

    add_button.click()

    delete_button = page.get_by_role(
        "button",
        name="Delete"
    )

    expect(delete_button).to_be_visible()

    print("TEST 4 PASSED")
