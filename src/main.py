"""
This is the main entry point for the Todo application.
It initializes the application and runs the command-line interface.
"""
from src import cli

def main():
    """Main function to run the Todo application."""
    while True:
        cli.show_menu()

if __name__ == "__main__":
    main()
