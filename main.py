try:
    username = input("Enter username: ")
    age = int(input("Enter age: "))

    with open("users.txt", "a") as file:
        file.write(f"{username} - {age}\n")

    print("\nSaved Users:")
    with open("users.txt", "r") as file:
        content = file.read()
        print(content)

except ValueError:
    print("Invalid Input. Age must be a number.")

except Exception as e:
    print (f"An error occurred: {e}")

else:
    print("User saved successfully!")

finally:
    print("System Complete.")