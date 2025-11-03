#!/usr/bin/env python

import sqlite3

from configparser import ConfigParser
from datetime import datetime
from sqlite3 import Cursor

from DBAccess import DBAccess

class DBWork (DBAccess) : 
    def __init__(self, config: ConfigParser) : 
        super().__init__(config)

    def create(self, code: str, title: str, author: str, coauthor: str, categoryid: int) : 
        qry = 'INSERT INTO work (code, title, author, coauthor, categoryid) VALUES (?, ?, ?, ?, ?)'
        self.execute(qry, (code, title, author, coauthor, categoryid))

    def list(self) -> list : 
        qry = 'SELECT id, code, title, author, coauthor, categoryid FROM work'
        return self.query(qry)

    def get(self, categoryid: int) : 
        qry = 'SELECT id, code, name FROM category WHERE id = ?'
        return self.query(qry, (categoryid, ))[0]

    def getByCode(self, code: str) : 
        qry = 'SELECT id, code, name FROM category WHERE phone = ?'
        return self.query(qry, (code, ))[0]

    def update(self, categoryid: int, code: str, name: str) :
        qry = 'UPDATE category SET code = ?, name = ? WHERE id = ?;'
        self.execute(qry, (code, name, categoryid))

    def delete(self, categoryid: int) : 
        qry = 'DELETE FROM category WHERE id = ?'
        self.execute(qry, (cateogryid, ))

if __name__ == '__main__' : 
    pass

