#!/usr/bin/env python

import curses

def main(stdscr):
    # Initialize colors if supported by the terminal
    if curses.has_colors():
        curses.start_color()

        # Define color pairs
        # curses.init_pair(pair_number, foreground_color, background_color)
        curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)
        curses.init_pair(2, curses.COLOR_GREEN, curses.COLOR_BLACK)
        curses.init_pair(3, curses.COLOR_BLUE, curses.COLOR_BLACK)
        curses.init_pair(4, curses.COLOR_YELLOW, curses.COLOR_BLACK)
        curses.init_pair(5, curses.COLOR_CYAN, curses.COLOR_BLACK)
        curses.init_pair(6, curses.COLOR_MAGENTA, curses.COLOR_BLACK)
        curses.init_pair(7, curses.COLOR_WHITE, curses.COLOR_BLACK)

        curses.init_pair(8, curses.COLOR_BLACK, curses.COLOR_RED)
        curses.init_pair(9, curses.COLOR_BLACK, curses.COLOR_GREEN)
        curses.init_pair(10, curses.COLOR_BLACK, curses.COLOR_BLUE)
        curses.init_pair(11, curses.COLOR_BLACK, curses.COLOR_YELLOW)
        curses.init_pair(12, curses.COLOR_BLACK, curses.COLOR_CYAN)
        curses.init_pair(13, curses.COLOR_BLACK, curses.COLOR_MAGENTA)
        curses.init_pair(14, curses.COLOR_BLACK, curses.COLOR_WHITE)

        # Display text with different colors
        stdscr.addstr(0, 0, "This is red text.", curses.color_pair(1) | curses.A_BOLD)
        stdscr.addstr(1, 0, "This is green text.", curses.color_pair(2))
        stdscr.addstr(2, 0, "This is blue text.", curses.color_pair(3) | curses.A_BOLD)
        stdscr.addstr(3, 0, "This is yellow text.", curses.color_pair(4))
        stdscr.addstr(4, 0, "This is cyan text.", curses.color_pair(5) | curses.A_BOLD)
        stdscr.addstr(5, 0, "This is magenta text.", curses.color_pair(6))
        stdscr.addstr(6, 0, "This is white text.", curses.color_pair(7) | curses.A_BOLD)

        stdscr.addstr(7, 0, "This is red background.", curses.color_pair(1) | curses.A_REVERSE)
        stdscr.addstr(8, 0, "This is green background.", curses.color_pair(2) | curses.A_REVERSE | curses.A_BOLD)
        stdscr.addstr(9, 0, "This is blue background.", curses.color_pair(3) | curses.A_REVERSE)
        stdscr.addstr(10, 0, "This is yellow background.", curses.color_pair(4) | curses.A_REVERSE | curses.A_BOLD)
        stdscr.addstr(11, 0, "This is cyan background.", curses.color_pair(5) | curses.A_REVERSE)
        stdscr.addstr(12, 0, "This is magenta background.", curses.color_pair(6) | curses.A_REVERSE | curses.A_BOLD)
        stdscr.addstr(13, 0, "This is white background.", curses.color_pair(7) | curses.A_REVERSE)

    else:
        stdscr.addstr(0, 0, "Your terminal does not support colors.")

    stdscr.getch() # Wait for user input before exiting

if __name__ == '__main__':
    curses.wrapper(main)

