import csv
import os

# CSV file name
file_name = "contacts.csv"

# Check if file exists; if not, create it with headers
if not os.path.exists(file_name):
    with open(file_name, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Phone Number"])  # header row

# Function to validate name (letters and spaces only)
def valid_name(name):
    return name.replace(" ", "").isalpha()

# Function to validate phone number (digits only)
def valid_phone(phone):
    return phone.isdigit()

# Prompt user for valid name
while True:
    name = input("Enter name: ")
    if valid_name(name):
        break
    else:
        print("Invalid name! Please enter letters only.")

# Prompt user for valid phone number
while True:
    phone = input("Enter phone number: ")
    if valid_phone(phone):
        break
    else:
        print("Invalid phone number! Please enter digits only.")

# Append data to CSV
with open(file_name, "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([name, phone])

print(f"{name} with phone number {phone} has been saved to {file_name}!")
