from __future__ import annotations

from pathlib import Path
import tempfile
import unittest

from worldmodel.engine import WorldModelEngine


PROJECT = Path(__file__).resolve().parents[1]


class StoreTests(unittest.TestCase):
    def test_tampering_is_detected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            engine = WorldModelEngine(
                Path(directory),
                PROJECT / "profiles",
            )
            state = engine.boot("windows_xp", seed=4)
            object_path = Path(directory) / "objects" / f"{state.state_hash}.json"
            text = object_path.read_text(encoding="utf-8")
            object_path.write_text(text.replace("windows_xp", "tampered", 1), encoding="utf-8")
            with self.assertRaises(ValueError):
                engine.current()

    def test_unsafe_reference_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            engine = WorldModelEngine(
                Path(directory),
                PROJECT / "profiles",
            )
            engine.boot("windows_xp")
            with self.assertRaises(ValueError):
                engine.save("../escape")


if __name__ == "__main__":
    unittest.main()

