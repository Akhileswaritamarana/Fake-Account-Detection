import mysql.connector as my

print('Attempting to connect to MySQL using host=localhost, user=root, password="", database=fakeaccount')
try:
    conn = my.connect(host='localhost', user='root', password='', database='fakeaccount')
    cursor = conn.cursor()
    cursor.execute("SHOW TABLES")
    tables = cursor.fetchall()
    print('Tables in database:', tables)
    cursor.execute("SELECT * FROM user_details")
    rows = cursor.fetchall()
    if not rows:
        print('No rows found in user_details.')
    else:
        print('Rows in user_details:')
        for r in rows:
            print(r)
    cursor.close()
    conn.close()
except Exception as e:
    print('Error connecting/querying DB:', e)
