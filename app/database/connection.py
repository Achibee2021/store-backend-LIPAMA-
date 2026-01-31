import mysql.connector
import os
from dotenv import load_dotenv
from pathlib import Path

# file path for the environement file
BASE_DIR = Path(__file__).resolve().parent.parent.parent
path = BASE_DIR / ".env"

# load the variable inside path
load_dotenv(dotenv_path=path)

print('successful load')
print('+'*15)

db_host = os.getenv('DB_HOST')
db_name = os.getenv('DB_NAME')
db_user = os.getenv('DB_USER')
db_pass = os.getenv('DB_PASSWORD')
db_port = os.getenv('DB_PORT')

#function to connect to the database

def connect_to_DB():
    try:
        return mysql.connector.connect(host=db_host,user=db_user,password=db_pass,
        database=db_name,port=db_port,use_pure=True)
    except mysql.connector.Error as e:
        return e
       

"""if __name__ == '__main__':
    mydb = connect_to_DB(db_host, db_name, db_user, db_pass, db_port)
    print(mydb)
    print('connected successfully')"""
