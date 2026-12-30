remaining_tries = 3

while remaining_tries > 0:
    document_name = input(f"Enter file name ({remaining_tries} attempts remaining): ")

    try:
        with open(document_name, "r") as document:
            print(document.read())
            break

    except FileNotFoundError:
        print("Error: File not found.")
        remaining_tries -= 1

else:
    print("Access denied.")
