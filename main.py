# IMPORT necessary packages
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import pandas as pd
from TeamSeason import TeamSeason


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

            print(TeamSeason.to_dictionary(team_season) )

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

# SET next_url to the first page of the hockey statistics website

# SET page_number to 1

# CREATE an empty list called team_seasons to store all collected objects

# WHILE next_url is not None:
#     DISPLAY the page number being scraped
#     SET current_url to next_url

#     DOWNLOAD current_url using requests with a timeout
#     STOP with an error if the request failed

#     PARSE the downloaded HTML using Beautiful Soup
#     FIND the hockey statistics table
#     FIND the team-season data rows within that table

#     FOR each team-season row:
#         EXTRACT the team name and remove surrounding whitespace
#         EXTRACT the year, wins, losses, overtime losses,
#             win percentage, goals for, and goals against

#         HANDLE any blank numeric fields before converting them
#         CONVERT the year and count fields to integers
#         CONVERT the win percentage to a decimal number

#         CREATE a TeamSeason object using these eight values
#         APPEND the object to the team_seasons list

#     FIND the link to the next page

#     IF a next-page link exists:
#         COMBINE current_url with that link to form a complete URL
#         SET next_url to that complete URL
#         INCREASE page_number by 1
#     OTHERWISE:
#         SET next_url to None


# IF the team_seasons list is empty:
#     DISPLAY "No records were collected"
#     STOP the program

# SET total_records to the number of objects in team_seasons
# SET winning_seasons to 0

# SET most_wins_season to the first object in team_seasons
# SET highest_percentage_season to the first object in team_seasons
# SET greatest_differential_season to the first object in team_seasons

# FOR each season in team_seasons:
#     CALL the season's winning-record method
#     IF the result is True:
#         INCREASE winning_seasons by 1

#     IF this season's wins exceed most_wins_season's wins:
#         SET most_wins_season to this season

#     IF this season's win percentage exceeds highest_percentage_season's:
#         SET highest_percentage_season to this season

#     CALL this season's goal-differential method
#     IF its result exceeds greatest_differential_season's method result:
#         SET greatest_differential_season to this season

# DISPLAY total_records
# DISPLAY winning_seasons
# DISPLAY the team name, year, and wins for most_wins_season
# DISPLAY the team name, year, and win percentage for highest_percentage_season
# DISPLAY the team name, year, and calculated goal differential
#     for greatest_differential_season

# CREATE an empty list called season_data

# FOR each season in team_seasons:
#     CALL the season's dictionary method
#     APPEND the returned dictionary to season_data

# CREATE a Pandas DataFrame from season_data

# SAVE the DataFrame to "hockey_team_statistics.csv"
#     WITHOUT including the DataFrame's row index

# DISPLAY a message confirming that the CSV was saved
