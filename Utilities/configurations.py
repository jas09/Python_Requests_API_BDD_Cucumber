import configparser
import mysql.connector
from mysql.connector import Error
def getConfig():
    config = configparser.ConfigParser()
    config.read('Utilities/properties.ini')
    return config

connect_config = {'user':getConfig()['SQL']['user'],
                  'password':getConfig()['SQL']['password'],
                  'database':getConfig()['SQL']['database'],
                  'host':getConfig()['SQL']['host']}

def getDBConnection():
    try:
        conn = mysql.connector.connect(**connect_config)
        if conn.is_connected():
            print("DB Connection Successful")
            return conn
    except Error as e:
        print(e)

def getQuery(query):
    conn = getDBConnection()
    cursor = conn.cursor()
    cursor.execute(query)
    row = cursor.fetchone()
    conn.close()
    return row
