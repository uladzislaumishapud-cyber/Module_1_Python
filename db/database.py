import mysql.connector
from utils.config import DB_CONFIG


class Database:
    def __init__(self):
        self.conn = None

    def connect(self):
        self.conn = mysql.connector.connect(**DB_CONFIG)

    def run(self, query, params=None):
        cur = self.conn.cursor(dictionary=True)
        cur.execute(query, params or ())
        return cur.fetchall()

    def execute(self, query, params=None):
        cur = self.conn.cursor()
        cur.execute(query, params or ())
        self.conn.commit()

    def executemany(self, query, params_list):
        cur = self.conn.cursor()
        cur.executemany(query, params_list)
        self.conn.commit()
