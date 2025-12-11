def main():
    print("Welcome to Python!")
    print("This script demonstrates some basic Python concepts.")

    # Variables
    message = "Hello, world!"
    print(f"\nVariable 'message': {message}")

    # Loops
    print("\nCounting to 5:")
    for i in range(1, 6):
        print(i)

    # Functions
    def greet(name):
        return f"Hello, {name}!"

    print("\nFunction output:")
    print(greet("Student"))

if __name__ == "__main__":
    main()
