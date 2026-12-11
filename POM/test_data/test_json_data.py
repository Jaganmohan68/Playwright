
import json


def test_json_login_data():

    # Step 1: Read the JSON file
    with open("POM/test_data/login_data.json", "r") as file:
        LOGIN_DATA = json.load(file)

    # Step 2: Access valid login data
    valid_username = LOGIN_DATA["valid_login"]["username"]
    valid_password = LOGIN_DATA["valid_login"]["password"]
    valid_expected = LOGIN_DATA["valid_login"]["expected"]

    # Step 3: Access invalid login data
    invalid_username = LOGIN_DATA["invalid_login"]["username"]
    invalid_password = LOGIN_DATA["invalid_login"]["password"]
    invalid_expected = LOGIN_DATA["invalid_login"]["expected"]

    # Step 4: Print the data
    print("\nValid Login Details")
    print("Username:", valid_username)
    print("Password:", valid_password)
    print("Expected:", valid_expected)

    print("\nInvalid Login Details")
    print("Username:", invalid_username)
    print("Password:", invalid_password)
    print("Expected:", invalid_expected)

    # Step 5: Verify using assertions
    assert valid_expected == "success"
    assert invalid_expected == "failure"

    assert valid_username == "admin"
    assert invalid_username == "user123"
