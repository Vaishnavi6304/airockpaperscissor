import random

class GameLogic:

    def get_computer_choice(self):
        return random.choice(["Rock", "Paper", "Scissors"])

    def get_winner(self, player, computer):

        if player == computer:
            return "Draw"

        if (
            (player == "Rock" and computer == "Scissors") or
            (player == "Paper" and computer == "Rock") or
            (player == "Scissors" and computer == "Paper")
        ):
            return "You Win!"

        return "Computer Wins!"