import unittest
import sys
import re
import os
from datetime import date
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

import db_connect as db # type: ignore


clean_spaces = lambda string: re.sub(r"\s+", "", string)

class TestDbConnect(unittest.TestCase):
    def setUp(self):
        """Tests dbTable class instantiation."""
        print("\nRunning setUp method...")
        self.dbTable1 = db.dbTable( "customers" )
        self.dbTable2 = db.dbTable( "orders" )
        self.dbTable3 = db.dbTable( "customer_order" )

    def tearDown(self):
        print("Running tearDown method...")
   
    def test_get_col_count(self):
        """Tests dbTable class get_col_count method."""
        print("Running get_info...")
        self.assertEqual(self.dbTable1.get_col_count(), 6)
        self.assertEqual(self.dbTable2.get_col_count(), 7)
        self.assertEqual(self.dbTable3.get_col_count(), 4)
    
    def test_find_col(self):
        """Tests dbTable class find_col method."""
        print("Running find_col...")
        self.assertEqual(self.dbTable1.find_col("ph"), "phone")
        self.assertEqual(self.dbTable2.find_col("order"), "order_note")
        self.assertEqual(self.dbTable3.find_col("prod"), "product_id")

    def test_set_lastrow(self):
        """Tests dbTable class set_lastrow method."""
        print("Running set_lastrow...")
        check = self.dbTable1.get_lastrow()
        self.assertEqual(self.dbTable1.set_lastrow(), check)
        check = self.dbTable2.get_lastrow()
        self.assertEqual(self.dbTable2.set_lastrow(), check)
        check = self.dbTable3.get_lastrow()
        self.assertEqual(self.dbTable3.set_lastrow(), check)
            
    def test_insert_to_table(self):
        """Tests dbTable class get_col_count method."""
        print("Running insert_to_table...")
        lastrow = self.dbTable1.get_lastrow()
        values = (self.dbTable1.get_lastrow()+1, "Sally", "Hansen", "2334667892", "sally.h25@gmail.com", "24 starview dr") # phone must be unique
        self.assertEqual(self.dbTable1.insert_to_table(values), lastrow + 1)
        lastrow = self.dbTable2.get_lastrow()
        values = (lastrow + 1, 1, "passcode to enter gate is 123", 5, date.today(), "756 Godbey Dr")
        self.assertEqual(self.dbTable2.insert_to_table(values), lastrow + 1)


if __name__=='__main__':
    unittest.main()