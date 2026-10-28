"""
This file contains a class used to represent database connection and interaction along with some general functions used for the database

https://sebastianraschka.com/Articles/2014_sqlite_in_python_tutorial.html
https://www.sqlitetutorial.net/sqlite-python/
"""

import sqlite3


class dbTable:
    """
    A class used to represent a database table

    Attributes
    ----
    database file : str
        filepath of the database
    current table : str
        the current table that is selected
    columns : str
        the database columns associated with the current selected table
    last row id : int
        the last row id of the current selected table
        
    Methods
    ----
    get_col_count(self)
        this method gets the column count of the selected table
    find_col(self, keyword)
        this method finds a column name with a provided argument for the keyword search
    set_lastrow(self)
        this method sets the last row id in the last row id attribute
    get_lastrow(self)
        this method gets the last row id attribute
    search_table(self, search_cols, where_cols, where_values)
        this method queries the currently selected table with the arguments provided using the sql select statement
    insert_to_table(self, insert_values)
        this method creates new rows and inserts into the currently seleted table
    modify_table(self, modify_type, where_cols, where_values, select_cols, update_values)
        this method updates the currently selected table with the arguments provided
    """


    __tables = {"customers": {"id", "first_name", "last_name", "phone", "email", "address"},
                "orders": {"id", "customer_id", "order_note", "delivery_date", "delivery_address", "canceled"},
                "customer_order": {"id", "order_id", "product_id", "product_qty"},
                "products": {"id", "product_desc", "size", "size_label"}
                }
     
    def __init__(self, table_name) -> None:
        """
        Constructor - creates new instances of currently selected database table to do sql query on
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
        self.__db = "database.db"
        self.set_curr_table(table_name)
        self.__cols = self.__tables[table_name]
        self.set_lastrow()

    def get_col_count(self) -> int:
        """
        this method gets the column count of the selected table

        Returns:
            int: The count of columns in the table
        """
        return len(self.__cols)
    
    def get_search_all(self, where_colnames = (), search_by = ()) -> tuple:
        try:
            return self.search_table( ("*",), where_colnames, search_by )[0]
        except IndexError:
            print("0 rows returned.\n")


    def find_col(self, keyword: str) -> str:
        """
        this method finds a column name with a keyword

        Returns:
            str: The matched column name
        """
        for col in self.__cols:
            if keyword in col:
                return col


    def set_curr_table(self, table):
        """
        this method sets the __curr_table attribute

        Returns:
            None:
        """
        self.__curr_table = table


    def set_lastrow(self) -> None:
        """
        this method sets the last row id in the last row id attribute

        Returns:
            None:
        """
        select = ("max(id)",)
        try:
            self.last_row_id = self.search_table( select )[0][0]
        except (TypeError, IndexError):
            self.last_row_id = 0


    def get_lastrow(self) -> int:
        """
        this method gets the last row id attribute

        Returns:
            int: The last row id of the currently selected table
        """
        self.set_lastrow()
        if not self.last_row_id:
            return 0
        else:
            return self.last_row_id


    def build_products_table(self) -> None:
        """
        fills the products table

        Returns:
            None:
        """
        if self.get_col_count() == 0:
            # "id", "product_desc", "size" "size_label"
            self.insert_to_table( (1, "Plastic Bottle", 5, "Gal") )
            self.insert_to_table( (2, "Plastic Bottle", 3, "Gal") )
            self.insert_to_table( (3, "BPA Free Bottle", 5, "Gal") )
            self.insert_to_table( (4, "BPA Free Bottle", 3, "Gal") )
            self.insert_to_table( (5, "Glass Bottle", 5, "Gal") )
            self.insert_to_table( (6, "Glass Bottle", 3, "Gal") )

    def get_products(self):
        self.__curr_table = "products"
        return self.get_search_all()


    def search_table(self, search_cols: tuple = ("*", ), where_cols: tuple = (), where_values: tuple = ()) -> tuple:
        """
        dynamic search function that allows querying of all tables in database

        Examples:
            >>> search_table( ("first_name", "last_name"), ("id",), (1,) )
            '("Mary", "Lee")'
            >>> search_table( (), ("id",), (1,) )
            '("Mary", "Lee", "0000000000", "Mary22@Gmail.Com", "759 Crown Ave")'
            >>> search_table(("first_name", "last_name", "email"), ("phone",), ("0000000000",))
            '("Mary", "Lee", "Mary22@Gmail.Com")'
            >>> search_table()
            '("Mary", "Lee", "0000000000", "Mary22@Gmail.Com", "759 Crown Ave")'

        Args:
            search_cols (tuple): select columns to split and construct final query with
            where_cols (tuple): where columns to split and construct final query with
            where_values (tuple): where values to search select query by

        Returns:
            tuple: the row result(s) form the selected query
        """
        search_sql = sql_construct("s", search_cols)

        if len(where_cols) == 0:
            where_sql = ""
        else:
            where_sql = sql_construct("w", where_cols)
        
        sql = f"SELECT {search_sql} FROM {self.__curr_table} {where_sql}".strip()
        
        try:
            with sqlite3.connect(self.__db) as conn:
            # interact with database
                cursor = conn.cursor()
                cursor.execute(sql, where_values)
                rows = cursor.fetchall() # returns a list of tuples
                #fetchone()
                #fetchmany()
                return rows
                #for row in rows:
                #    print(row)
        except sqlite3.Error as e:
            print(f"sqlite3 Error: {e}")


    def insert_to_table(self, insert_values: tuple) -> int:
        """
        insert row into currently selected table

        Examples:
            >>> insert_to_table( ("Mary", "Lee", "0000000000", "Mary22@Gmail.Com", "759 Crown Ave") )
            '1'
            >>> insert_to_table( ("Harry", "Potter", "1234567890", "harry.potter@Gmail.Com", "4 Privet Dr") )
            '2'
            >>> insert_to_table( ("Sam", "Smith", "2134569855", "sean5smith@gmail.com", "543 Ghould St") )
            '3'
            
        Args:
            insert_values (tuple): the values to insert into table to create a new row

        Returns:
            str: return last row id after new row inserted
        """
        # need to construct sql query based on which table is being inserted into
        sql_tuple = ("?",) * len(insert_values)
        sql_string = sql_construct("s", sql_tuple) # ?,?,? - need to store how many questions marks I need based on table
        sql = f"INSERT INTO {self.__curr_table} VALUES({sql_string})"

        try:
            with sqlite3.connect(self.__db) as conn:
                # interact with database
                cursor = conn.cursor()
                cursor.execute(sql, insert_values)
                conn.commit()
                self.set_lastrow()
        except sqlite3.Error as e:
            print(f"sqlite3 Error: {e}")
        
        return self.get_lastrow()


    def modify_table(self, modify_type: str, where_cols:tuple, where_values: tuple, select_cols: tuple = (), update_values: tuple = ()) -> tuple:
        """
        insert row into or delete row from current table

        Examples:
            >>> modify_table( "d", ("id",), (1,) )
            'Delete Successful'
            >>> modify_table("m", ("id",), (1,), ("first_name", "last_name"), ("Hanna", "Park") )
            'Update Successful'
            >>> modify_table("m", ("id",), (1,), ("first_name", "phone"), ("Hanna", "1111111111") )
            'Update Successful'
        Args:
            modify_type (str): flag to determine if the function will execute modify or delete function
            where_cols (tuple): where columns to select which row(s) to modify or delete
            where_values (tuple): the where values that will specify the where statement to select row(s)
            select_cols (tuple): the specific columns selected to make the update to
            update_values (tuple): the values to update the rows with

        Returns:
            str: "{Update or Delete} Successful"
        """
        # need to construct sql query based on which table is being inserted into
        where_sql = sql_construct("w", where_cols)
        sql_string = sql_construct("m", select_cols)
            
        if modify_type == "d":
            result_string = "Delete"
            sql = f"DELETE FROM {self.__curr_table} {where_sql}"
        elif modify_type == "m":
            result_string = "Update"
            sql = f"UPDATE {self.__curr_table} SET {sql_string} {where_sql}"

        for i in where_values:
            update_values += (i,)
        
        try:
            with sqlite3.connect(self.__db) as conn:
                # interact with database
                cursor = conn.cursor()
                cursor.execute(sql, update_values)
                conn.commit()
                if modify_type == "d":
                     self.set_lastrow()
                return f"{result_string} Successful"
        except sqlite3.OperationalError as e:
            print(f"sqlite3 Error: {e}")


def create_db() -> None:
    """
    creates database in sqllite if application's database is not there
    """
    sql = (
                """CREATE TABLE IF NOT EXISTS customers (
                    id INTEGER PRIMARY KEY,
                    first_name TEXT NOT NULL,
                    last_name TEXT NOT NULL,
                    phone TEXT NOT NULL,
                    email TEXT NOT NULL,
                    address TEXT
                    );""",
                    # deliverer_id TEXT NOT NULL,
                """CREATE TABLE IF NOT EXISTS orders (
                    id INTEGER PRIMARY KEY,
                    customer_id INTEGER NOT NULL,
                    order_note TEXT,
                    delivery_date DATE NOT NULL,
                    delivery_address TEXT NOT NULL,
                    canceled TEXT,
                    FOREIGN KEY (customer_id)
                        REFERENCES customers (id)
                    );""",

                """CREATE TABLE IF NOT EXISTS customer_order (
                    id INTEGER PRIMARY KEY,
                    order_id INTEGER NOT NULL,
                    product_id INTEGER NOT NULL,
                    product_qty INTEGER NOT NULL,
                    FOREIGN KEY (order_id)
                        REFERENCES orders (id)
                    );""",

                """CREATE TABLE IF NOT EXISTS products (
                    id INTEGER PRIMARY KEY,
                    product_desc TEXT,
                    size INTEGER,
                    size_label TEXT
                    );"""
        )

    try:
        with sqlite3.connect("database.db") as conn:
            # interact with database
            cursor = conn.cursor()

            for statement in sql:
                cursor.execute(statement)

            conn.commit()
            print(f"Opened SQLite database with version {sqlite3.sqlite_version} successfully.")
    except sqlite3.OperationalError as e:
        print("Failed to open database:", e)


def sql_construct_delimit(index: int, sql: str, delimit: str, end_delimit: str = "") -> str:
    """
    Dynamic construct adding delimiter to select or where portion of statement

    Examples:
        >>> sql_construct_delimit( 2, "id", "= ? and", "= ?")
        'id = ? and'
        >>> sql_construct_delimit( 1, "first_name", ",", "" )
        'first_name'
        >>> sql_construct_delimit(3, "phone", "= ?, ", "= ?"  )
        'phone = ?'
    Args:
        index (int): index from the loop to check if need to use the end_delimit or the delimit
        sql (str): sql string that was split form the tuple
        delimit (str): the delimiter for constructing the sql statement
        end_delimit (str): the end delimiter for ending the sql statement

    Returns:
        str: returns the constructed sql piece
    """
    result = ""
    if index > 1:
            result += f"{sql} {delimit} "
    else:
            result += f"{sql} {end_delimit}"
    return result
    

def sql_construct(construct_type: str, sql_tuple: tuple) -> str:
    """
    constructs additional strings to complete sql statements

    Examples:
        >>> sql_construct( "w", ("id", "first_name", "last_name") )
        "where id = ? and first_name = ? and last_name = ?"
        >>> sql_construct( "s", ("id", "first_name", "last_name") )
        'id, first_name, last_name'
        >>> sql_construct("m", ("id", "first_name", "last_name") )
        'id = ?, first_name = ?, last_name = ?'
    Args:
        index (int): index from the loop to check if need to use the end_delimit or the delimit
        sql (str): sql string that was split form the tuple
        delimit (str): the delimiter for constructing the sql statement
        end_delimit (str): the end delimiter for ending the sql statement

    Returns:
        str: returns the combined constructed sql pieces
    """
    match construct_type:
        # for select query
        case "w": # where statement
                result = "where "
                first_delimit = "= ? and"
                end_delimit = "= ?"
        case "s": # select statement
                result = ""
                first_delimit = ","
                end_delimit = ""
        # for modify query
        case "m": # update statement
            result = ""
            first_delimit = "= ?,"
            end_delimit = "= ?"

    count = len(sql_tuple)
    for sql_piece in sql_tuple:
            piece = str(sql_piece)
            result += sql_construct_delimit(count, piece, first_delimit, end_delimit)
            count -= 1
    return result



