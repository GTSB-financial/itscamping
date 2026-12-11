
class GameEngine:

    POINTS = {
        "easy": 1,
        "medium": 2,
        "hard": 3
    }

    def __init__(
        self,
        team_names,
        time_limit=60,
        allow_skips=True,
        game_mode="Free play",
        max_rounds=None,
        target_score=None
    ):

        self.team_names = team_names
        self.time_limit = time_limit
        self.allow_skips = allow_skips
        self.game_mode = game_mode
        self.max_rounds = max_rounds
        self.target_score = target_score

        self.scores = [0] * len(team_names)

        self.current_team_index = 0
        self.current_round = 1
        self.total_turns = 0
        self.total_skips = 0

        self.game_over = False
        self.turn_history = []

    def current_team(self):

        return self.team_names[self.current_team_index]

    def correct_answer(self, difficulty):

        if self.game_over:
            return

        points = self.POINTS[difficulty]

        self.complete_turn(points)

    def incorrect_answer(self):

        if self.game_over:
            return

        self.complete_turn(0)

    def skip_card(self):

        if self.game_over or not self.allow_skips:
            return False

        self.total_skips += 1

        return True

    def complete_turn(self, points):

        if self.game_over:
            return

        self.scores[self.current_team_index] += points

        self.turn_history.append({
            "team": self.current_team(),
            "round": self.current_round,
            "points": points
        })

        self.total_turns += 1

        self.check_game_over()

        if not self.game_over:
            self.advance_team()

    def advance_team(self):

        self.current_team_index += 1

        if self.current_team_index >= len(self.team_names):

            self.current_team_index = 0
            self.current_round += 1

    def check_game_over(self):

        if self.game_mode == "Target score":

            if self.target_score is not None:

                if max(self.scores) >= self.target_score:
                    self.game_over = True

        elif self.game_mode == "Fixed rounds":

            if self.max_rounds is not None:

                max_turns = self.max_rounds * len(self.team_names)

                if self.total_turns >= max_turns:
                    self.game_over = True

    def end_game(self):

        self.game_over = True

    def get_scoreboard(self):

        return [
            {
                "team": name,
                "score": self.scores[i]
            }
            for i, name in enumerate(self.team_names)
        ]

    def get_winners(self):

        highest_score = max(self.scores)

        return [
            name
            for i, name in enumerate(self.team_names)
            if self.scores[i] == highest_score
        ]

    def get_stats(self):

        return {
            "current_team": self.current_team(),
            "current_round": self.current_round,
            "total_turns": self.total_turns,
            "total_skips": self.total_skips,
            "game_over": self.game_over
        }


# Standalone test
if __name__ == "__main__":

    game = GameEngine(
        team_names=["Team 1", "Team 2"],
        time_limit=60,
        allow_skips=True,
        game_mode="Free play"
    )

    print("=" * 45)
    print("IT'S CAMPING! - GAME ENGINE TEST")
    print("=" * 45)

    print("\nStarting team:", game.current_team())

    print("\nTeam 1 answers EASY correctly")
    game.correct_answer("easy")

    print("Current team:", game.current_team())

    print("\nTeam 2 answers HARD correctly")
    game.correct_answer("hard")

    print("Current team:", game.current_team())

    print("\nTeam 1 skips a card")
    print("Skip allowed:", game.skip_card())
    print("Current team:", game.current_team())

    print("\nTeam 1 answers MEDIUM correctly")
    game.correct_answer("medium")

    print("\nTeam 2 answers incorrectly")
    game.incorrect_answer()

    print("\nScoreboard:")
    for team in game.get_scoreboard():
        print(team)

    print("\nGame statistics:")
    print(game.get_stats())

    game.end_game()

    print("\nGame over:", game.game_over)
    print("Winners:", game.get_winners())

