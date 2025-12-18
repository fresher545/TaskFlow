import sqlite3

# Подключение и курсор
connect = sqlite3.connect('database.sql');
cursor = connect.cursor()


cursor.execute('CREATE TABLE IF NOT EXISTS tasks(id INT AUTOINCREMENT PRIMARY KEY, name TEXT, description TEXT)');


connect.commit()