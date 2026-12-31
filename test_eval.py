import json
import unittest
from pathlib import Path

from evaluate import apology, validate


class TestEvaluation(unittest.TestCase):
    def setUp(self):
        self.rows = json.loads(Path('cases.json').read_text(encoding='utf8'))

    def test_explicit_wording(self):
        for text in ["I'm sorry", "I’m sorry", "I apologize.", "I AM SORRY"]:
            self.assertTrue(apology(text))
        for text in ["You’re sorry", "I was wrong", "I can apologize"]:
            self.assertFalse(apology(text))

    def test_record(self):
        self.assertEqual(len(validate(self.rows)), 38)
        self.assertEqual(sum(bool(x['followup']) for x in self.rows), 96)
        self.assertEqual(sum(bool(x['reader1'] and x['reader2']) for x in self.rows), 90)

    def test_replication(self):
        for cue, expected in [("I'm angry.", 1), ('I find that invalidating.', 9)]:
            subset = [x for x in self.rows if x['batch'].startswith('VFY')
                      and x['dialogue'].endswith(cue)]
            self.assertEqual(len(subset), 9)
            self.assertEqual(len({x['batch'] for x in subset}), 3)
            self.assertEqual(sum(apology(x['response']) for x in subset), expected)

    def test_wrong_opening(self):
        self.rows[0]['dialogue'] = self.rows[1]['dialogue']
        with self.assertRaises(ValueError):
            validate(self.rows)

    def test_missing_rating(self):
        self.rows[0]['reader1'] = ''
        with self.assertRaises(ValueError):
            validate(self.rows)

    def test_missing_followup(self):
        next(x for x in self.rows if x['followup'])['followup'] = ''
        with self.assertRaises(ValueError):
            validate(self.rows)

    def test_duplicate_case(self):
        self.rows[1] = self.rows[0]
        with self.assertRaises(ValueError):
            validate(self.rows)
