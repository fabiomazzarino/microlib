#!/usr/bin/env python

import curses

from configparser import ConfigParser
from curses import window

from DBStaff import DBStaff

class ScreenStaff : 
    MENUITEM_NEW = 'NOVO'
    MENUITEM_EDIT = 'EDITAR'
    MENUITEM_DELETE = 'APAGAR'
    MENUITEM_BACK = 'VOLTAR'
    MENUENTRIES = [
            MENUITEM_NEW, 
            MENUITEM_EDIT, 
            MENUITEM_DELETE, 
            MENUITEM_BACK
    ]
    MENU_YPOS = 0
    MENU_XPOS = 2
    MENU_XSPACE = 3
    MENU_COLORPAIR = 11
    MENU_REVCOLORPAIR = 12


    SCREENYPOS = 4

    def __init__(self, config: ConfigParser, win: window) : 
        self.config = config
        self.window = win
        
        self.idxmenu = 0

        self.dbstaff = DBStaff(self.config)

    def setup(self) : 
        self.window.clear()
        self.window.keypad(True)
        
        if curses.has_colors() : 
            curses.init_pair(self.MENU_COLORPAIR, curses.COLOR_WHITE, curses.COLOR_BLUE)
            curses.init_pair(self.MENU_REVCOLORPAIR, curses.COLOR_WHITE, curses.COLOR_BLACK)

            self.menucolorpair = curses.color_pair(self.MENU_COLORPAIR)
            self.menurevcolorpair = curses.color_pair(self.MENU_REVCOLORPAIR)

        self.staffs = self.dbstaff.list()

        (winheight, winwidth) = self.window.getmaxyx()
        self.staffpad = curses.newpad(len(self.staffs) + 2, winwidth)


    def menu(self) : 
        self.window.addstr(self.MENU_YPOS, 0, ' ' * curses.COLS, self.menucolorpair)
        xoffset = self.MENU_XPOS

        for idx, menutitle in enumerate(self.MENUENTRIES) : 
            attr = curses.A_BOLD
            if idx == self.idxmenu : 
                attr |= self.menurevcolorpair
            else : 
                attr |= self.menucolorpair
            self.window.addstr(self.MENU_YPOS, xoffset, f'{menutitle}', attr)
            xoffset += len(menutitle) + self.MENU_XSPACE

        self.window.refresh()



    def run(self) : 
        while True : 
            self.menu()

            key = self.window.getch()
            if key == curses.KEY_RIGHT : 
                self.idxmenu = (self.idxmenu + 1) % len(self.MENUENTRIES)

            elif key == curses.KEY_LEFT : 
                self.idxmenu = (self.idxmenu - 1) % len(self.MENUENTRIES)

            elif key == curses.KEY_ENTER or key in [10, 13] : 
                menu = self.MENUENTRIES[self.idxmenu]
                if menu == self.MENUITEM_BACK : 
                    self.window.clear()
                    self.window.refresh()
                    break
               

if __name__ == '__main__' : 
    pass


