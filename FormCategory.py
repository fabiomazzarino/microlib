#!/usr/bin/env python

import curses
import curses.textpad
import re

from configparser import ConfigParser
from curses import window

class FormCategory : 
    FIELDS = [
        ('Codigo:', 4), 
        ('Nome:', 20)
    ]

    FORM_EDITTITLE = 'Editar Categoria'
    FORM_NEWTITLE = 'Criar Categoria'

    FORM_WIDTH = 60
    FORM_HEIGHT = 10
    FORM_COLORPAIR = 15
    FORM_TEXTCOLORPAIR = 16
    FORM_TEXTSELCOLORPAIR = 17
    FORM_BUTTONCOLORPAIR = 18
    FORM_BUTTONREVCOLORPAIR = 19

    def __init__(self, parent: window, code: str = '', name: str = '') : 
        self.parent = parent
        self.code = code 
        self.name = name 

        if code == '' and name == '' : 
            self.title = self.FORM_NEWTITLE
        else : 
            self.title = self.FORM_EDITTITLE

        self.button = ''

        parentheight, parentwidth = self.parent.getmaxyx()

        self.maxlabel = len(max(self.FIELDS, key=lambda field: len(field[0]))[0])
        self.maxfield = max(self.FIELDS, key=lambda field: field[1])[1]

        self.formheight = 3 + len(self.FIELDS) * 2 + 2
        self.formwidth = 2 + self.maxlabel + 3 + self.maxfield + 2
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

        self.formwin.addstr(3, 2, f"{'Codigo:':>{self.maxlabel}}", self.formcolorpair)
        self.formwin.addstr(5, 2, f"{'Nome:':>{self.maxlabel}}", self.formcolorpair)

        self.codewin = curses.newwin(1, 4 + 1, self.formtop + 3, self.formleft + 1 + self.maxlabel + 2)
        self.codewin.bkgd(' ', self.formtextcolorpair)
        self.codetxt = curses.textpad.Textbox(self.codewin)

        self.namewin = curses.newwin(1, 20 + 1, self.formtop + 5, self.formleft + 1 + self.maxlabel + 2)
        self.namewin.bkgd(' ', self.formtextcolorpair)
        self.nametxt = curses.textpad.Textbox(self.namewin)

        if self.code :
            self.codewin.addstr(0, 0, self.code)
            self.codewin.move(0, len(self.code))

        if self.name :
            self.namewin.addstr(0, 0, self.name)
            self.namewin.move(0, len(self.name))

        self.formwin.refresh()
        self.codewin.refresh()
        self.namewin.refresh()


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

            self.codewin.bkgd(' ', self.formtextselcolorpair)
            self.codewin.refresh()
            code = self.codetxt.edit()
            self.codewin.bkgd(' ', self.formtextcolorpair)
            self.codewin.refresh()
            self.namewin.bkgd(' ', self.formtextselcolorpair)
            self.namewin.refresh()
            name = self.nametxt.edit()
            self.namewin.bkgd(' ', self.formtextcolorpair)
            self.namewin.refresh()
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
            self.code = re.sub(r'\D', '', code)
            self.name = name
            return True

        return False
      
                    
if __name__ == '__main__' : 
    pass


