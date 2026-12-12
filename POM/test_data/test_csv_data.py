
import csv

with open("POM/test_data/login_data.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        print(row)
        