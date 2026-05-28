import os
import shutil
import csv

# Writing into text file
try:
    file = open("sample.txt", "w")
    file.write("Hello Python")
    file.close()

    print("Text file created")

except Exception as e:
    print(e)

# Reading text file
try:
    file = open("sample.txt", "r")
    print(file.read())
    file.close()

except Exception as e:
    print(e)

# CSV file creation
try:
    data = [
        ["ID", "Name"],
        [1, "Rahul"],
        [2, "Sneha"]
    ]

    with open("students.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(data)

    print("CSV file created")

except Exception as e:
    print(e)

# Rename file
try:
    os.rename("sample.txt", "new_sample.txt")
    print("File renamed")

except Exception as e:
    print(e)

# Create folder and move file
try:
    if not os.path.exists("Backup"):
        os.mkdir("Backup")

    shutil.move("new_sample.txt", "Backup/new_sample.txt")

    print("File moved")

except Exception as e:
    print(e)

# Delete csv file
try:
    os.remove("students.csv")
    print("CSV deleted")

except Exception as e:
    print(e)
