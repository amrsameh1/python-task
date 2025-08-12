def chat_bot():
    # Basic data 
    user_data = {
        'name': None,
        'math_operations': {
            # i searched about lambda is like def add(a,b) and return answer but lambda in one line
            'add': lambda x, y: x + y,
            'subtract': lambda x, y: x - y,
            'multiply': lambda x, y: x * y,
            'divide': lambda x, y: x / y if y != 0 else "Cannot divide by zero"
        },
        'responses': {
            # some expected answers
            'hello': 'Hello! How can I help you today?',
            'hi': 'Hi there!',
            'how are you': "I'm just a bot, but thanks for asking!",
            'goodbye': 'Goodbye! Have a nice day!',
            'help': 'Available operations: add, subtract, multiply, divide\nExample: "add 5 3"'
        }
    }
    
    print("Welcome to Chat Bot:")
    print("For calculations, type: operation number1 number2")
    print("operations is : multiply or add or subtract or divide")
    print("Example: add 5 3")
    print("Type 'help' to see available commands")
    print("Type 'goodbye' to exit")
    
    # Ask for name at start
    if user_data['name'] is None:
        user_data['name'] = input("Bot: What's your name? ").strip()  # strip to remove extra distance
        print(f"Bot: Nice to meet you, {user_data['name']}!")
    
    while True:
        user_input = input(f"{user_data['name']}: ").strip().lower()  # lower to transformation captial letters to small
        
        if user_input == 'goodbye':
            print("Bot:", user_data['responses']['goodbye'])
            break
            
        if user_input == 'help':
            print("Bot:", user_data['responses']['help'])
            continue
            
        # Handle math operations
        # user input 3 parts : part one is operatin and part two is num1 and part three is num2
        parts = user_input.split()
        if len(parts) == 3 and parts[0] in user_data['math_operations']:
            operation = parts[0]
            try:
                x = float(parts[1])
                y = float(parts[2])
                result = user_data['math_operations'][operation](x, y)
                print(f"Bot: The result is {result}")
            except ValueError:
                print("Bot: Please enter valid numbers")
            except ZeroDivisionError:
                print("Bot: Cannot divide by zero")
            continue
            
        # Check for stored responses
        if user_input in user_data['responses']:
            print("Bot:", user_data['responses'][user_input])
        else:
            print("Bot: I didn't understand that. Type 'help' for available commands")

# Start the chat bot
chat_bot()
        
