# DEFINE a TeamSeason class
class TeamSeason:

# constructer method:
    def __init__(
                self, 
                 team_name, 
                 year, wins, 
                 losses, 
                 overtime_losses, 
                 win_percentage, 
                 goals_for, 
                 goals_against,
                 score_differential
                 ):
        self.team_name = team_name
        self.year = year
        self.wins = wins
        self.losses = losses
        self.overtime_losses = overtime_losses
        self.win_percentage = win_percentage
        self.goals_for = goals_for
        self.goals_against = goals_against
        self.score_differential = score_differential

    # a method to calculate goal differential:
    def calculate_goal_differential(self):
        return self.goals_for - self.goals_against

    # a method to determine whether the season had a winning record:

    def has_winning_record(self):
        return self.win_percentage > 0.50
        

    # a method to convert this object into a dictionary:

    def to_dictionary(self):
        return {
            "Team Name": self.team_name,
            "Year": self.year,
            "Wins": self.wins,
            "Losses": self.losses,
            "Overtime Losses": self.overtime_losses,
            "Win Percentage": self.win_percentage,
            "Goals For": self.goals_for,
            "Goals Against": self.goals_against
        }