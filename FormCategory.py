#!/usr/bin/env python

from curses import window

from FormBase import FormBase

class FormCategory (FormBase) : 
    FIELDS = [
        ('code', 'Codigo:', 4), 
        ('name', 'Nome:', 20)
    ]

    def __init__(self, parent: window, data : dict = None) : 
        super().__init__(parent, data)


if __name__ == '__main__' : 
    pass


