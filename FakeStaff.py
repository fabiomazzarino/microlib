#!/usr/bin/env python

from configparser import ConfigParser

from DBStaff import DBStaff

class FakeStaff : 
    def __init__(self, config: ConfigParser, filename: str) : 
        self.config = config
        self.filename = filename
        self.db = DBStaff(config)


    def generate(self) : 
        with open(self.filename, 'r') as file : 
            for staff in file : 
                name, phone = staff[:-1].split(';')
                self.db.create(phone, name)
                print(f'{phone} - {name}')
        self.db.commit()

    def deletelast(self) : 
        staffs = self.db.list()
        id, phone, name, joined = staffs[-1]
        print(id)
        self.db.delete(id)
        self.db.commit()


    def list(self) : 
        for staff in self.db.list() : 
            id, phone, name, joined = staff
            print(f'{id} {phone} {name} {joined}')



if __name__ == '__main__' : 
    config = ConfigParser()
    config.read('microlib.ini')

    fake = FakeStaff(config, 'fakedata/fakeusers.csv')
    # fake.generate()
    fake.deletelast()
    fake.list()
