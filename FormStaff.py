#!/usr/bin/env python

from curses import window

from FormBase import FormBase

class FormStaff (FormBase): 
    FIELDS = [
        ('phone', 'Telefone:', 16), 
        ('name', 'Nome:', 40)
    ]

    def __init__(self, parent: window, data: dict = None) : 
        super().__init__(parent, data)
     
                    
if __name__ == '__main__' : 
    pass


