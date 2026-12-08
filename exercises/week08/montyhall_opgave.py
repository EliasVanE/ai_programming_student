import random

class MontyHallGame:
    def __init__(self):
        self.doors = ['geit', 'geit', 'auto']
        random.shuffle(self.doors)
        self.player_choice = None
        self.host_reveals = None

    def choose_door(self, door_number):
        # Kies 0 1 of 2
        if door_number not in [0,1,2]:
            raise ValueError("Deur moet 0, 1 of 2 zijn")
        else:
            self.player_choice = door_number

    def host_reveal(self):
        # De host geeft een deur met een geit vrij
        for i in range(len(self.doors)):
            if self.doors[i] == 'geit' and i != self.player_choice:
                self.host_reveals = i
                break
    

    def switch_choice(self):
        # Speler wisselt van keuze
        for i in range(len(self.doors)):
            if i != self.player_choice and i != self.host_reveals:
                self.player_choice = i
                break

    def is_player_winner(self):
        # terminale check
        return 1 if self.doors[self.player_choice] == 'auto' else 0

    def play_game(self, switch=False):
        # simulatie
        self.choose_door(random.randint(0, 2))
        self.host_reveal()
        if switch:
            self.switch_choice()
        return self.is_player_winner()
    
def test():
    # voorbeeld gebruik
    game = MontyHallGame()
    game.choose_door(1)
    print("Initiële keuze:", game.doors[game.player_choice])
    game.host_reveal()
    print("Host geeft valse deur vrij:", game.doors[game.host_reveals])
    game.switch_choice()
    print("Speler wisselt:", game.doors[game.player_choice])
    print("Speler wint:", game.play_game(switch=True))
    
def expectimax_simulation(switch):
    total_wins = 0
    num_simulations = 10000  # aantal simulaties
    #TODO
    for _ in range(num_simulations):
        game = MontyHallGame()
        if game.play_game(switch):
            total_wins += 1
    return total_wins / num_simulations
    
def compare():
    # Bereken percentage winst - print het resultaat
    win_rate_switch = expectimax_simulation(switch=True)
    win_rate_no_switch = expectimax_simulation(switch=False)
    
    print(f"Win percentage met switching: {win_rate_switch:.4f}")
    print(f"Win percentage zonder switching: {win_rate_no_switch:.4f}")

if __name__ == "__main__":
    #test()
    compare()

