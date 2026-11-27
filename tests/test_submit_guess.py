import unittest

from src.modules.game_round.use_cases.submit_guess import SubmitGuessUseCase
from src.shared.domain.entities import PlayerGuess


class FakeGuessRepository:
    def __init__(self):
        self.guesses = {}

    async def save(self, room_id, round_id, guess):
        key = (room_id, round_id, guess.player_id)
        if key in self.guesses:
            return False
        self.guesses[key] = guess
        return True

    async def find_all(self, room_id, round_id):
        return [
            guess
            for (saved_room, saved_round, _), guess in self.guesses.items()
            if saved_room == room_id and saved_round == round_id
        ]


class SubmitGuessUseCaseTests(unittest.IsolatedAsyncioTestCase):
    async def test_duplicate_submit_returns_the_original_guess(self):
        repository = FakeGuessRepository()
        use_case = SubmitGuessUseCase(repository)

        first = await use_case.execute("ROOM1", 1, "player-1", "Player", 20)
        duplicate = await use_case.execute("ROOM1", 1, "player-1", "Player", 80)

        self.assertTrue(first["success"])
        self.assertTrue(duplicate["success"])
        self.assertTrue(duplicate["duplicate"])
        self.assertEqual(duplicate["guess"]["guess_number"], 20)


if __name__ == "__main__":
    unittest.main()
