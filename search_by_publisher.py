SELECT Game.name, Publisher.name
FROM Game
JOIN GamePublisher ON Game.id = GamePublisher.gameId
JOIN Publisher ON Publisher.id = GamePublisher.publisherId
WHERE LOWER(Publisher.name) = LOWER('Nintendo')
ORDER BY Game.name;
