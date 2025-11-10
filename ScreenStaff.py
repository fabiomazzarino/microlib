#!/usr/bin/env python

import curses
import re

from configparser import ConfigParser
from curses import window

from DBStaff import DBStaff
from FormStaff import FormStaff
from MessageBox import MessageBox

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

    LIST_YPOS = 3
    LIST_XPOS = 0
    LIST_COLORPAIR = 13
    LIST_REVCOLORPAIR = 14

    def _formatphone(self, phone) :
        numbers = re.sub(r'\D', '', phone)
        if len(numbers) == 10 :
            return re.sub(r'(\d{2})(\d{4})(\d{4})', r'(\1) \2-\3', numbers)
        if len(numbers) == 11 :
            return re.sub(r'(\d{2})(\d{5})(\d{4})', r'(\1) \2-\3', numbers)
        return numbers


    def __init__(self, config: ConfigParser, parent: window, yoffset: int = 0, xoffset: int = 0) : 
        self.config = config
        self.parent = parent
        
        self.idxmenu = 0
        self.idxlist = 0
        self.topidxlist = 0

        self.db = DBStaff(self.config)


    def setup(self, height, width, yoffset, xoffset) : 
        self.window = curses.newwin(height, width, yoffset, xoffset)
        self.window.clear()
        self.window.keypad(True)
        
        if curses.has_colors() : 
            curses.init_pair(self.MENU_COLORPAIR, curses.COLOR_WHITE, curses.COLOR_BLUE)
            curses.init_pair(self.MENU_REVCOLORPAIR, curses.COLOR_WHITE, curses.COLOR_BLACK)

            self.menucolorpair = curses.color_pair(self.MENU_COLORPAIR)
            self.menurevcolorpair = curses.color_pair(self.MENU_REVCOLORPAIR)

            curses.init_pair(self.LIST_COLORPAIR, curses.COLOR_WHITE, curses.COLOR_BLACK)
            curses.init_pair(self.LIST_REVCOLORPAIR, curses.COLOR_BLUE, curses.COLOR_WHITE)

            self.listcolorpair = curses.color_pair(self.LIST_COLORPAIR)
            self.listrevcolorpair = curses.color_pair(self.LIST_REVCOLORPAIR)

        self.staffs = self.db.list()
        self.nstaffs = len(self.staffs)

        height, width = self.window.getmaxyx()
        self.listwin = curses.newwin(height - self.LIST_YPOS, width, self.LIST_YPOS, self.LIST_XPOS)
        self.listwin.keypad(True)
        self.listwin.scrollok(True)


    def menu(self) : 
        height, width = self.window.getmaxyx()
        self.window.addstr(self.MENU_YPOS, 0, ' ' * width, self.menucolorpair)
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

    def list(self) : 
        winheight, winwidth = self.window.getmaxyx()
        listheight, listwidth = self.listwin.getmaxyx()
        self.window.addstr(self.MENU_YPOS + 1, 0, ' ' * winwidth, self.listrevcolorpair)
        self.window.addstr(self.MENU_YPOS + 1, 0, f"{'#':>5} | {'id':>6} | {'Nome':<40} | {'Telefone':<16} | {'Desde':<20} | Total: {self.nstaffs}", self.listrevcolorpair)

        self.listwin.clear()
        for idx, staff in enumerate(self.staffs) : 
            if idx < self.topidxlist : 
                continue

            if idx > listheight + self.topidxlist - 1 : 
                continue

            id, phone, name, joined = staff
            if idx == self.idxlist : 
                attr = self.listrevcolorpair
            else : 
                attr = self.listcolorpair
            self.listwin.addstr(idx - self.topidxlist, 0, ' ' * listwidth, attr)
            self.listwin.addstr(idx - self.topidxlist, 0, f"{idx + 1:>5} | {id:>6} | {name:<40} | {self._formatphone(phone):<16} | {joined:<20}", attr)

        self.listwin.refresh()


    def run(self) : 
        while True : 
            self.menu()
            self.list()

            key = self.window.getch()
            if key == curses.KEY_RIGHT : 
                self.idxmenu = (self.idxmenu + 1) % len(self.MENUENTRIES)

            elif key == curses.KEY_LEFT : 
                self.idxmenu = (self.idxmenu - 1) % len(self.MENUENTRIES)

            elif key == curses.KEY_UP : 
                if self.idxlist > 0 : 
                    height, width = self.listwin.getmaxyx()
                    self.idxlist = (self.idxlist - 1) % self.nstaffs
                    if self.idxlist < self.topidxlist : 
                        self.topidxlist -= 1

            elif key == curses.KEY_DOWN : 
                if self.idxlist + 1 < self.nstaffs : 
                    height, width = self.listwin.getmaxyx()
                    self.idxlist = (self.idxlist + 1) % self.nstaffs
                    if self.idxlist - self.topidxlist > height - 2 : 
                        self.topidxlist += 1

            elif key == curses.KEY_ENTER or key in [10, 13] : 
                menu = self.MENUENTRIES[self.idxmenu]
                if menu == self.MENUITEM_NEW : 
                    self.new()

                elif menu == self.MENUITEM_EDIT : 
                    self.edit()

                elif menu == self.MENUITEM_DELETE : 
                    self.delete()

                elif menu == self.MENUITEM_BACK : 
                    self.back()
                    break


    def new(self) : 
        form = FormStaff(self.listwin)
        if form.run() : 
            self.db.create(form.data['phone'], form.data['name'])
            self.db.commit()
            self.staffs = self.db.list()
            self.nstaffs = len(self.staffs)
            self.idxlist = 0


    def edit(self) : 
        id, phone, name, joined = self.staffs[self.idxlist]
        data = {
            'phone': self._formatphone(phone), 
            'name': name
        }
        form = FormStaff(self.listwin, data)
        if form.run() : 
            self.db.update(id, form.data['phone'], form.data['name'])
            self.db.commit()
            self.staffs = self.db.list()
            self.nstaffs = len(self.staffs)


    def delete(self) : 
        id, phone, name, joined = self.staffs[self.idxlist]
        message = f'Apagar editor?\n. {phone}\n. {name}'
        msgbox = MessageBox(self.listwin, 'Apagar Editor', message, [MessageBox.BUTTON_OK, MessageBox.BUTTON_CANCEL])
        ans = msgbox.run()
        if ans == MessageBox.BUTTON_OK : 
            self.db.delete(id)
            self.db.commit()
            self.staffs = self.db.list()
            self.nstaffs = len(self.staffs)
            self.idxlist = 0
                    

    def back(self) : 
        self.listwin.clear()
        self.listwin.refresh()
        self.window.clear()
        self.window.refresh()
               

if __name__ == '__main__' : 
    pass


