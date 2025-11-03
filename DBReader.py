#!/usr/bin/env python

import sqlite3

from configparser import ConfigParser
from datetime import datetime
from sqlite3 import Cursor

from DBAccess import DBAccess

class DBReader (DBAccess) : 
    def __init__(self, config: ConfigParser) : 
        super().__init__(config)

    def create(self, phone: str) : 
        timestamp = datetime.now().strftime('%Y-%m-%d.%H:%M:%S')
        qry = 'INSERT INTO reader (phone, joined) VALUES (?, ?)'
        self.execute(qry, (phone, timestamp))

    def list(self) -> list : 
        qry = 'SELECT id, phone, joined FROM reader;'
        return self.query(qry)

    def get(self, readerid: int) : 
        qry = 'SELECT id, phone, joined FROM reader WHERE id = ?'
        return self.query(qry, (readerid, ))[0]

    def getByPhone(self, phone: str) : 
        qry = 'SELECT id, phone, joined FROM reader WHERE phone = ?'
        return self.query(qry, (phone, ))[0]

    def update(self, readerid: int, phone: str) :
        qry = 'UPDATE reader SET phone = ? WHERE id = ?;'
        self.execute(qry, (phone, readerid))

    def delete(self, readerid: int) : 
        qry = 'DELETE FROM reader WHERE id = ?'
        self.execute(qry, (readerid, ))

if __name__ == '__main__' : 
    pass

