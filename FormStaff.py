#!/usr/bin/env python

import curses
import curses.textpad
import re

from configparser import ConfigParser
from curses import window

class FormStaff : 
    FIELDS = [
        ('phone', 'Telefone:', 16), 
        ('name', 'Nome:', 40)
    ]

    FORM_EDITTITLE = 'Editar Editor'
    FORM_NEWTITLE = 'Criar Editor'

    FORM_WIDTH = 60
    FORM_HEIGHT = 10
    FORM_COLORPAIR = 15
    FORM_TEXTCOLORPAIR = 16
    FORM_TEXTSELCOLORPAIR = 17
    FORM_BUTTONCOLORPAIR = 18
    FORM_BUTTONREVCOLORPAIR = 19

    def __init__(self, parent: window, data: dict = None) : 
        self.parent = parent
        self.data = data

        if self.data is None : 
            self.title = self.FORM_NEWTITLE
        else : 
            self.title = self.FORM_EDITTITLE

        self.button = ''

        self.fields = []

        parentheight, parentwidth = self.parent.getmaxyx()

        self.maxlabel = len(max(self.FIELDS, key=lambda field: len(field[1]))[1])
        self.maxfield = max(self.FIELDS, key=lambda field: field[2])[2]

        self.formheight = 3 + len(self.FIELDS) * 2 + 2
        self.formwidth = 2 + self.maxlabel + 2 + self.maxfield + 2
        self.formtop = (parentheight - self.formheight) // 2
        self.formleft = (parentwidth - self.formwidth) // 2

        self.formwin = curses.newwin(self.formheight, self.formwidth, self.formtop, self.formleft)
        self.formwin.clear()
        self.formwin.keypad(True)

        if curses.has_colors() : 
            curses.init_pair(self.FORM_COLORPAIR, curses.COLOR_WHITE, curses.COLOR_BLACK)
            curses.init_pair(self.FORM_TEXTCOLORPAIR, curses.COLOR_WHITE, curses.COLOR_BLACK)
            curses.init_pair(self.FORM_TEXTSELCOLORPAIR, curses.COLOR_BLACK, curses.COLOR_WHITE)
            curses.init_pair(self.FORM_BUTTONCOLORPAIR, curses.COLOR_WHITE, curses.COLOR_BLACK)
            curses.init_pair(self.FORM_BUTTONREVCOLORPAIR, curses.COLOR_BLACK, curses.COLOR_WHITE)

            self.formcolorpair = curses.color_pair(self.FORM_COLORPAIR)
            self.formtextcolorpair = curses.color_pair(self.FORM_TEXTCOLORPAIR)
            self.formtextselcolorpair = curses.color_pair(self.FORM_TEXTSELCOLORPAIR)
            self.formbuttoncolorpair = curses.color_pair(self.FORM_BUTTONCOLORPAIR)
            self.formbuttonrevcolorpair = curses.color_pair(self.FORM_BUTTONREVCOLORPAIR)


    def form(self) : 
        self.formwin.border(
            ord('|'), ord('|'), ord('-'), ord('-'), 
            ord('+'), ord('+'), ord('+'), ord('+')  
        )
        self.formwin.addstr(1, 1, f'{self.title:^{self.formwidth - 2}}', self.formcolorpair | curses.A_BOLD )


        for idx, field in enumerate(self.FIELDS) : 
            name, label, size = field
            ypos = 1 + (idx + 1) * 2
            fieldwin = curses.newwin(1, size + 1, self.formtop + ypos, self.formleft + 1 + self.maxlabel + 2)
            fieldwin.bkgd(' ', self.formtextcolorpair)
            fieldtxt = curses.textpad.Textbox(fieldwin)

            if self.data is not None and name in self.data : 
                fieldwin.addstr(0, 0, self.data[name])
                fieldwin.move(0, len(self.data[name]))

            fieldwin.refresh()

            self.formwin.addstr(ypos, 2, f'{label:>{self.maxlabel}}', self.formcolorpair)
            self.fields.append((name, fieldwin, fieldtxt))

        self.formwin.refresh()


    def buttons(self) : 
        okattr = self.formbuttoncolorpair
        cancelattr = self.formbuttoncolorpair

        if self.button == 'OK' : 
            okattr = self.formbuttonrevcolorpair
        elif self.button == 'CANCEL' : 
            cancelattr = self.formbuttonrevcolorpair

        strok = f"[{'OK':^10}]"
        strcancel = f"[{'CANCEL':^10}]"
        self.formwin.addstr(7, self.formwidth // 2 - 14, strok, okattr)
        self.formwin.addstr(7, self.formwidth // 2 + 2, strcancel, cancelattr)
        self.formwin.refresh()
        

    def run(self) -> bool : 
        self.form()
        while (True) : 
            self.buttons()

            data = dict()
            for field in self.fields : 
                name, fieldwin, fieldtxt = field
                fieldwin.bkgd(' ', self.formtextselcolorpair)
                fieldwin.refresh()
                data[name] = fieldtxt.edit()
                fieldwin.bkgd(' ', self.formtextcolorpair)
                fieldwin.refresh()

            self.button = 'OK'
                
            while(True) : 
                self.buttons()
                key = self.formwin.getch()
                if key == curses.KEY_RIGHT or key == curses.KEY_LEFT : 
                    if self.button == 'OK' : 
                        self.button = 'CANCEL' 
                    else : 
                       self.button = 'OK'

                elif key == curses.KEY_DOWN or key == curses.KEY_UP : 
                    self.button = ''
                    break

                elif key == curses.KEY_ENTER or key in [10, 13] :
                    break

            if self.button == 'OK' or self.button == 'CANCEL' : 
                break

        if self.button == 'OK' : 
            self.data = data
            return True

        return False
      
                    
if __name__ == '__main__' : 
    pass


