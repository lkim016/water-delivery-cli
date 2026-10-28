"""
Final: Water Delivery Program
===========================
Course:   CS 5001
Student:  Lori Kim

The "view" for main program - will be the location for starting the program and the terminal interaction

Combine all functionality of water delivery ordering/order adjustment for customer.

Small program that executes water delivery ordering, customer information storing, and other delivery implementation from a command line input.
Some Functionalities:
- create new customer profile - save current customer object into database
- view customer profile
- modify customer profile

"""
from PromptClass import UserPrompt
from CustomerClass import Customer

END_WORD = ("STOP", "stop", "-s")

def main() -> None:
    """
    Main function for the program.
    """
    args = "a"
    prompt = UserPrompt(args)
    while args not in END_WORD:
        prompt.print_prompt()
        args = input().strip()
        prompt.set_curr_selection(args)
        prompt.command_actions()

if __name__ == "__main__":
    main()

