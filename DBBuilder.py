#!/usr/bin/env python

from configparser import ConfigParser
from datetime import datetime

from DBAccess import DBAccess
from DBStaff import DBStaff

class DBBuilder (DBAccess) : 
    def __init__(self, config: ConfigParser) : 
        super().__init__(config)


    def createTables(self) : 
        self.createTableReader()
        self.createTableStaff()
        self.createTableCategory()
        self.createTableWork()
        self.createTableCopy()
        self.createTableLoan()

        self.commit()


    def createTableReader(self) : 
        qry = """
            CREATE TABLE IF NOT EXISTS reader (
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                phone TEXT NOT NULL UNIQUE, 
                joined TEXT NOT NULL
            );
        """
        self.execute(qry)

    def createTableStaff(self) : 
        qry = """
            CREATE TABLE IF NOT EXISTS staff (
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                phone TEXT NOT NULL UNIQUE, 
                name TEXT, 
                joined TEXT NOT NULL
            );
        """
        self.execute(qry)

    def createTableCategory(self) : 
        qry = """
            CREATE TABLE IF NOT EXISTS category (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT NOT NULL UNIQUE
            );
        """
        self.execute(qry)

    def createTableWork(self) : 
        qry = """
            CREATE TABLE IF NOT EXISTS work (
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                code TEXT, 
                title TEXT NOT NULL, 
                author TEXT, 
                coauthor TEXT, 
                categoryid INTEGER, 
                FOREIGN KEY (categoryid) REFERENCES category(id)
            );
        """
        self.execute(qry)

    def createTableCopy(self) : 
        qry = """
            CREATE TABLE IF NOT EXISTS copy (
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                code TEXT, 
                workid INTEGER, 
                FOREIGN KEY (workid) REFERENCES work(id)
            );
        """
        self.execute(qry)

    def createTableLoan(self) : 
        qry = """
            CREATE TABLE IF NOT EXISTS loan (
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                copyid INTEGER NOT NULL, 
                readerid INTEGER NOT NULL, 
                checkout TEXT NOT NULL, 
                return TEXT, 
                FOREIGN KEY (copyid) REFERENCES copy(id), 
                FOREIGN KEY (readerid) REFERENCES reader(id)
            );
        """
        self.execute(qry)
        
    def createFirstStaff(self) : 
        phone = self.config['DATABASE']['DEFAULTSTAFFPHONE']
        name = self.config['DATABASE']['DEFAULTSTAFFNAME']

        dbstaff = DBStaff(self.config)
        dbstaff.create(phone, name)



if __name__ == '__main__' : 
    config = ConfigParser()
    config.read('microlib.ini')

    builder = DBBuilder(config)
    builder.connect()
    builder.createTables()
    builder.createFirstStaff()
    builder.disconnect()

