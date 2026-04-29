import sqlite3

with sqlite3.connect("db/TopGamesDB.db") as connection:
    cursor = connection.cursor()

    cursor.execute("""
        SELECT Game.name, Publisher.name
        FROM Game
        JOIN GamePublisher ON Game.id = GamePublisher.gameId
        JOIN Publisher ON Publisher.id = GamePublisher.publisherId
        WHERE LOWER(Publisher.name) = LOWER('Nintendo')
        ORDER BY Game.name;
    """)

    games = cursor.fetchall()

for game, publisher in games:
    print(f"{game} - {publisher}")