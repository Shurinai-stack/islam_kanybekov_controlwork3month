import sqlite3
from db import queries
from config import path_db


def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.CREATE_TABLE_LISTBUY)
    print("База данных подключена!")
    conn.commit()
    conn.close()


def add_list(item_name, quantity=1):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.INSERT_PRODUCT, (item_name, quantity))
    conn.commit()
    list_id = cursor.lastrowid
    conn.close()
    return list_id


def get_list(filter_type):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    ft = (filter_type or "").lower()
    if ft == 'bought':
        cursor.execute(queries.SELECT_PRODUCT_BOUGHT)
    elif ft == 'nonbought':
        cursor.execute(queries.SELECT_PRODUCT_NONBOUGHT)
    else:
        cursor.execute(queries.SELECT_PRODUCT)

    listbuy = cursor.fetchall()
    conn.close()
    return listbuy

def delete_list(list_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.DELETE_PRODUCT, (list_id,))
    conn.commit()
    conn.close()

def update_list(list_id, bought):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.UPDATE_PRODUCT, (bought, list_id))
    conn.commit()
    conn.close()


