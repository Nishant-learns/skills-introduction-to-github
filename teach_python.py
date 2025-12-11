def teach_python():
    print("Welcome to your first Python lesson!")
    print("\nLesson 1: Variables")
    print("Variables are like containers for storing data values.")
    variable_example = "I am a string"
    print(f"Example: variable_example = '{variable_example}'")

    print("\nLesson 2: Loops")
    print("Loops allow you to iterate over a sequence.")
    print("Example: for i in range(3): print(i)")
    for i in range(3):
        print(f"  Iteration {i}")

    print("\nLesson 3: Functions")
    print("Functions are blocks of code that only run when called.")
    print("You are currently running the 'teach_python' function!")

if __name__ == "__main__":
    teach_python()
