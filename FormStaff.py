#!/usr/bin/env python

import curses
import curses.textpad
import re

from configparser import ConfigParser
from curses import window

class FormStaff : 
    FIELDS = [
        ('Telefone:', 16), 
        ('Nome:', 40)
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

    def __init__(self, parent: window, phone: str = '', name: str = '') : 
        self.parent = parent
        self.phone = phone
        self.name = name

        if phone == '' and  name == '' : 
            self.title = 'Novo Editor'
        else : 
            self.title = 'Editar Editor'

        self.button = ''

        parentheight, parentwidth = self.parent.getmaxyx()

        self.maxlabel = len(max(self.FIELDS, key=lambda field: len(field[0]))[0])
        self.maxfield = max(self.FIELDS, key=lambda field: field[1])[1]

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

        self.formwin.addstr(3, 2, f"{'Telefone:':>{self.maxlabel}}", self.formcolorpair)
        self.formwin.addstr(5, 2, f"{'Nome:':>{self.maxlabel}}", self.formcolorpair)
        
        self.phonewin = curses.newwin(1, 16 + 1, self.formtop + 3, self.formleft + 1 + self.maxlabel + 2)
        self.phonewin.bkgd(' ', self.formtextcolorpair)
        self.phonetxt = curses.textpad.Textbox(self.phonewin)

        self.namewin = curses.newwin(1, 40 + 1, self.formtop + 5, self.formleft + 1 + self.maxlabel + 2)
        self.namewin.bkgd(' ', self.formtextcolorpair)
        self.nametxt = curses.textpad.Textbox(self.namewin)

        if self.phone : 
            self.phonewin.addstr(0, 0, self.phone)
            self.phonewin.move(0, len(self.phone))

        if self.name : 
            self.namewin.addstr(0, 0, self.name)
            self.namewin.move(0, len(self.name))

        self.formwin.refresh()
        self.phonewin.refresh()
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

            self.phonewin.bkgd(' ', self.formtextselcolorpair)
            self.phonewin.refresh()
            phone = self.phonetxt.edit()
            self.phonewin.bkgd(' ', self.formtextcolorpair)
            self.phonewin.refresh()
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
            self.phone = re.sub(r'\D', '', phone)
            self.name = name
            return True

        return False
      
                    
if __name__ == '__main__' : 
    pass


