import unittest
import sys
import re
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from CustomerClass import Customer # type: ignore


clean_spaces = lambda string: re.sub(r"\s+", "", string)

class TestCustomerClass(unittest.TestCase):
    def setUp(self):
        """Tests Customer class instantiation."""
        print("\nRunning setUp method...")
        self.customer1 = Customer( (1, "harry", "potter", "1111111111", "harry.potter@gmail.com", "4 privet dr") )
        self.customer2 = Customer( (2, "james", "stewart", "2134756890", "j.stewart20@hotmaile.com", "23 fieldview ave") )
        self.customer5 = Customer( (5, "Peter", "Pan", "9999999999", "ppan@yahoo.com", "100 Never Never Land") )

    def tearDown(self):
        print("Running tearDown method...")
    
    def test_get_info(self):
        """Tests Customer class get_info method."""
        print("Running get_info...")
        self.assertEqual(self.customer1.get_info(), ("harry", "potter", "111-111-1111", "harry.potter@gmail.com", "4 privet dr"))
        self.assertEqual(self.customer2.get_info(), ("james", "stewart", "213-475-6890", "j.stewart20@hotmaile.com", "23 fieldview ave"))
        self.assertEqual(self.customer5.get_info(), ("Peter", "Pan", "999-999-9999", "ppan@yahoo.com", "100 Never Never Land"))

    def test_print_info(self):
        """Tests Customer class print_info method."""
        print("Running print_info...")
        self.assertEqual(self.customer1.print_info(), print("First Name: harry\nLast Name: potter\nPhone Number: 111-111-1111\nEmail: harry.potter@gmail.com\nPhysical Address: 4 privet dr"))
        self.assertEqual(self.customer2.print_info(), print("First Name: james\nLast Name: stewart\nPhone Number: 213-475-6890\nEmail: j.stewart20@hotmaile.com\nPhysical Address: 23 fieldview ave"))
        self.assertEqual(self.customer5.print_info(), print("First Name: Peter\nLast Name: Pan\nPhone Number: 999-999-9999\nEmail: ppan@yahoo.com\nPhysical Address: 100 Never Never Land"))
    
    def test_format_phone(self):
        """Tests Customer class format_phone method."""
        print("Running format_phone...")
        self.assertEqual(self.customer1.format_phone("1234567890"), "123-456-7890")
        self.assertEqual(self.customer2.format_phone("2134756890"), "213-475-6890")
        self.assertEqual(self.customer5.format_phone("9999999999"), "999-999-9999")

if __name__=='__main__':
    unittest.main()