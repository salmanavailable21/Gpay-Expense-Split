import csv
with open("gpayproject.ipynb", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
        