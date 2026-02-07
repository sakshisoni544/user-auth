import sqlite3
from werkzeug.security import check_password_hash
from flask import jsonify

connection = None
cursor = None
def connect_to_db():
    global connection, cursor
    connection = sqlite3.connect('users.db',check_same_thread=False)
    cursor = connection.cursor()
    cursor.execute('create table if not exists users (id integer primary key autoincrement not null, email text unique, password text, created_at text)')

def add_user(email, password):
    try:
     cursor.execute('insert into users (email, password) values(?, ?)', (email, password))
     connection.commit()
     return True
    except:
       return False
      

def allow_user(email, password):
    cursor.execute('select password from users where email = ?', (email,))
    row = cursor.fetchone()
    if row is None:
       return None
    db_password = row[0]
    if check_password_hash(db_password, password):
        return True
    else:
        return False
    
def get_all_users():
    query = 'select id, email from users'
    emails = []
    for data in cursor.execute(query):
         emails.append({'id': data[0], 'email': data[1]})
    return jsonify(emails)    
    
def get_one_user(id):
   cursor.execute('select email from users where id = ?', (id,))
   row = cursor.fetchone()
   if row is None:
      return None
   return {'id': id, 'email': row[0]}    
         
         

