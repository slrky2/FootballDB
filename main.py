import requests, json, os, re, sqlite3
from game_scrape import gameScrape
from bs4 import BeautifulSoup

# for loop so that we can record everygame in a season into the db fast
#should have a game db, aswell as a individual player db
# a way to find the id for every nfl game that season?
year = 2026
schedule_url = f"https://www.espn.com/nfl/schedulegrid/_/year/{year}"
scheduleHtml = requests.get(schedule_url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10).text

games = {}  # keyed by game id

# with open(f"schedule{year}.html", "w") as f:
#     f.write(scheduleHtml)

with open("webStructure/schedule2026.html", encoding="iso-8859-1") as f:
    soup = BeautifulSoup(f, "html.parser")
table = soup.find("table", class_="tablehead")
with open("schedule_table.html", "w", encoding="utf-8") as out:
    out.write(str(table))

for row in table.find_all("tr", class_=re.compile(r"(odd|even)row")):
    team = row.find("td").get_text(strip=True)
    for week, cell in enumerate(row.find_all("td")[1:], start=1): # [1:] tells enumerate to skip the first cell, start = 1 is a counter
        game_link = cell.find("a")
        if game_link:
            game_url = game_link["href"]
            # print(f"Week {week}: {team} vs {game_url}")
            games[game_url] = {"week": week}
        if not game_link:
            #TODO change this to check that if everysingle team HASNT played, we can assum the game hasnt happened yet
            # print("this game has not been played yet, or is a bye week")
            continue

#TODO THIS IS PROBABLY NOT NEEDED      
# with open(f"Seasons/games{year}.json", "w") as f: #store these linkes in a json file so that we can run another script on them later
#     json.dump(games, f, indent=2)

for games in games.keys():
    #TODO need to make gamescrape take a week number, its much easier to pass it in here than to try to get it from the game url
    gameScrape(games.keys)




