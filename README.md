# Water Delivery Management System

This is a command-line Python program for a water delivery store. It stores customer, order, and product information in a SQLite database and lets the user work with that data from the terminal.

This project is still in progress. The customer profile features work, but the order and product features aren't fully connected yet (see What's Next below).

## Overview

You can create, view, modify, and delete customer profiles from the terminal. I set up the program using the MVC (Model-View-Controller) design, so each part handles its own job. For example, the main view is kept separate and only handles what the main menu needs. That way, if I move the program to a GUI later, I won't have to untangle the view from the rest of the code.

## Features

- A `dbTable` class that builds SQL queries on the fly, so the same methods can search, insert, update, and delete on any table. Queries can have no `WHERE` clause or several, and can select specific columns or everything.
- User values are passed in as query parameters (`?`) instead of being added straight into the SQL string.
- Four related tables: `customers`, `orders`, `customer_order`, and `products`.
- The code is split into classes across multiple files instead of one long script.

## Requirements

- Python 3.10 or newer (the code uses `match` statements)
- `sqlite3`, which comes with Python

## How to Run

Direct into program folder:

```console
cd <repo-name>
```

Install the requirements:

```console
pip install -r requirements.txt
```

Then run the program from the `src` folder:

```console
cd src
python3 main_view.py
```

On Windows, use `python main_view.py`. The database file (`database.db`) gets created the first time you run it.

## How the Query Builder Works

The main search method is `search_table()` in [`db_connect.py`](src/db_connect.py). It takes the columns to select, the columns to filter by, and the values to filter with, then puts the query together:

```python
search_sql = sql_construct("s", search_cols)
where_sql = sql_construct("w", where_cols) if where_cols else ""
sql = f"SELECT {search_sql} FROM {self.__curr_table} {where_sql}".strip()
cursor.execute(sql, where_values)
```

`sql_construct()` and `sql_construct_delimit()` turn a tuple of column names into the right piece of SQL:

```python
sql_construct("w", ("id", "first_name"))   # "where id = ? and first_name = ?"
sql_construct("s", ("id", "first_name"))   # "id, first_name"
sql_construct("m", ("id", "first_name"))   # "id = ?, first_name = ?"
```

The insert, update, and delete methods use the same helpers, so a small set of functions works for every table.

### Program Flow

```mermaid
flowchart LR
    A([Terminal]) --> B{User Selection}
    B -->|Customer| C[Customer Info]
    C --> C1[Search / View]
    C --> C2[Add]
    C --> C3[Modify]
    C --> C4[Delete]
    C --> C5[Place Order]
    B -->|Delivery Person| D[Order Info]
    C5 --> D
    D --> D1[Search / View]
    D --> D2[Create]
    D --> D3[Modify]
    D --> D4[Delete]
    D --> D5[Get Customer]
    D5 --> C
```

## Project Structure

- `src/main_view.py` - starts the program and runs the terminal menus
- `src/db_connect.py` - database class and the functions that build the SQL queries
- `src/CustomerClass.py` - customer class
- `src/PromptClass.py` - user prompts and input
- `tests/` - unit tests
- `tests/imgs/` - screenshots from running the program

## Testing

I used doctests for the functions in [`PromptClass.py`](src/PromptClass.py) and unit tests for some of the classes in [`tests/`](tests/). Screenshots of the program running are in [`tests/imgs/`](tests/imgs/).

To run the unit tests:

```console
python3 -m unittest discover tests
```

## What's Next

The biggest piece left is connecting the menu choices to the actions behind them so the whole program flows from start to finish. After that, I'd like to:

- finish the order and product features
- export data from the database to a file
- build a GUI
- connect it to a map/GPS system so a delivery driver can see and navigate the day's routes
