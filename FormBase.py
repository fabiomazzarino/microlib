#!/usr/bin/env python

import curses
import curses.textpad
import re

from curses import window

class FormBase : 
    FIELDS = [
    ]

    FORM_EDITTITLE = 'Editar'
    FORM_NEWTITLE = 'Criar'

    FORM_COLORPAIR = 15
    FORM_TEXTCOLORPAIR = 16
    FORM_TEXTREVCOLORPAIR = 17
    FORM_BUTTONCOLORPAIR = 18
    FORM_BUTTONREVCOLORPAIR = 19

    FORM_COLORS = (curses.COLOR_WHITE, curses.COLOR_BLACK)
    FORM_TEXTCOLORS = (curses.COLOR_WHITE, curses.COLOR_BLACK)
    FORM_TEXTREVCOLORS = (curses.COLOR_BLACK, curses.COLOR_WHITE)
    FORM_BUTTONCOLORS = (curses.COLOR_WHITE, curses.COLOR_BLACK)
    FORM_BUTTONREVCOLORS = (curses.COLOR_BLACK, curses.COLOR_WHITE)
    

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
            curses.init_pair(self.FORM_COLORPAIR, self.FORM_COLORS[0], self.FORM_COLORS[1])
            curses.init_pair(self.FORM_TEXTCOLORPAIR, self.FORM_TEXTCOLORS[0], self.FORM_TEXTCOLORS[1])
            curses.init_pair(self.FORM_TEXTREVCOLORPAIR, self.FORM_TEXTREVCOLORS[0], self.FORM_TEXTREVCOLORS[1])
            curses.init_pair(self.FORM_BUTTONCOLORPAIR, self.FORM_BUTTONCOLORS[0], self.FORM_BUTTONCOLORS[1])
            curses.init_pair(self.FORM_BUTTONREVCOLORPAIR, self.FORM_BUTTONREVCOLORS[0], self.FORM_BUTTONREVCOLORS[1])
            
            self.formcolorpair = curses.color_pair(self.FORM_COLORPAIR)
            self.formtextcolorpair = curses.color_pair(self.FORM_TEXTCOLORPAIR)
            self.formtextselcolorpair = curses.color_pair(self.FORM_TEXTREVCOLORPAIR)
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
        self.formwin.addstr(2 + 2 * len(self.FIELDS) + 1, self.formwidth // 2 - 14, strok, okattr)
        self.formwin.addstr(2 + 2 * len(self.FIELDS) + 1, self.formwidth // 2 + 2, strcancel, cancelattr)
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


