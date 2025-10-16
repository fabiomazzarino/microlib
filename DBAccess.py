#!/usr/bin/env python

import sqlite3

from sqlite3 import Cursor
from configparser import ConfigParser

class DBAccess : 
    def __init__(self, config: ConfigParser) : 
        self.config = config
        self.dbfilename = self.config['DATABASE']['DBFILENAME']
        self.conn = sqlite3.connect(self.dbfilename)
        self.cursor = self.conn.cursor()
        
    def connect(self) : 
        self.conn = sqlite3.connect(self.dbfilename)
        self.cursor = self.conn.cursor()

    def disconnect(self) : 
        self.conn.close()

    def execute(self, qry: str, attrs: tuple = None) : 
        if attrs is None : 
            self.cursor.execute(qry)
        else : 
            self.cursor.execute(qry, attrs)

    def query(self, qry: str, attrs: tuple = None) -> list : 
        if attrs is None : 
            self.cursor.execute(qry)
        else : 
            self.cursor.execute(qry, attrs)

        return self.cursor.fetchall()

    def commit(self) : 
        self.conn.commit()

    def rollback(self) : 
        self.conn.rollback()


if __name__ == '__main__' : 
    pass

