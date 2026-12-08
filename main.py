# IMPORT necessary packages
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import pandas as pd
from TeamSeason import TeamSeason

# function to display summary statistics
def display():
    print(f"Total records collected: {total_records}")
    print(f"Number of team-seasons with winning records: {winning_seasons}")
    print(f"Team-season with the most wins: {most_wins_season.team_name} ({most_wins_season.year}) - Wins: {most_wins_season.wins}")
    print(f"Team-season with the highest win percentage: {highest_percentage_season.team_name} ({highest_percentage_season.year}) - Win Percentage: {highest_percentage_season.win_percentage:.3f}")
    print(f"Team-season with the greatest goal differential: {greatest_differential_season.team_name} ({greatest_differential_season.year}) - Goal Differential: {greatest_differential_season.calculate_goal_differential()}")



if __name__ == "__main__":

    # next url = starting page
    next_url = "https://www.scrapethissite.com/pages/forms/?page_num=1"

    # set page_number to 1
    page_number = 1

    # create an empty list called team_seasons to store all collected objects
    team_season_data = []
    
    

    # loop through the pages until next_url is None
    while next_url is not None:

        print(f"Scraping page {page_number}...")

        # set current_url to next_url
        current_url = next_url

        # download current_url using requests with a timeout
        # stop with an error if the request failed
        response = requests.get(
            current_url,
            timeout=10
        )
        response.raise_for_status()


        # parse the downloaded HTML using Beautiful Soup
        soup = BeautifulSoup(
            response.text,
            "html.parser"
            )

        #find the team-season data rows within that table
        team_rows = soup.select("tr.team")

        for row in team_rows:

    #     FOR each team-season row:
    #         extract all of the data required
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

            

        # a TeamSeason object using these eight values
            team_season = TeamSeason(team_name, season_year, wins, losses, ot_losses, win_percent, goals_for, goals_against, differential)
 
        # append the object to the team_seasons list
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


# set varibales to init values for summary statistics
    total_records = len(team_season_data)
    winning_seasons = 0
    most_wins_season = team_season_data[0] 
    highest_percentage_season = team_season_data[0] 
    greatest_differential_season = team_season_data[0] 

#iterate through the team_season_data list to calculate summary statistics
    for team_season in team_season_data:

        if team_season.has_winning_record():
            winning_seasons += 1


# check if team has highest wins, highest win percentage, and greatest goal differential
        if team_season.wins > most_wins_season.wins:
            most_wins_season = team_season

        if team_season.win_percentage > highest_percentage_season.win_percentage:
            highest_percentage_season = team_season

        if team_season.calculate_goal_differential() > greatest_differential_season.calculate_goal_differential():
            greatest_differential_season = team_season

    #print the summary statistics to the console
    display()

#create list for storing the dicts for the df
    season_data = []

    for team_season in team_season_data:
        season_data.append(team_season.to_dictionary())

#pandas df
    df = pd.DataFrame(season_data)

#export to csv
    df.to_csv("hockey_team_statistics.csv", index=False)

# DISPLAY a message confirming that the CSV was saved
    print("CSV file saved successfully.")