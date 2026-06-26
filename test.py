# test.py
import sys

def main():
    print("--- VS Code Terminal Test ---")
    
    # Check if a command-line argument was provided
    if len(sys.argv) > 1:
        name = sys.argv[1]
        print(f"Hello, {name}! You passed this name directly from the terminal.")
    else:
        # If no argument, ask for input
        name = input("Enter your name: ")
        print(f"Nice to meet you, {name}! Your terminal is working perfectly.")

if __name__ == "__main__":
    main()