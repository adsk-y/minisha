import hashlib
import random
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import minisha


class Sha256Tests(unittest.TestCase):
    def test_known_vectors_and_random_inputs(self):
        if not minisha.BINARY.is_file():
            self.skipTest("build the C binary first with make")
        cases = [
            b"",
            b"abc",
            b"hello world",
            bytes(range(256)),
            b"a" * 55,
            b"a" * 56,
            b"a" * 64,
            b"a" * 1000,
        ]
        rng = random.Random(20261130)
        cases += [bytes(rng.randrange(256) for _ in range(n)) for n in (1, 63, 65, 4096)]

        for data in cases:
            with self.subTest(length=len(data)):
                self.assertEqual(
                    minisha.hexdigest(data),
                    hashlib.sha256(data).hexdigest(),
                )

    def test_file_path_matches_stdin(self):
        if not minisha.BINARY.is_file():
            self.skipTest("build the C binary first with make")
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.bin"
            payload = b"file contents\n" * 100
            path.write_bytes(payload)
            self.assertEqual(
                minisha.file_hexdigest(path),
                hashlib.sha256(payload).hexdigest(),
            )

    def test_missing_binary_has_actionable_error(self):
        with patch.object(minisha, "BINARY", Path("/nonexistent/minisha-cli")):
            with self.assertRaisesRegex(FileNotFoundError, "run make"):
                minisha.hexdigest(b"abc")


if __name__ == "__main__":
    unittest.main()
