import json
import unittest

from src.modules.game_round.adapter.round_cache_repository import GuessCacheRepository
from src.shared.domain.entities import PlayerGuess


class FakeCache:
    def __init__(self):
        self.hashes = {}

    async def hsetnx(self, key, field, value):
        cache = self.hashes.setdefault(key, {})
        if field in cache:
            return False
        cache[field] = json.loads(value)
        return True

    async def hgetall(self, key):
        return self.hashes.get(key, {})


class GuessCacheRepositoryTests(unittest.IsolatedAsyncioTestCase):
    async def test_duplicate_submit_does_not_replace_first_guess(self):
        repository = GuessCacheRepository(FakeCache())
        first = PlayerGuess("player-1", "Player", 20)
        retry = PlayerGuess("player-1", "Player", 80)

        self.assertTrue(await repository.save("ROOM1", 1, first))
        self.assertFalse(await repository.save("ROOM1", 1, retry))

        guesses = await repository.find_all("ROOM1", 1)
        self.assertEqual(len(guesses), 1)
        self.assertEqual(guesses[0].guess_number, 20)


if __name__ == "__main__":
    unittest.main()
