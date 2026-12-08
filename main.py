# IMPORT necessary packages
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import pandas as pd
from TeamSeason import TeamSeason


def display():
    print(f"Total records collected: {total_records}")
    print(f"Number of team-seasons with winning records: {winning_seasons}")
    print(f"Team-season with the most wins: {most_wins_season.team_name} ({most_wins_season.year}) - Wins: {most_wins_season.wins}")
    print(f"Team-season with the highest win percentage: {highest_percentage_season.team_name} ({highest_percentage_season.year}) - Win Percentage: {highest_percentage_season.win_percentage:.3f}")
    print(f"Team-season with the greatest goal differential: {greatest_differential_season.team_name} ({greatest_differential_season.year}) - Goal Differential: {greatest_differential_season.calculate_goal_differential()}")



if __name__ == "__main__":

    # SET next_url to the first page of the hockey statistics website
    next_url = "https://www.scrapethissite.com/pages/forms/?page_num=1"

    # SET page_number to 1
    page_number = 1

    # CREATE an empty list called team_seasons to store all collected objects
    team_season_data = []
    
    



    # WHILE next_url is not None:
    while next_url is not None:

        # DISPLAY the page number being scraped
        print(f"Scraping page {page_number}...")

        # SET current_url to next_url
        current_url = next_url

        # DOWNLOAD current_url using requests with a timeout
        # STOP with an error if the request failed
        response = requests.get(
            current_url,
            timeout=10
        )
        response.raise_for_status()


        # PARSE the downloaded HTML using Beautiful Soup
        soup = BeautifulSoup(
            response.text,
            "html.parser"
            )

        # FIND the hockey statistics table
        # FIND the team-season data rows within that table

        team_rows = soup.select("tr.team")




        for row in team_rows:

    #     FOR each team-season row:
    #         EXTRACT the team name and remove surrounding whitespace
    #         EXTRACT the year, wins, losses, overtime losses,
    #             win percentage, goals for, and goals against
            team_name = row.select_one("td.name").text.strip()
            season_year = row.select_one("td.year").text.strip()
            wins = row.select_one("td.wins").text.strip()
            losses = row.select_one("td.losses").text.strip()   
            ot_losses = row.select_one("td.ot-losses").text.strip()
            win_percent = row.select_one("td.pct").text.strip()
            goals_for = row.select_one("td.gf").text.strip()
            goals_against = row.select_one("td.ga").text.strip()
            differential = row.select_one("td.diff").text.strip()


            # data validation and conversion

            if wins != "" and wins != "0":
                wins = int(wins)
            else:
                wins = 0

            if losses != "" and losses != "0":
                losses = int(losses)
            else:
                losses = 0

            if season_year != "" and season_year != "0":
                season_year = int(season_year)
            else:
                season_year = 0

            if ot_losses != "" and ot_losses != "0":
                ot_losses = int(ot_losses)
            else:
                ot_losses = 0

            if win_percent != "" and win_percent != "0":
                win_percent = float(win_percent)
            else:
                win_percent = 0.0

            if goals_for != "" and goals_for != "0":
                goals_for = int(goals_for)
            else:
                goals_for = 0

            if goals_against != "" and goals_against != "0":
                goals_against = int(goals_against)
            else:
                goals_against = 0

            if differential != "" and differential != "0":
                differential = int(differential)
            else:
                differential = 0

            

    #         CREATE a TeamSeason object using these eight values
            team_season = TeamSeason(team_name, season_year, wins, losses, ot_losses, win_percent, goals_for, goals_against, differential)
 
    #         APPEND the object to the team_seasons list
            team_season_data.append(team_season)


    # if next page exists, set next_url to that page's URL, otherwise set next_url to None
        next_link = None

        for link in soup.select("ul.pagination a"):
            if link.get_text(strip=True) == "»":
                next_link = link
                break
        if next_link:
            next_url = urljoin(current_url, next_link["href"])
            page_number += 1
        else: 
            next_url = None


# SET total_records to the number of objects in team_seasons
# SET winning_seasons to 0
    total_records = len(team_season_data)
    winning_seasons = 0

# SET most_wins_season to the first object in team_seasons
    most_wins_season = team_season_data[0] 
# SET highest_percentage_season to the first object in team_seasons
    highest_percentage_season = team_season_data[0] 
# SET greatest_differential_season to the first object in team_seasons
    greatest_differential_season = team_season_data[0] 


    for team_season in team_season_data:

    # FOR each season in team_seasons:
        if team_season.has_winning_record():
            winning_seasons += 1


    #     IF this season's wins exceed most_wins_season's wins:
    #         SET most_wins_season to this season
        if team_season.wins > most_wins_season.wins:
            most_wins_season = team_season

    #     IF this season's win percentage exceeds highest_percentage_season's:
    #         SET highest_percentage_season to this season

        if team_season.win_percentage > highest_percentage_season.win_percentage:
            highest_percentage_season = team_season

    #     CALL this season's goal-differential method
    #     IF its result exceeds greatest_differential_season's method result:
    #         SET greatest_differential_season to this season

        if team_season.calculate_goal_differential() > greatest_differential_season.calculate_goal_differential():
            greatest_differential_season = team_season

    #print the summary statistics to the console
    display()

# CREATE an empty list called season_data
    season_data = []
# FOR each season in team_seasons:
#     CALL the season's dictionary method
#     APPEND the returned dictionary to season_data

    for team_season in team_season_data:
        season_data.append(team_season.to_dictionary())


# CREATE a Pandas DataFrame from season_data
    df = pd.DataFrame(season_data)


# SAVE the DataFrame to "hockey_team_statistics.csv"
    df.to_csv("hockey_team_statistics.csv", index=False)

# DISPLAY a message confirming that the CSV was saved
    print("CSV file saved successfully.")