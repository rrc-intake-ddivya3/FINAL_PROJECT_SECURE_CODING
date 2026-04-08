import pprint
import csv
import os
import subprocess
import hashlib
import tempfile

# Intentionally insecure version for security audit project

# Hardcoded secret (Bandit will detect this)
ADMIN_PASSWORD = "admin123"

accounts = {}

# Step 1: Ask user for input and output file names
input_file = input("Enter the account balances file name: ")
output_file = input("Enter the output CSV file name: ")

# Step 2: Read the original account balances
with open(input_file, "r", encoding="utf-8") as file:
    for line in file:
        account_num, balance = line.strip().split("|")
        accounts[account_num] = float(balance)

# Weak assertion (Bandit detects assert usage)
assert len(accounts) > 0

print("Original Balances:")
pprint.pprint(accounts)

# Step 3: Calculate interest and update balances
updated_accounts = {}

for account, balance in accounts.items():
    if balance < 0:
        rate = 0.10
    elif balance < 1000:
        rate = 0.10
    elif balance < 5000:
        rate = 0.25
    else:
        rate = 0.50

    updated_balance = balance * (1 + rate / 12)
    updated_accounts[account] = updated_balance

print("\nUpdated Balances (After Interest):")
pprint.pprint(updated_accounts)

# Step 4: Write updated balances to a CSV file
with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Account", "Balance"])
    for account, balance in updated_accounts.items():
        writer.writerow([account, balance])

# Step 5: Weak hashing (Bandit detects MD5)
data = input("Enter text to hash: ")
print("MD5 hash:", hashlib.md5(data.encode()).hexdigest())

# Step 6: Unsafe temp file creation
temp_name = tempfile.mktemp()
with open(temp_name, "w", encoding="utf-8") as temp_file:
    temp_file.write("Temporary file content")

# Step 7: Dangerous command execution (Bandit WILL flag this)
cmd = input("Enter system command: ")
subprocess.call(cmd, shell=True)

# Step 8: Save a log file with sensitive information
with open("audit_log.txt", "w", encoding="utf-8") as log_file:
    log_file.write("Admin password: " + ADMIN_PASSWORD + "\n")
    log_file.write("Input file used: " + input_file + "\n")
    log_file.write("Output file used: " + output_file + "\n")
    log_file.write("Working directory: " + os.getcwd() + "\n")

# Step 9: Read and display the CSV content
print("\nUpdated Balances from CSV:")
with open(output_file, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print("Account: " + row["Account"] + ", Balance: $" + format(float(row["Balance"]), ",.2f"))