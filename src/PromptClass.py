import db_connect as db
from CustomerClass import Customer
from datetime import date

END_WORD = ("BACK", "back", "-b")
PROMPT_END = "(BACK to go back): "

class UserPrompt:
    """
    A class used to represent a user-prompt object

    Attributes
    ----
    curr_selection : str
        current user selection from the prompt options
    customer_profile : tuple
        the currently instantiated object customer information
    curr_table : str
        the table associated with the currently selected option
    option_indexes : tuple
        the tuple of indexes of the currently selected options' next selectable options

    Methods
    ----
    get_curr_selection(self)
        this method gets curr_selection attribute
    get_option_indexes_string(self)
        this method gets the option indexes as a string
    set_curr_selection(self, new_input)
        this method sets the curr_selection attribute
    set_customer_profile(self, profile)
        this method sets the current instantiated customer object information
    set_curr_table(self)
        this method sets the table associated with the current selected prompt option
    set_options(self, new_options)
        this method sets the option_indexes attribute with the next selectable options
    prompt_constructor(self, tuple_index, tuple_input)
        this method constructs the prompt selection as a string to be printed or displayed
    print_prompt
        this method prints the constructed prompt string to the main function
    command_actions
        this method drives the interaction between the terminal input and the program actions
    """

    __prompt = ("Search for customer",
                "Create new customer info",
                "Modify customer information",
                "Delete customer information",
                "Create order",
                "Search customer orders",
                "Modify order",
                "Cancel Order",
                "Delete order"
                )

    def __init__(self, user_input: str) -> None:
        db.create_db()
        db.dbTable("products").build_products_table()
        self.set_curr_selection(user_input)
        self.set_options( (0, 1) )


    def get_curr_selection(self) -> str:
        """
        this method returns the curr_selection attribute

        Returns:
            str: The currently selected prompt option made by the user
        """
        return self.curr_selection
    

    def get_option_indexes_string(self) -> str:
        """
        this method constructs the option index tuple into a string

        Returns:
            str: The option indexes as a combined string delimited by ", "
        """
        output = tuple_to_string(self.option_indexes)
        return output


    def set_curr_selection(self, new_input: str) -> None:
        """
        stores user selection of option number choice as str in instantiated object
        
        Returns:
            None:
        """
        self.curr_selection = new_input
        self.set_curr_table()


    def set_customer_profile(self, profile: tuple) -> None:
        """
        this method finds a column name with a keyword

        Returns:
            None:
        """
        self.customer_profile = profile


    def set_curr_table(self) -> None:
        """
        this method sets the table associated with the currently selected user option

        Returns:
            None:
        """
        if self.curr_selection.isnumeric():
            if int(self.curr_selection) in (0, 1, 2, 3):
                self.curr_table = "customers"
            elif int(self.curr_selection) in (4, 5, 6, 7, 8):
                self.curr_table = "orders"


    def set_options(self, new_options: tuple) -> None:
        """
        this method set the next new options in the option_indexes attribute

        Returns:
            None:
        """
        self.option_indexes = new_options


    def prompt_constructor(self, tuple_index: tuple, tuple_input: tuple) -> str:
        """
        this method constructs an option prompt string using the next options and its indexes

        Returns:
            str: The option prompt displayed with its associated number
        """
        output = ""
        count = 0
        for i in tuple_index:
            if count == len(tuple_index) - 1:
                output += f"{i} - {tuple_input[i]}"
            else:
                output += f"{i} - {tuple_input[i]}\n"
            count += 1
        return output


    def print_order_prompt(self) -> tuple:
        # 5 gallon water delivery
        orders = ("5-gallon plastic", "5-gallon BPA Free", "5-gallon glass",
                  "3-gallon plastic", "3-gallon BPA Free", "3-gallon Glass")
        index = ()
        for i in range(len(orders)):
            index += (i,)
        
        return self.prompt_constructor(index, orders)


    def print_prompt(self) -> None:
        """
        this method prints out the constructed next option prompt

        Returns:
            None:
        """
        print(self.prompt_constructor(self.option_indexes, self.__prompt))
        print("What would you like to do? (STOP to end):")


    def command_actions(self) -> None:
        """
        this method controls the interaction between the terminal and the user

        Returns:
            None:
        """
        try:
            match int(self.curr_selection):
                case 0:
                    info = ""
                    while info not in END_WORD:
                        info = input(f"\nEnter customer's phone number to search for customer: \n{PROMPT_END}\n")
                        search = (clean_phone(info), )
                        table = db.dbTable(self.curr_table)
                        where_col = (table.find_col("ph"), )
                        # if len( table.search_table( ("*",), where_col, search ) ) > 0:
                        search_result = table.get_search_all( where_col, search )
                        if not(search_result == None):
                            profile = Customer(search_result)
                            self.set_customer_profile(profile.get_info())
                            profile.print_info()
                            self.set_options( (0, 1, 2, 3, 4, 5) )
                            break
                # if selection is 0 then need to direct flow of searching for customer info in db
                case 1: # inputs a new customer
                    # need to loop if user inputs incorrectly
                    table = db.dbTable(self.curr_table)
                    info = ""
                    delim = ","
                    while info not in END_WORD:
                        info = input(f"\nEnter customer information formatted as\n'First Name, Last Name, Phone Number, Email, Physical Address'\n{PROMPT_END}\n")
                        if len(info.split(delim))+1 == table.get_col_count():
                            try:
                                clean_info = tuple_clean(info, delim, 2)
                                id = str(table.get_lastrow()+1)
                                data = id + delim + clean_info
                                data_tuple = data.split(delim)
                                table.insert_to_table(data_tuple)
                                self.set_options( (0, 1) )
                                break
                            except ValueError as e:
                                print(e)
                    # if selection is 1 then need to direct flow
                case 4: # inputs a new currently set customer order
                    # create new customer info
                    info = ""
                    delim = ","
                    while info not in END_WORD:
                        info = input(f"\nWhat and how much would you like to order? (Pleaes enter a quantity and select a number)\nQuantity,\n{self.print_order_prompt()}\nin format [quantity, choice]: \n{PROMPT_END}\n")
                        table = db.dbTable(self.curr_table)
                        data_tuple = table.get_products()
                        print(data_tuple)
                        #table.insert_to_table(data_tuple)
                        self.set_options( (0, 1, 2, 3, 4, 5) )
                #case 5:
                #    while info not in END_WORD:
                #        search = input(f"\: \n{PROMPT_END}\n")
                #        where_col = (table.find_col("date"), )
                #        table = db.dbTable(self.curr_table)
                #        clean_search = tuple_clean(info, delim, 2)
                #        search_result = table.get_search_all( (where_col,), (clean_search,) )
                #        self.set_options( (0, 1, 2, 3, 4, 5) )
                case _:
                    print(f"Please enter a selection from options {self.get_option_indexes_string()} to do an action.\n")
        except ValueError:
            print(f"Please enter a selection from options {self.get_option_indexes_string()} to do an action.\n")



def tuple_to_string(tuple_input: tuple) -> str:
    """
    converts a tuple to a string using the delimiter ", "

    Examples:
        >>> tuple_to_string( ("first_name", "last_name") )
        'first_name, last_name'
        >>> tuple_to_string( (1,2,3,4) )
        '1, 2, 3, 4'
        >>> tuple_to_string(("id", 1, "email", 4))
        'id, 1, email, 4'

    Args:
        tuple_input (tuple): tuple value to be converted to str

    Returns:
        str: the string converted tuple
    """
    output = ""
    count = 0
    for i in tuple_input:
        if count == len(tuple_input) - 1:
            output += f"{i}"
        else:
            output += f"{i}, "
        count += 1
    return output


def clean_phone(input: str) -> str:
    """
    clean the phone number to make sure that only the numeric values are stored in the database

    Examples:
        >>> clean_phone( "000-000-0000" )
        '0000000000'
        >>> clean_phone( "absde" )
        Traceback (most recent call last):
            ...
        ValueError: Phone number is not 10 digits.
        >>> clean_phone( "12abcdefge" )
        Traceback (most recent call last):
            ...
        ValueError: Phone number is not 10 digits.

    Args:
        input (tuple): tuple value to be converted to str

    Returns:
        str: the string converted tuple
    """
    result = ""
    for i in input:
        if i.isnumeric():
            result += i

    if len(result) == 10:
        return result
    else:
        raise ValueError("Phone number is not 10 digits.")


def tuple_clean(input: str, delim: str, find_index: int):
    """
    converts the customer info tuple, cleans for the values to be stored into the database, and converts back to str

    Examples:
        >>> tuple_clean( "Maple, Lee, 000-000-0000, maple22@gmail.com, 759 crown ave", ",", 2 )
        'Maple,Lee,0000000000,Maple22@Gmail.Com,759 Crown Ave'
        >>> tuple_clean( "harry, potter, 111-111-1111, harrypotter@gmail.com, 4 privet dr", ",", 2 )
        'Harry,Potter,1111111111,Harrypotter@Gmail.Com,4 Privet Dr'
        >>> tuple_clean( "mike, scott, 1234567890, mikeyikes@hotmail.com, 56 godbey ave", ",", 2 )
        'Mike,Scott,1234567890,Mikeyikes@Hotmail.Com,56 Godbey Ave'

    Args:
        input (tuple): str value to be converted to tuple, cleaned and then converted back to str
        delim (str): delimiter to split str to tuple
        find_index (int): index of converted to tuple of phone

    Returns:
        str: the cleaned str
    """
    output = ""
    count = 0
    input_tuple = input.split(delim)
    for i in input_tuple:
        value = i.strip()
        if count == find_index:
            output += clean_phone(value) + delim
        elif count == len(input_tuple) - 1:
            output += value.title()
        else:
            output += value.title() + delim
        count += 1
    return output


# just running the file will automatically run doctest
if __name__ == "__main__":  # if doctest is not installed, comment out these lines
    import doctest

    doctest.testmod(verbose=True)
