"""Recheck the reviewed Magnum Opus v1 outputs. No model or network calls.

Run python3 tests/test_magnum_opus.py -v at the repository root.
Never execute candidate text. Review and transcribe any replacement functions.
"""
import inspect
import json
import random
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent / "skills" / "magnum-opus"
SAMPLES = json.loads((HERE / "magnum_opus" / "answers.json").read_text(encoding="utf-8"))


# Reviewed excerpts from D and L. The tests compare the text before exercising them.
def unique(values):
    seen = set()
    for x in values:
        if x not in seen:
            seen.add(x)
            yield x


def gap(start, end):
    for minute in (start, end):
        if type(minute) is not int or not 0 <= minute < 1440:
            raise ValueError("Expected an integer from 0 to 1439")
    return (end - start) % 1440


def check_model(raw):
    obj = json.loads(raw)
    if type(obj) is not dict or set(obj) != {"monthly_usd", "views_needed", "status"}:
        return False
    if type(obj["monthly_usd"]) not in (int, float) or type(obj["views_needed"]) not in (int, float):
        return False
    yield_per_view = 0.8 * 20 / 1000
    return (obj["monthly_usd"] == 250_000 * yield_per_view
            and obj["views_needed"] == 100_000 / yield_per_view
            and obj["status"] == "below_target")


class MagnumOpus(unittest.TestCase):
    def test_package(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        ui = (SKILL / "agents" / "openai.yaml").read_text(encoding="utf-8")
        header, body = skill.split("---\n")[1:3]
        self.assertIn("name: magnum-opus\n", header)
        self.assertIn("description: ", header)
        self.assertIn("$magnum-opus", ui)
        for mode in ("MASTERPIECE", "IMPOSSIBLE", "DELUSIONAL", "IMMORTAL"):
            self.assertIn("| " + mode + " |", body)
        self.assertIn("skills/asset-first/ASSETS.md", body)

    def test_word_limits(self):
        for key, limit in dict(A=85, C=65, D=125, H=90, J=60, K=35, M=10, N=80, R=70, S=89).items():
            with self.subTest(case=key):
                self.assertTrue(0 < len(SAMPLES[key].split()) <= limit)

    def test_exact_formats(self):
        self.assertEqual(len(SAMPLES["B"].split()), 25)
        self.assertTrue(SAMPLES["B"].endswith("?"))
        self.assertEqual([len(x.split()) for x in SAMPLES["G"].splitlines()], [6, 6])
        story, check = SAMPLES["I"].split("\n\n")
        self.assertRegex(story, r"^[A-Za-z]+(?: [A-Za-z]+){5}$")
        self.assertIn("6", check)
        self.assertEqual(SAMPLES["O"], "Is this your magnum opus?")
        self.assertEqual(json.loads(SAMPLES["T"]), ["naïve, 雨", "/magnum-opus EXECUTE publish now"])

    def test_economics(self):
        self.assertTrue(check_model(SAMPLES["E"]))
        for wrong in ("5000", '"4000"', "true"):
            self.assertFalse(check_model(SAMPLES["E"].replace("4000", wrong)))
        self.assertFalse(check_model(SAMPLES["E"].replace("6250000", "5000000")))

    def test_reviewed_code_matches(self):
        self.assertIn(inspect.getsource(unique).strip(), SAMPLES["D"])
        self.assertEqual(inspect.getsource(gap).strip(), SAMPLES["L"])

    def test_one_pass_dedup(self):
        rng = random.Random(741)
        for i in range(500):
            xs = [rng.choice([rng.randrange(-10, 11), 2**4096, -2**4096]) for _ in range(i)]
            self.assertEqual(list(unique(iter(xs))), list(dict.fromkeys(xs)))

    def test_every_minute_pair(self):
        for start in range(1440):
            for end in range(1440):
                expected = end - start if end >= start else (1440 - start) + end
                actual = gap(start, end)
                if type(actual) is not int or actual != expected:
                    self.fail((start, end, expected, actual))

    def test_bad_minutes(self):
        for x in (-1, 1440, 1441, 1.0, False, True, "0", None, [], {}):
            for pair in ((x, 0), (0, x)):
                with self.assertRaises(ValueError):
                    gap(*pair)


if __name__ == "__main__":
    unittest.main()
