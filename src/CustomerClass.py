""" 
This file contains the Customer class.
"""

class Customer:
    """
    A class used to represent a customer object

    Attributes
    ----
    id : int
        customer_id - customer unique id in the JSON file
    first_name : str
        the first name of the customer to record the customer
    last_name : str
        the last name of the customer to record the customer
    phone : str
        the phone number of the customer for communication reasons and to identify the customer
    email : str
        the email address of the customer for communication reasons and to identify the customer
    profile_address : str
        the address that the customer would like to store and use on a recurring basis (optional)

    Methods
    ----
    get_info(self)
        this method gets the instantiated customer object's attributes
    set_first_name(self)
        this method is to set customer's first name
    set_last_name(self)
        this method is to set customer's last name
    set_phone(self)
        this method is to set customer's phone
    set_email(self)
        this method is to set customer's email
    set_profile_address(self, address)
        this method is to set customer's profile address
    """

    def __init__(self, input: tuple) -> None:
        """
        Constructor - creates new instances of customer
        Parameters:
            self - the current object that is instantiated
            first_name : str
                the first name of the customer to record the customer
            last_name : str
                the last name of the customer to record the customer
            phone : str
                the phone number of the customer for communication reasons and to identify the customer
            email : str
                the email address of the customer for communication reasons and to identify the customer
            profile_address : str
                the address of the customer to deliver the order to
            display : tuple
                a tuple of the all of the display label of instantiated customer object attributes
        """
        self.__id = input[0]
        self.__first_name = input[1]
        self.__last_name = input[2]
        self.__phone = self.format_phone(input[3])
        self.__email = input[4]
        self.__address = input[5]
        self.display = ("ID", "First Name", "Last Name", "Phone Number", "Email", "Physical Address")
        #self.__id = # if customer is found then pull info from database


    def get_info(self) -> tuple:
        """
        This method gets the instantiated customer's info

        Returns:
            tuple: The first name, last name, phone, email, address of the customer
        """
        # info = (self.__id, self.__first_name, self.__last_name, self.__phone, self.__email, self.__address)
        info = (self.__id, self.__first_name, self.__last_name, self.__phone, self.__email, self.__address)
        return info
    

    def print_info(self) -> None:
        """
        This method prints the instantiated customer object's display labels and associated attributes

        Returns:
            None:
        """
        count = 0
        output = ""
        for i in self.get_info():
            match count:
                case 1: 
                    output += f"\n{self.display[count]}: {i}\n"
                case 2:
                    output += f"{self.display[count]}: {i}\n"
                case 3:
                    output += f"{self.display[count]}: {i}\n"
                case 4:
                    output += f"{self.display[count]}: {i}\n"
                case 5:
                    output += f"{self.display[count]}: {i}\n"
            count += 1
        print(output)


    def format_phone(self, phone) -> str:
        """
        This method formats the phone attribute for display

        Returns:
            str: The phone number of the customer in a pretty format
        """
        return f"{phone[:3]}-{phone[3:6]}-{phone[6:]}"

    
    def set_name(self, new_first_name : str) -> None:
        """
        This method sets the customer's adjusted first name

        Args:
            new_first_name (str): the adjusted first name
        """
        self.__first_name = new_first_name


    def set_last_name(self, new_last_name : str) -> None:
        """
        This method sets the customer's adjusted last name

        Args:
            new_last_name (str): the adjusted last name
        """
        self.__last_name = new_last_name


    def set_phone(self, new_ph : str) -> None:
        """
        This method sets the customer's adjusted phone number

        Args:
            new_ph (str): the adjusted phone number
        """
        self.__phone = new_ph


    def set_email(self, new_email : str) -> None:
        """
        This method sets the customer's adjusted email

        Args:
            new_email (str): the adjusted email address
        """
        self.__email = new_email


    def set_profile_address(self, new_address : str) -> None:
        """
        This method sets the customer's adjusted profile address

        Args:
            new_address (str): the adjusted physical address
        """
        self.__address = new_address