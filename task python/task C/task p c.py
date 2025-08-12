import random
import string    # in this we found low and upper letters and number 

def generate_password(length=12):
    
    """Generate a strong random password"""
    # Define character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = '!@#$%^&*()_+-=[]{}|;:,.<>?'
    
    # Ensure password contains at least one of each type
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(symbols)
    ]
    
    # Fill the rest with random characters from all sets
    all_chars = lowercase + uppercase + digits + symbols
    password.extend(random.choice(all_chars) for _ in range(length - 4))
    
    # Shuffle to mix the character types in random type
    random.shuffle(password)
    
    return ''.join(password)

def validate_password(password):
    """Check if password meets strength requirements"""
    # any >>>>check all list when find any true return true for all list
    # c.islower - c.isupper ..... in string functions
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(not c.isalnum() for c in password)
    
    return has_lower and has_upper and has_digit and has_symbol

def main():
    print("Welcome to the Password Generator & Strength Checker")
    print("1. Create a custom password")
    print("2. Generate a random password")
    print("3. Check password strength")
    print("4. Exit")
    
    while True:
        choice = input("\nEnter your choice (1-4): ")
        
        if choice == '1':
            password = input("Enter your desired password (must include lowercase, uppercase, numbers & symbols): ")
            if validate_password(password):
                print(f"Password '{password}' is strong and valid.")
            else:
                print("Weak password. Must contain:")
                print("- Lowercase letters (a-z)")
                print("- Uppercase letters (A-Z)")
                print("- Numbers (0-9)")
                print("- Special symbols (!@#$...)")
        
        elif choice == '2':
            try:
                length = int(input("Enter password length (default 12): ") or 12)
                if length < 8:
                    print("Too short. Minimum recommended length is 8 characters.")
                    continue
                password = generate_password(length)
                print(f"Your generated password: {password}")
            except ValueError:
                print("Please enter a valid number for length.")
        
        elif choice == '3':
            password = input("Enter password to check: ")
            if validate_password(password):
                print("Strong password! Contains all required character types.")
            else:
                print("Weak password. Missing:")
                if not any(c.islower() for c in password):
                    print("- Lowercase letters")
                if not any(c.isupper() for c in password):
                    print("- Uppercase letters")
                if not any(c.isdigit() for c in password):
                    print("- Numbers")
                if not any(not c.isalnum() for c in password):
                    print("- Special symbols")
        
        elif choice == '4':
            print("Thank you for using the Password Generator. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()
