import random

class SmartPavlov:

    @staticmethod
    def author_name():
        return "Umut Sedat Efeoglu"

    @staticmethod
    def strategy_name():
        return "Smart Adaptive Pavlov"

    def __init__(self):
        self.reset()

    def reset(self):
        self.last_opponent_moves = []
        self.last_my_move = None

    def last_move(self, my_move, other_move):
        self.last_my_move = my_move
        self.last_opponent_moves.append(other_move)
        if len(self.last_opponent_moves) > 2:
            self.last_opponent_moves.pop(0)

    def play(self):
        if self.last_my_move is None:
            return 'C'
        if self.last_opponent_moves.count('D') == 2:
            return 'D'
        if self.last_opponent_moves[-1] == 'C':
            return 'C'
        if self.last_opponent_moves[-1] == 'D':
            if random.random() < 0.15:
                return 'C'
            else:
                return 'D' if self.last_my_move == 'C' else 'C'
        return self.last_my_move

def create_strategy():
    return SmartPavlov()
