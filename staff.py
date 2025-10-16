#!/usr/bin/env python

import curses
from curses import wrapper

# --- CONFIGURAÇÃO DO MENU ---
# Adicionando 'SAIR' como a última opção.
MENU_OPTIONS = ["EQUIPE", "LEITORES", "CATEGORIAS", "OBRAS", "COPIAS", "SAIR"]
MENU_Y = 0  # Linha superior para o menu

def draw_menu(stdscr, selected_idx):
    """Desenha o menu de opções na linha superior."""
    # Limpa a linha do menu com o fundo reverso para garantir a uniformidade
    stdscr.addstr(MENU_Y, 0, " " * curses.COLS, curses.A_REVERSE)
    x_offset = 2

    for i, option in enumerate(MENU_OPTIONS):
        # Inicia com atributo normal (negrito)
        attr = curses.A_BOLD

        # Se a opção estiver selecionada, adiciona o fundo reverso (destaque)
        if i == selected_idx:
            attr |= curses.A_REVERSE

        stdscr.addstr(MENU_Y, x_offset, f" {option} ", attr)
        x_offset += len(option) + 3  # Espaço entre as opções

    stdscr.refresh()

def main(stdscr):
    """Função principal que gerencia a tela e os eventos."""

    # --- Configurações Iniciais do Curses ---
    stdscr.clear()
    curses.noecho()
    curses.cbreak()
    stdscr.keypad(True)
    curses.curs_set(0) # Cursor invisível

    # --- Variáveis de Estado ---
    current_selection = 0

    # --- Loop Principal da Aplicação ---
    while True:
        # 1. Desenha o menu
        draw_menu(stdscr, current_selection)

        # 2. Exibe o conteúdo da área principal
        stdscr.move(2, 2)
        stdscr.clrtoeol()
        stdscr.addstr(2, 2, f"Seção Ativa: {MENU_OPTIONS[current_selection]}")
        stdscr.addstr(4, 2, "Pressione [←] ou [→] para navegar. Pressione [ENTER] para selecionar/sair.")
        stdscr.refresh()

        # 3. Espera por uma tecla
        key = stdscr.getch()

        # 4. Processa a Tecla
        if key == curses.KEY_RIGHT:
            # Move para a próxima opção (incluindo o 'SAIR')
            current_selection = (current_selection + 1) % len(MENU_OPTIONS)

        elif key == curses.KEY_LEFT:
            # Move para a opção anterior
            current_selection = (current_selection - 1) % len(MENU_OPTIONS)

        elif key == curses.KEY_ENTER or key in [10, 13]:
            # Tecla ENTER (os códigos 10 e 13 são necessários para compatibilidade)

            selected_option = MENU_OPTIONS[current_selection]

            if selected_option == "SAIR":
                break  # Sai do loop principal, terminando o programa

            else:
                # Lógica para as outras seções do menu
                stdscr.addstr(6, 2, f"Você selecionou: {selected_option}. Implemente a lógica aqui!", curses.A_BOLD)
                stdscr.getch() # Aguarda a próxima tecla para limpar a mensagem (ou implementar a sub-interface)
                stdscr.move(6, 2)
                stdscr.clrtoeol()


# --- Execução da Aplicação ---
if __name__ == '__main__':
    wrapper(main)
