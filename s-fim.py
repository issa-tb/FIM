import hashlib
import time
import datetime


def hash_gen(file):

    try:
        with open(file, "rb") as filename:
            data = filename.read()
            hash = hashlib.sha256(data).hexdigest()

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
        older_hash = old_hash
        old_hash = new_hash
        ErrorMessage = True

    elif old_hash != new_hash:
        if old_hash == "ERROR":
            print("ALERT: The file has been located")
            if older_hash == new_hash:
                print("ALERT: The contents of the file are the same since it was last located")
            else:
                print("ALERT: The contents of the file have been tampered with since it was last located")
        else:
            print("ALERT: The content of the file has been tampered with")
        print(f"TIMESTAMP: {timestamp}\n")
        old_hash = new_hash
        ErrorMessage = False

    else:
        continue