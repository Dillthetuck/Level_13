# ==============================================================================
# Level #14 Assignment - IS 303 (Hilton)
# Historical Hockey Team Statistics Web Scraper
# ==============================================================================
#
# Objective:
# Build a Python program that collects historical hockey team statistics from:
# https://www.scrapethissite.com/pages/forms/
#
# The website contains hockey team statistics across multiple seasons and pages.
# Collect the data, create objects for each team-season record, and export a CSV.
#
# ------------------------------------------------------------------------------
# Class Requirements: TeamSeason
# ------------------------------------------------------------------------------
# Each object represents one team during one season.
#
# Attributes:
#   - Team name
#   - Year
#   - Wins
#   - Losses
#   - Overtime losses
#   - Win percentage
#   - Goals for
#   - Goals against
#
# Methods:
#   - Calculate the team's goal differential.
#   - Determine whether the team had a winning record.
#   - Convert the object into a dictionary for use with Pandas.
#
# ------------------------------------------------------------------------------
# Program Requirements
# ------------------------------------------------------------------------------
#   1. Download the website using Python (requests).
#   2. Use Beautiful Soup to locate the statistics table.
#   3. Loop through all available pages (pagination).
#   4. Create one TeamSeason object for each team-season record.
#   5. Store the objects in a list.
#   6. Use the object methods as part of the program's summary.
#   7. Convert the objects into dictionaries.
#   8. Create a Pandas DataFrame.
#   9. Save the results to hockey_team_statistics.csv.
#
# Techniques to use: requests, Beautiful Soup, loops, functions, and pagination.
#
# ------------------------------------------------------------------------------
# Console Summary Output
# ------------------------------------------------------------------------------
#   - Total number of records collected
#   - Number of team-seasons with winning records
#   - Team-season with the most wins
#   - Team-season with the highest win percentage
#   - Team-season with the greatest goal differential
#
# ------------------------------------------------------------------------------
# Deliverables
# ------------------------------------------------------------------------------
#   - Python file(s)
#   - Generated hockey_team_statistics.csv file
# ==============================================================================