import random


class ConnectFive:
    """
    Tentatieve puntenverdeling

minimax en best_move : 7p
evaluate en evaluate_row: 7p
check_win_at_position en is_terminal: 6p
    OPGAVE: VIJF OP EEN RIJ

    - Bord: 8 rijen x 8 kolommen (ROWS x COLS)
    - Doel: zet als eerste 5 van je stenen op een rij (horizontaal, verticaal of diagonaal)
    - Spelers: 'X' (mens) en 'O' (computer)
    - Zwaartekracht: een steen valt in een kolom tot op het laagste vrije plaatsje

    Wat jij moet invullen:
    1. check_win_at_position
    2. is_terminal
    3. _evaluate_row en evaluate (een deel staat er al)
    4. minimax en best_move

    BELANGRIJK: zorg ervoor dat je code in redelijk tijd draait, de computer mag maximaal een paar seconden nadenken. 
    We willen een goede oplossing, niet noodzakelijk een perfecte oplossing
    """

    ROWS = 8          # aantal rijen
    COLS = 8          # aantal kolommen

    def __init__(self):
        self.board = [[' ' for _ in range(self.COLS)] for _ in range(self.ROWS)] # het bord bevat 8 kolommen, die telkens 8 rijen hoog zijn.
        self.current_player = 'X' # wie er aan de beurt is
        self.winner = None # None indien er nog niemand is gewonnen, anders X of O

    def print_board(self):
        for row in self.board:
            print('|'.join(row))
            print('-' * (self.COLS * 2 - 1))

    def is_valid_move(self, col):
        # deze functie checkt dat er nog geen winnaar is aangeduid én dat er op de gekozen kolom nog plaats
        if self.winner:
            return False
        for row in self.board:
            if row[col] == ' ':
                return True
        return False

    def make_move(self, col):
        if self.winner:
            print("Het spel is voorbij. Herstart om opnieuw te spelen.")
            return

        for row in range(self.ROWS - 1, -1, -1):
            # van beneden naar boven zoeken naar het eerste lege plaatsje in de kolom
            if self.board[row][col] == ' ':
                self.board[row][col] = self.current_player
                print("Zet op kolom " + str(col) + " uitgevoerd.")
                if self.check_win_at_position(row, col):
                    self.winner = self.current_player

                self.current_player = 'O' if self.current_player == 'X' else 'X'
                return
        print("Deze kolom is vol, kies een andere kolom.")
    def possible_move(self):
        return [(r, c) for r in range(8) for c in range(8) if self.board[r][c] == " "]
    def undo_move(self, col):
        # deze functie maakt een zet ongedaan op een bepaalde kolom.
        for row in self.board:
            if row[col] != ' ':
                row[col] = ' '
                self.winner = None
                self.current_player = 'O' if self.current_player == 'X' else 'X'
                break

    def check_win_at_position(self, row, col):
        # TODO: check of er gewonnen is rond de positie (row, col)
        # Er is gewonnen als er 5 stenen van dezelfde speler op een rij liggen.
        #
        # De 4 richtingen die je moet checken zijn:
        # - horizontaal:
        # - verticaal:              
        # - diagonaal naar rechtsboven:
        # - diagonaal naar linksboven: 
        #
        # Aanpak: tel in elke richting het aantal stenen van de huidige speler
        # naast (row, col). Eerst in de ene richting, daarna in de tegengestelde
        # richting.
        '''
        for ... in ...:
            count = 1
            # TODO

            if count >= 5:
                return True

        return False
        '''
        count = 0
        for r in range(self.ROWS):
            for c in range(self.COLS):
                if self.board[r][c] == self.current_player:
                    count += 1
                    if count >= 5:
                        return count >= 5
                else:
                    count -= 1
        return False
    def is_terminal(self):
        # TODO: geef True terug als het spel voorbij is:
        # - iemand heeft 5 op een rij
        # - of het bord is vol (gelijkspel)
        return self.winner!= None or len(self.is_valid_move()) == 0

    def is_board_full(self):
        # check of het bord vol is
        return all(' ' not in row for row in self.board)

    def _evaluate_row(self, row_str):
        # Helper functie om een rij strings te evalueren.
        # Een positieve score is goed voor X, een negatieve score is goed voor O.
        # TODO: vul zelf de scores in, zoals in de voorbeelden hieronder.

        score = 0
        if 'XXXXX' in row_str:
            score += 1000

        elif 'OOOOO' in row_str:
            # O heeft 5 op een rij
            score -= 1000

        # hieronder nog andere combinaties die je wil scoren, bijvoorbeeld 4 of 3 op een rij:
        # TODO
        if 'XXXX' in row_str:
            score += 5
        
        elif 'OOOO' in row_str:
            score-= 5
        if 'XXX' in row_str:
            score += 3
                
        elif 'OOO' in row_str:
            score-= 3

        return score

    def evaluate(self):
        if self.is_terminal():
            #TODO: geef voor de specifieke situaties een relevante score terug
            return 0

        # Evaluatie gebaseerd op bepaalde patronen
        score = 0

        # Horizontaal
        for row in self.board:
            score += self._evaluate_row(''.join(row))
            # Tip: ''.join(list) plakt alle elementen van een lijst samen als 1 string, die kan je dan meegeven aan de interne helperfunctie _evaluate_row()

        # verticaal
        # TODO: zelfde aanpak als horizontaal, maar dan per kolom in plaats van per rij
        for row in self.board:
            for col in self.board:
                score += self.evaluate_row(''.join(col))
        # diagonaal: deze functie werkt al, die moet je niet aanpassen.
        for row in range(self.ROWS):
            for col in range(self.COLS):
                diagonal1 = ''.join(self.board[row + i][col + i] for i in range(5) if 0 <= row + i < self.ROWS and 0 <= col + i < self.COLS)
                diagonal2 = ''.join(self.board[row - i][col + i] for i in range(5) if 0 <= row - i < self.ROWS and 0 <= col + i < self.COLS)
                score += self._evaluate_row(diagonal1)
                score += self._evaluate_row(diagonal2)

        return score

    def minimax(self,is_maximizing,depth,alpha:float | None,beta:float |None):
        # TODO: implementeer minimax. We willen geen pefecte oplossing die te lang rekent, maar een goede oplossing!
        moves = list(range(self.COLS))
        random.shuffle(moves)
        index = 0
        if self.winner == "X":
                    return 1
        if self.winner == "O":
                    return -1

        
        if is_maximizing:
            best = float("-inf")
            moves = self.random_move()
            for x in moves():
                    self.make_move(x)
                    best = max(best,
                                   self.minimax(depth + 1, False, alpha, beta ))
                    self.undo_move(x)
                    if alpha is not None:
                        alpha = max(alpha, best)
                        if beta is not None and beta <= alpha:
                            break
            return best
        best = float("inf")
        for x in moves:
                self.make_move(x)
                best = min(best,
                               self.minimax(depth + 1, True, alpha, beta))
                self.undo_move(x)
                if beta is not None:
                    beta = min(beta, best)
                    if alpha is not None and beta <= alpha:                            
                        break
        return best

    def best_move(self):
        # TODO: bepaal de beste kolom voor de computer ('O').
        beste_zet = None
        beste_waarde = float("-inf")
        moves = list(range(self.COLS))
        random.shuffle(moves)
        index = 0
        
        for x in moves:
            self.make_move(x)
            waarde = self.minimax(0, False,alpha=None,beta=None)
            self.undo_move(x)
            if waarde > beste_waarde:
                    beste_waarde = waarde
                    beste_zet = (x)
        return beste_zet

    def random_move(self):
        if not self.is_board_full():
            moves = list(range(self.COLS))
            random.shuffle(moves)
            index = 0
            move = moves[index]
            while(not self.is_valid_move(move)):
                index += 1
                move = moves[index]
            return move
        else:
            return (-1)

    def play(self):
        while not self.winner and not self.is_board_full():
            self.print_board()
            if self.current_player == 'X':
                try:
                    col = int(input(f"Speler X, kies een kolom (0-{self.COLS-1}): "))
                    if self.is_valid_move(col):
                        self.make_move(col)
                except ValueError:
                    print(f"Ongeldige input. Kies een getal tussen 0 en {self.COLS-1}.")
            else:
                col = self.best_move()
                print(f"Computer kiest kolom {col}")
                self.make_move(col)

        self.print_board()
        if self.winner:
            print(f"Speler {self.winner} wint!")
        else:
            print("Gelijkstand!")


if __name__ == "__main__":
    game = ConnectFive()
    game.play()

