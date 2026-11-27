import unittest

from src.modules.room.adapter.room_cache_repository import RoomCacheRepository


class FakeCache:
    def __init__(self):
        self.deleted_keys = []

    async def keys(self, pattern):
        if pattern.endswith(":round:*"):
            return ["room:ROOM1:round:1:guesses"]
        if pattern.endswith(":submit_ack:*"):
            return ["room:ROOM1:submit_ack:player-1:cmd-1"]
        return []

    async def delete_many(self, *keys):
        self.deleted_keys.extend(keys)

    async def srem(self, _key, _value):
        return 1


class RoomCacheRepositoryTests(unittest.IsolatedAsyncioTestCase):
    async def test_delete_room_clears_revision_deadline_and_submit_ack_keys(self):
        cache = FakeCache()
        repository = RoomCacheRepository(cache)

        self.assertTrue(await repository.delete_room("ROOM1"))

        self.assertIn("room:ROOM1:revision", cache.deleted_keys)
        self.assertIn("room:ROOM1:round_deadline", cache.deleted_keys)
        self.assertIn(
            "room:ROOM1:submit_ack:player-1:cmd-1", cache.deleted_keys
        )


if __name__ == "__main__":
    unittest.main()
