#!/usr/bin/env python

import sqlite3

from configparser import ConfigParser
from datetime import datetime
from sqlite3 import Cursor

from DBAccess import DBAccess

class DBStaff (DBAccess) : 
    def __init__(self, config: ConfigParser) : 
        super().__init__(config)

    def create(self, phone: str, name: str) : 
        timestamp = datetime.now().strftime('%Y-%m-%d.%H:%M:%S')
        qry = 'INSERT INTO staff (phone, name, joined) VALUES (?, ?, ?)'
        self.execute(qry, (phone, name, timestamp))

    def list(self) -> list : 
        qry = 'SELECT id, phone, name, joined FROM staff;'
        return self.query(qry)

    def get(self, staffid: int) : 
        qry = 'SELECT id, phone, name, joined FROM staff WHERE id = ?'
        return self.query(qry, (staffid, ))[0]

    def getByPhone(self, phone: str) : 
        qry = 'SELECT id, phone, name, joined FROM staff WHERE phone = ?'
        return self.query(qry, (phone, ))[0]

    def update(self, staffid: int, phone: str, name: str) :
        qry = 'UPDATE staff SET phone = ?, name = ? WHERE id = ?;'
        self.execute(qry, (phone, name, staffid))

    def delete(self, staffid: int) : 
        qry = 'DELETE FROM staff WHERE id = ?'
        self.execute(qry, (staffid, ))

if __name__ == '__main__' : 
    pass

