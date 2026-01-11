import logging
import mysql.connector

import logging_setup



from contextlib import contextmanager


logger = logging_setup.getLogger('db_helper')

@contextmanager
def get_db_cursor(commit=False):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="NewPassword123!",
        database="expense_manager"
    )

    cursor = connection.cursor(dictionary=True)
    yield cursor
    if commit:
        connection.commit()
    print("Closing cursor")
    cursor.close()
    connection.close()


def fetch_all_records():
    logger.info("Fetching all records")
    query = "SELECT * from expenses"
    with get_db_cursor() as cursor:
        cursor.execute(query)
        expenses = cursor.fetchall()
        return expenses


def fetch_expenses_for_date(expense_date):
    logger.info("Fetching expenses for date: {}".format(expense_date))
    with get_db_cursor() as cursor:
        cursor.execute("SELECT * FROM expenses WHERE expense_date = %s", (expense_date,))
        expenses = cursor.fetchall()
        return expenses

def fetch_expenses_summary(start_date, end_date):
    logger.info(f"fetch_expenses_summary called with start: {start_date} end : {end_date}")
    with get_db_cursor() as cursor:
        cursor.execute(
            '''
            SELECT category, sum(amount) as total FROM expenses where expense_date >= %s and expense_date <= %s
            GROUP BY category;''',
            (start_date, end_date)
        )
        data = cursor.fetchall()
        return data


def insert_expense(expense_date, amount, category, notes):
    logger.info("Inserting expense: {}".format(expense_date))
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO expenses (expense_date, amount, category, notes) VALUES (%s, %s, %s, %s)",
            (expense_date, amount, category, notes)
        )


def delete_expenses_for_date(expense_date):
    logger.info("Deleting expenses for date: {}".format(expense_date))
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM expenses WHERE expense_date = %s", (expense_date,))




if __name__ == "__main__":
     fetch_all_records()
     fetch_expenses_for_date("2024-08-01")
#     insert_expense("2024-08-20", 300, "Food", "Panipuri")
#     delete_expenses_for_date("2024-08-20")
#     fetch_expenses_for_date("2024-08-20")