# ===============================================
# Author: Diya Das
# Date: 10-Nov-2025
# Project Title: Contact Book Management System
# ===============================================

import csv
import json
import os
from datetime import datetime

# File paths
CSV_FILE = "contacts.csv"
JSON_FILE = "contacts.json"
ERROR_LOG = "error_log.txt"

# ---------------------------------
# Task 1: Setup & Welcome Message
# --------------------------------

print(" Welcome to the Contact Book System ")
print("You can Add, View, Search, Update, Delete, Export (JSON), or Import contacts.\n")


# ------------------------------
# Helper Function: Log Errors
# ------------------------------
def log_error(operation, error_message):
    """Logs errors with timestamp to error_log.txt"""
    with open(ERROR_LOG, "a") as log:
        log.write(f"[{datetime.now()}] Operation: {operation} | Error: {error_message}\n")


# ------------------------------
# Helper Function: Load contacts from CSV
# ------------------------------
def load_contacts():
    contacts = []
    try:
        with open(CSV_FILE, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                contacts.append(row)
    except FileNotFoundError:
        print("⚠️ No existing contacts found. Starting fresh.")
    except Exception as e:
        log_error("Load Contacts", str(e))
    return contacts


# ------------------------------
# Task 2: Create and Save Contacts
# ------------------------------
def add_contact():
    try:
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email Address: ")

        contact = {"name": name, "phone": phone, "email": email}
        file_exists = os.path.isfile(CSV_FILE)

        with open(CSV_FILE, mode='a', newline='') as file:
            fieldnames = ["name", "phone", "email"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            if not file_exists:
                writer.writeheader()
            writer.writerow(contact)
        print(f"✅ Contact '{name}' added successfully!")
    except Exception as e:
        print("Error while saving contact.")
        log_error("Add Contact", str(e))


# ------------------------------
# Task 3: Read and Display Contacts
# ------------------------------
def view_contacts():
    try:
        with open(CSV_FILE, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            contacts = list(reader)
            if not contacts:
                print("⚠️ No contacts found!")
                return
            print("\n---- Contact List ----")
            print(f"{'Name':<15}{'Phone':<15}{'Email'}")
            print("-" * 40)
            for c in contacts:
                print(f"{c['name']:<15}{c['phone']:<15}{c['email']}")
            print("-" * 40)
    except FileNotFoundError:
        print(" No contact file found. Please add a contact first.")
        log_error("View Contacts", "FileNotFoundError")
    except Exception as e:
        log_error("View Contacts", str(e))


# ------------------------------
# Task 4: Search, Update, Delete
# ------------------------------
def search_contact():
    try:
        name = input("Enter name to search: ")
        found = False
        with open(CSV_FILE, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            for c in reader:
                if c['name'].lower() == name.lower():
                    print(f"Found: {c['name']} | {c['phone']} | {c['email']}")
                    found = True
                    break
        if not found:
            print("⚠️ No contact found with that name.")
    except FileNotFoundError:
        print("⚠️ Contact file missing. Add a contact first.")
        log_error("Search Contact", "FileNotFoundError")
    except Exception as e:
        log_error("Search Contact", str(e))


def update_contact():
    try:
        name = input("Enter the name of the contact to update: ")
        contacts = load_contacts()
        found = False
        for c in contacts:
            if c["name"].lower() == name.lower():
                print(f"Current Info: {c}")
                c["phone"] = input("Enter new phone number: ")
                c["email"] = input("Enter new email address: ")
                found = True
                break

        if found:
            with open(CSV_FILE, mode='w', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=["name", "phone", "email"])
                writer.writeheader()
                writer.writerows(contacts)
            print("✅ Contact updated successfully!")
        else:
            print("⚠️ Contact not found.")
    except Exception as e:
        log_error("Update Contact", str(e))


def delete_contact():
    try:
        name = input("Enter the name of the contact to delete: ")
        contacts = load_contacts()
        new_contacts = [c for c in contacts if c["name"].lower() != name.lower()]

        if len(new_contacts) != len(contacts):
            with open(CSV_FILE, mode='w', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=["name", "phone", "email"])
                writer.writeheader()
                writer.writerows(new_contacts)
            print("🗑️ Contact deleted successfully!")
        else:
            print("⚠️ Contact not found.")
    except Exception as e:
        log_error("Delete Contact", str(e))


# ------------------------------
# Task 5: Save & Load Contacts in JSON
# ------------------------------
def export_to_json():
    try:
        contacts = load_contacts()
        if contacts:
            with open(JSON_FILE, "w") as json_file:
                json.dump(contacts, json_file, indent=4)
            print("✅ Contacts exported to contacts.json successfully!")
        else:
            print("⚠️ No contacts to export.")
    except Exception as e:
        log_error("Export JSON", str(e))


def import_from_json():
    try:
        with open(JSON_FILE, "r") as json_file:
            contacts = json.load(json_file)
            print("\n---- Contacts from JSON ----")
            print(f"{'Name':<15}{'Phone':<15}{'Email'}")
            print("-" * 40)
            for c in contacts:
                print(f"{c['name']:<15}{c['phone']:<15}{c['email']}")
            print("-" * 40)
    except FileNotFoundError:
        print(" JSON file not found. Please export first.")
        log_error("Import JSON", "FileNotFoundError")
    except Exception as e:
        log_error("Import JSON", str(e))


# ------------------------------
# Main Menu (Using if-else)
# ------------------------------
while True:
    print("\nChoose an operation:")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Export Contacts to JSON")
    print("7. Import Contacts from JSON")
    print("8. Exit")

    choice = input("Enter choice (1-8): ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        update_contact()
    elif choice == "5":
        delete_contact()
    elif choice == "6":
        export_to_json()
    elif choice == "7":
        import_from_json()
    elif choice == "8":
        print("Exiting Contact Book... Goodbye!")
        break
    else:
        print(" Invalid choice. Please try again.")
