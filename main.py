import pandas as pd
import os
from nba_api.stats.static import players
from nba_api.stats.endpoints import playergamelog
from nba_api.stats.endpoints import leaguegamelog

# Close all excel files related to this project before running, or else an error will occur!

# Gets league data for 24-25, 25-26, 26-27 seasons
def get_szn_data(szn, refresh=False):
    path = f"Season Data/{szn}.csv"
    # Checks if the data already exists in path
    if os.path.exists(path) and not refresh:
        return pd.read_csv(path)
    # Creates new data spreadsheet
    szn = leaguegamelog.LeagueGameLog(season=szn, player_or_team_abbreviation='P').get_data_frames()[0]
    os.makedirs('Season Data', exist_ok=True)
    szn.to_csv(path, index=False)
    return szn

# Iterates through each season and combines them into one list
frames = []
seasons = ['2024-25', '2025-26', '2026-27']
for s in seasons:
    df = get_szn_data(s, refresh=(s == '2026-27'))
    df['Season'] = s
    frames.append(df)

# Creates new concatenated list
league_data = pd.concat(frames, ignore_index=True)
league_data['GAME_DATE'] = pd.to_datetime(league_data['GAME_DATE']) # Converts into real dates for pandas to understand
league_data = league_data.sort_values(['PLAYER_ID', 'SEASON_ID', 'GAME_DATE']).reset_index(drop=True) # Sorts player_id, season_id, and game_date in alphabetical/chronological order (oldest to newest)
league_data.to_excel('League Data.xlsx', index=False)

# Creating global variables
player_name = 0
player_id = []

# Obtaining player's information
def get_player():
    while True:
        # Getting player from user
        player = input("Enter a player's full name you'd like to predict: ")
        player_info = players.find_players_by_full_name(player)

        if player_info != []:
            global player_name
            global player_id
            player_name = player_info[0]['full_name']
            player_id.append(player_info[0]['id'])
            break
        else:
            print('Invalid player name, input again')

get_player()

# Gets player's stats from league_data for that certain player
player_stats = league_data.loc[league_data.PLAYER_ID.isin(player_id)]
player_stats.to_excel("Player's Stats.xlsx", index=False)


results = pd.DataFrame({'Season ID', 'Game Date', 'Actual Points', 'Last 5 Games Avg', 'Season avgs'})
print(results)

# Formatting player's most recent completed season stats
'''player_stats = playergamelog.PlayerGameLog(player_id=player_id, season='2025-26')
player_stats = player_stats.get_data_frames()[0]
player_stats.to_excel("Player's Stats.xlsx", index=False)

# Obtaining player's avg points from completed season/last 5 games
game_date = player_stats.GAME_DATE.iloc[:]
actual_pts = player_stats.PTS.iloc[:]
season_avg = player_stats.PTS.iloc[:].mean()
last_5_avg = player_stats.PTS.iloc[0:5].mean()

avg_scores = pd.DataFrame({'Game Date': [game_date], 'Actual Points': [actual_pts], \
'Last 5 Games Avg': [last_5_avg], 'Recent Season Avg': [season_avg]}, index=[player_name])

avg_scores.to_excel('Results.xlsx', index=False)'''