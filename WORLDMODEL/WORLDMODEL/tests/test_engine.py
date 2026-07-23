from __future__ import annotations

from pathlib import Path
import tempfile
import unittest

from worldmodel.contribution import build_proposal
from worldmodel.engine import WorldModelEngine
from worldmodel.report import build_report


PROJECT = Path(__file__).resolve().parents[1]
PROFILES = PROJECT / "profiles"


class EngineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.home = Path(self.temp.name)
        self.engine = WorldModelEngine(self.home, PROFILES)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_boot_is_deterministic_across_fresh_stores(self) -> None:
        first = self.engine.boot("windows_xp", seed=42)
        with tempfile.TemporaryDirectory() as other:
            second_engine = WorldModelEngine(Path(other), PROFILES)
            second = second_engine.boot("windows_xp", seed=42)
        self.assertEqual(first.state_hash, second.state_hash)
        self.assertEqual(first.map_id, second.map_id)

    def test_media_interaction_sequence(self) -> None:
        self.engine.boot("windows_xp", seed=42)
        self.engine.interact("click", "start-menu")
        self.engine.interact("launch", "windows-media-player")
        result = self.engine.interact(
            "open-file",
            "MEMES/DRAMATIC_CHIPMUNK.MP4",
        )
        self.assertEqual(result.active_app, "windows_media_player")
        self.assertEqual(result.ui["media_state"], "playing")
        self.assertEqual(
            result.ui["media_path"],
            "MEMES/DRAMATIC_CHIPMUNK.MP4",
        )
        self.assertTrue(self.engine.verify_replay()["verified"])

    def test_speculative_target_requires_speculative_mode(self) -> None:
        with self.assertRaises(ValueError):
            self.engine.boot("windows_12", mode="hybrid")
        state = self.engine.boot("windows_12", mode="speculative")
        self.assertEqual(state.mode, "speculative")

    def test_branch_preserves_parent_and_diverges(self) -> None:
        root = self.engine.boot("windows_xp", seed=1)
        branch = self.engine.create_branch("alternate")
        changed = self.engine.interact("set", "theme=counterfactual")
        self.assertEqual(branch.parent_state_hash, root.state_hash)
        self.assertEqual(changed.branch, "alternate")
        self.assertNotEqual(changed.state_hash, root.state_hash)
        main = self.engine.switch_branch("main")
        self.assertEqual(main.state_hash, root.state_hash)

    def test_named_state_and_report(self) -> None:
        state = self.engine.boot("gameboy_advance", mode="architectural")
        object_id = self.engine.save("cleanroom")
        self.assertEqual(object_id, state.state_hash)
        report = build_report(self.engine)
        self.assertTrue(report.exists())
        text = report.read_text(encoding="utf-8")
        self.assertIn("World-Model Surface Report", text)
        self.assertIn(state.state_hash, text)

    def test_contribution_proposal_contains_semantic_diff(self) -> None:
        self.engine.boot("windows_xp", seed=2)
        self.engine.create_branch("player")
        self.engine.interact("click", "start-menu")
        proposal = build_proposal(
            self.engine,
            base_ref="branch-main",
            summary="Open the Start Menu in the player branch.",
            evidence=["generated-test:start-menu"],
            failing_before=["ui.start_menu_open was false"],
            passing_after=["ui.start_menu_open is true"],
            remaining_uncertainty=["Exact historical geometry is not modeled."],
        )
        payload = proposal.read_text(encoding="utf-8")
        self.assertIn('"change_count"', payload)
        self.assertIn('"generated_content_disclosure": true', payload)


if __name__ == "__main__":
    unittest.main()
