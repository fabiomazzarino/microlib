#!/usr/bin/env python

from curses import window

from FormBase import FormBase

class FormReader (FormBase) : 
    FIELDS = [
        ('phone', 'Telefone:', 16)
    ]

    def __init__(self, parent: window, data: dict = None) : 
        super().__init__(parent, data)


if __name__ == '__main__' : 
    pass


