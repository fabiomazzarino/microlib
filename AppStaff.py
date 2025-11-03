#!/usr/bin/env python


import curses

from configparser import ConfigParser
from curses import window

from DBStaff import DBStaff
from ScreenCategory import ScreenCategory
from ScreenReader import ScreenReader
from ScreenStaff import ScreenStaff

class AppStaff : 
    MENUENTRY_STAFF = 'EQUIPE'
    MENUENTRY_READER = 'LEITORES'
    MENUENTRY_CATEGORY = 'CATEGORIAS'
    MENUENTRY_WORK = 'OBRAS'
    MENUENTRY_COPY = 'COPIAS'
    MENUENTRY_EXIT = 'SAIR'
    MENUENTRIES = [
            MENUENTRY_STAFF, 
            MENUENTRY_READER, 
            MENUENTRY_CATEGORY, 
            MENUENTRY_WORK, 
            MENUENTRY_COPY, 
            MENUENTRY_EXIT
    ]
    MENU_YPOS = 0
    MENU_XPOS = 2
    MENU_XSPACE = 3
    MENU_COLORPAIR = 1
    MENU_REVCOLORPAIR = 2



    def __init__(self, config: ConfigParser, win: window) : 
        self.config = config
        self.window = win

        self.idxmenu = 0


    def setup(self) : 
        self.window.clear()
        curses.noecho()
        curses.cbreak()
        self.window.keypad(True)
        curses.curs_set(0)

        if curses.has_colors() : 
            curses.start_color()
            curses.init_pair(self.MENU_COLORPAIR, curses.COLOR_WHITE, curses.COLOR_RED)
            curses.init_pair(self.MENU_REVCOLORPAIR, curses.COLOR_WHITE, curses.COLOR_BLACK)

            self.colorpair = curses.color_pair(self.MENU_COLORPAIR)
            self.revcolorpair = curses.color_pair(self.MENU_REVCOLORPAIR)


    def menu(self) : 
        (height, width) = self.window.getmaxyx()
        self.window.addstr(self.MENU_YPOS, 0, ' ' * width, self.colorpair)
        xoffset = self.MENU_XPOS

        for idx, menutitle in enumerate(self.MENUENTRIES) : 
            attr = curses.A_BOLD
            if idx == self.idxmenu : 
                attr |= self.revcolorpair
            else : 
                attr |= self.colorpair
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

                if menu == self.MENUENTRY_STAFF : 
                    self.createStaffScreen()

                elif menu == self.MENUENTRY_READER : 
                    self.createReaderScreen()
                
                elif menu == self.MENUENTRY_CATEGORY : 
                    self.createCategoryScreen()

                elif menu == self.MENUENTRY_EXIT : 
                    break

    def createStaffScreen(self) : 
        (height, width) = self.window.getmaxyx()
        screen = ScreenStaff(self.config, self.window)
        screen.setup(height - (self.MENU_YPOS + 1), width, self.MENU_YPOS + 1, 0)
        screen.run()

    def createReaderScreen(self) : 
        (height, width) = self.window.getmaxyx()
        screen = ScreenReader(self.config, self.window)
        screen.setup(height - (self.MENU_YPOS + 1), width, self.MENU_YPOS + 1, 0)
        screen.run()

    def createCategoryScreen(self) : 
        (height, width) = self.window.getmaxyx()
        screen = ScreenCategory(self.config, self.window)
        screen.setup(height - (self.MENU_YPOS + 1), width, self.MENU_YPOS + 1, 0)
        screen.run()





def run(window) :    
    config = ConfigParser()
    config.read('microlib.ini')
    app = AppStaff(config, window)
    app.setup()
    app.run()

if __name__ == '__main__' : 
    curses.wrapper(run)


