CREATE_TABLE_LISTBUY = """
    CREATE TABLE IF NOT EXISTS listbuy (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        list TEXT NOT NULL,
        quantity INTEGER DEFAULT 1,
        bought INTEGER DEFAULT 0
    )
"""

INSERT_PRODUCT = 'INSERT INTO listbuy (list, quantity) VALUES (?, ?)'

SELECT_PRODUCT = 'SELECT id, list, quantity, bought FROM listbuy'

SELECT_PRODUCT_BOUGHT = 'SELECT id, list, quantity, bought FROM listbuy WHERE bought = 1'

SELECT_PRODUCT_NONBOUGHT = 'SELECT id, list, quantity, bought FROM listbuy WHERE bought = 0'

UPDATE_PRODUCT = 'UPDATE listbuy SET bought = ? WHERE id = ?'

DELETE_PRODUCT = "DELETE FROM listbuy WHERE id = ?"
