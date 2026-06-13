class ScoreManager:

    def __init__(self):

        self.player_score = 0
        self.computer_score = 0

        self.rounds_played = 0
        self.player_wins = 0
        self.computer_wins = 0
        self.draws = 0

    def update_score(self, result):

        self.rounds_played += 1

        if result == "You Win!":

            self.player_score += 1
            self.player_wins += 1

        elif result == "Computer Wins!":

            self.computer_score += 1
            self.computer_wins += 1

        else:

            self.draws += 1

    def get_win_rate(self):

        if self.rounds_played == 0:
            return 0

        return int(
            (self.player_wins / self.rounds_played) * 100
        )

    def reset(self):
        self.player_score = 0
        self.computer_score = 0
        self.rounds_played = 0
        self.player_wins = 0
        self.computer_wins = 0
        self.draws = 0