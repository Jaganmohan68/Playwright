
from POM.test_data.test_data import LOGIN_DATA

def test_valid_login_data():

    username = LOGIN_DATA["valid_username"]
    password = LOGIN_DATA["valid_password"]

    print("Username:", username)
    print("Password:", password)

    assert username == "admin"
    assert password == "admin123"


def test_invalid_login_data():

    username = LOGIN_DATA["invalid_username"]
    password = LOGIN_DATA["invalid_password"]

    print("Username:", username)
    print("Password:", password)

    assert username == "user123"
    assert password == "wrong123"
