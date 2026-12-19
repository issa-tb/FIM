import hashlib
import time
import datetime


def hash_gen(filename):

    try:
        with open(filename, "rb") as filename:
            data = filename.read()
            hash = hashlib.sha256(data).hexdigest()
            filename.close()

        return hash

    except FileNotFoundError:
        return "ERROR"


old_hash = hash_gen("message.txt")

ErrorMessage = False

while True:

    time.sleep(3)

    new_hash = hash_gen("message.txt")

    timestamp = datetime.datetime.now()

    if new_hash == "ERROR" and ErrorMessage == False:
        print("ERROR: File not found")
        print(f"TIMESTAMP: {timestamp}\n")
        old_hash = new_hash
        ErrorMessage = True
    elif old_hash != new_hash:
        if old_hash == "ERROR":
            print("ALERT: The file has been located")
        else:
            print("ALERT: The content of the file has been tampered with")
        print(f"TIMESTAMP: {timestamp}\n")
        old_hash = new_hash
        ErrorMessage = False
    else:
        continue