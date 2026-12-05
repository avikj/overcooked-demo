import json
import os
import tempfile
import unittest
from unittest.mock import MagicMock

import game


class DummySpecAgent:
    def __init__(self, tag="default"):
        self.tag = tag
        self.agent_index = None
        self.mdp = None
        self.was_reset = False

    def set_agent_index(self, agent_index):
        self.agent_index = agent_index

    def set_mdp(self, mdp):
        self.mdp = mdp

    def reset(self):
        self.was_reset = True

    def action(self, state):
        return game.Action.STAY, {}


class TestAgentSpecLoading(unittest.TestCase):
    def test_agent_spec_json_loads_and_sets_index(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            agent_folder = os.path.join(tmpdir, "CustomSpecBot")
            os.makedirs(agent_folder)
            with open(os.path.join(agent_folder, "agent_spec.json"), "w") as f:
                json.dump(
                    {
                        "module": "test_agent_loading",
                        "class": "DummySpecAgent",
                        "kwargs": {"tag": "verified"},
                    },
                    f,
                )
            game._configure(max_game_time=30, agent_dir=tmpdir)
            g = game.OvercookedGame(
                layouts=["cramped_room"],
                playerZero="human",
                playerOne="CustomSpecBot",
            )
            loaded = g.npc_policies["CustomSpecBot_1"]
            self.assertIsInstance(loaded, DummySpecAgent)
            self.assertEqual(loaded.tag, "verified")
            self.assertEqual(loaded.agent_index, 1)


if __name__ == "__main__":
    unittest.main()
