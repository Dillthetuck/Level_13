# IMPORT the tools for downloading webpages, searching HTML,
# handling page links, and working with tables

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