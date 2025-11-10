
import curses

from curses import window


class MessageBox : 
    BUTTON_OK = 1
    BUTTON_CANCEL = 2

    BUTTONS = {
        BUTTON_OK: 'OK', 
        BUTTON_CANCEL: 'CANCEL'
    }

    MSG_COLORPAIR = 60
    MSG_BUTTONCOLORPAIR = 61
    MSG_BUTTONREVCOLORPAIR = 62

    MSG_COLORS = (curses.COLOR_WHITE, curses.COLOR_BLACK)
    MSG_BUTTONCOLORS = (curses.COLOR_WHITE, curses.COLOR_BLACK)
    MSG_BUTTONREVCOLORS = (curses.COLOR_BLACK, curses.COLOR_WHITE)

    def __init__(self, parent: window, title: str, message: str, buttons: list = None, ) : 
        self.parent = parent
        self.title = title
        self.message = message.split('\n')

        if buttons is None : 
            self.buttons = [self.BUTTON_OK]
        else : 
            self.buttons = buttons

        if curses.has_colors() :
            curses.init_pair(self.MSG_COLORPAIR, self.MSG_COLORS[0], self.MSG_COLORS[1])
            curses.init_pair(self.MSG_BUTTONCOLORPAIR, self.MSG_BUTTONCOLORS[0], self.MSG_BUTTONCOLORS[1])
            curses.init_pair(self.MSG_BUTTONREVCOLORPAIR, self.MSG_BUTTONREVCOLORS[0], self.MSG_BUTTONREVCOLORS[1])

            self.msgcolorpair = curses.color_pair(self.MSG_COLORPAIR)
            self.msgbuttoncolorpair = curses.color_pair(self.MSG_BUTTONCOLORPAIR)
            self.msgbuttonrevcolorpair = curses.color_pair(self.MSG_BUTTONREVCOLORPAIR)

        self.idxbutton = 0


    def drawbuttons(self) : 
        maxline = len(max(self.message, key=len))
        lines = len(self.message)

        width = max(4 + maxline + 4, 4 + len(self.buttons) * 12 + 2 + 4)
        buttonpadding = (width - 12 * len(self.buttons)) // (len(self.buttons) + 1)
        for idx, button in enumerate(self.buttons) : 
            if idx == self.idxbutton : 
                attr = self.msgbuttonrevcolorpair
            else : 
                attr = self.msgbuttoncolorpair

            self.formwin.addstr(3 + lines + 2, buttonpadding * (idx + 1) + 12 * idx, f'[{self.BUTTONS[button]:^10}]', attr)


    def run(self) : 
        maxline = len(max(self.message, key=len))
        lines = len(self.message)

        parentheight, parentwidth = self.parent.getmaxyx()

        height = 1 + 1 + 1 + lines + 2 + 1 + 2 
        width = max(4 + maxline + 4, 4 + len(self.buttons) * 12 + 2 + 4)
        top = (parentheight - height) // 2
        left = (parentwidth - width) // 2

        self.formwin = curses.newwin(height, width, top, left)
        self.formwin.clear()
        self.formwin.keypad(True)
        self.formwin.border(
            ord('|'), ord('|'), ord('-'), ord('-'), 
            ord('+'), ord('+'), ord('+'), ord('+')
        )
        self.formwin.addstr(1, 1, f'{self.title:^{width - 2}}', self.msgcolorpair)
        for idx, message in enumerate(self.message) : 
            self.formwin.addstr(3 + idx, 4, message, self.msgcolorpair)

        while (True) : 
            self.drawbuttons()
            key = self.formwin.getch()

            if key == curses.KEY_RIGHT : 
                self.idxbutton = (self.idxbutton + 1) % len(self.buttons)

            elif key == curses.KEY_LEFT : 
                self.idxbutton = (self.idxbutton - 1) % len(self.buttons)

            elif key == curses.KEY_ENTER or key in [10, 13] : 
                break

        return self.buttons[self.idxbutton]
            
if __name__ == '__main__' : 
    pass
