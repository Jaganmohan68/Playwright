
from openpyxl import load_workbook


def test_excel_data():

    # Step 1: Load Excel workbook
    workbook = load_workbook(
        "POM/test_data/login_data.xlsx"
    )

    # Step 2: Select worksheet
    sheet = workbook["Sheet1"]

    # Step 3: Verify column headers
    headers = [
        sheet.cell(row=1, column=col).value
        for col in range(1, 4)
    ]

    assert headers == ["username", "password", "expected"]

    # Step 4: Initialize counter
    total_records = 0

    # Step 5: Read Excel records
    for row in sheet.iter_rows(min_row=2, values_only=True):

        username = row[0]
        password = row[1]
        expected = row[2]

        total_records += 1

        print("\n------------------------------")
        print("Test Scenario:", total_records)
        print("Username:", username)
        print("Password:", password)
        print("Expected Result:", expected)

        # Step 6: Validate records
        assert expected is not None
        assert expected in [
            "success",
            "failure",
            "validation_error"
        ]

    # Step 7: Verify total records
    print("\nTotal Test Records:", total_records)

    assert total_records == 15

    workbook.close()
