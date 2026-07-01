import os
import queue

def register():
    print("Please register for the server:")
    while True:
        username = input("Enter a username (minimum 4 characters): ").strip()
        password = input("Enter a password (minimum 7 characters): ").strip()
        
        if len(username) < 4 or len(password) < 7:
            print("Username or password does not meet the minimum length requirements. Try again.")
        else:
            with open("login_details.txt", "a") as file:
                file.write(f"{username},{password}\n")
            print("Registration successful.")
            break

def login():
    attempts = 3
    with open("login_details.txt", "r") as file:
        login_details = [line.strip().split(',') for line in file]

    while attempts > 0:
        print("Please log in:")
        username = input("Username: ").strip()
        password = input("Password: ").strip()

        for saved_username, saved_password in login_details:
            if username == saved_username and password == saved_password:
                print("Login successful.")
                return True

        print("Incorrect username or password. Please try again.")
        attempts -= 1

    print("You have entered incorrect login details 3 times. Returning to the main menu.")
    return False

def find_file():
    try:
        filename = input("Enter the filename to search for: ").strip()
        if not filename:
            print("Filename cannot be empty.")
            return

        search_directory = '/'  # Starting search from the root directory
        found = search_file(search_directory, filename)
        if not found:
            print("File not found.")
    except PermissionError:
        print("Permission denied to access some directories.")
    except Exception as e:
        print(f"An error occurred: {e}")

def search_file(directory, filename):
    q = queue.Queue()
    q.put(directory)

    while not q.empty():
        current_dir = q.get()
        try:
            for item in os.listdir(current_dir):
                item_path = os.path.join(current_dir, item)
                if os.path.isfile(item_path) and item == filename:
                    print("File found at:", item_path)
                    return True
                elif os.path.isdir(item_path):
                    q.put(item_path)
        except PermissionError:
            print(f"Permission denied: {current_dir}")

    return False

def count_files_and_bytes():
    try:
        directory = input("Enter the directory to count files and bytes: ").strip()
        if not directory:
            print("Directory cannot be empty.")
            return

        file_count = 0
        total_bytes = 0

        q = queue.Queue()
        q.put(directory)

        while not q.empty():
            current_dir = q.get()
            try:
                for item in os.listdir(current_dir):
                    item_path = os.path.join(current_dir, item)
                    if os.path.isfile(item_path):
                        file_count += 1
                        total_bytes += os.path.getsize(item_path)
                    elif os.path.isdir(item_path):
                        q.put(item_path)
            except PermissionError:
                print(f"Permission denied: {current_dir}")

        print("Total number of files:", file_count)
        print("Total number of bytes used by all files:", total_bytes)
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    logged_in = False
    while True:
        print("\nWelcome to Security Suite:")
        print("1. Register")
        print("2. Login")
        print("3. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            register()
        elif choice == '2':
            logged_in = login()
        elif choice == '3':
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.")

        if logged_in:
            while True:
                print("\nWhat would you like to do?")
                print("1. Search for a file")
                print("2. Count files and bytes")
                print("3. Logout")

                inner_choice = input("Enter your choice: ").strip()

                if inner_choice == '1':
                    find_file()
                elif inner_choice == '2':
                    count_files_and_bytes()
                elif inner_choice == '3':
                    print("Logging out.")
                    logged_in = False
                    break
                else:
                    print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()