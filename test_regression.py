import unittest
from main import compile_policy, evaluate

class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.rule = dict(id='r1', event_type='evaluation', field='result', equals='passed')

    def test_duplicate_ids(self):
        with self.assertRaises(ValueError):
            compile_policy({'requirements':[self.rule,self.rule]})

    def test_matching_event(self):
        result = evaluate([self.rule],[{'type':'evaluation','result':'passed'}])
        self.assertEqual(result['satisfied'],1)

    def test_missing_or_wrong_event(self):
        for events in ([], [{'type':'evaluation','result':'failed'}], [{'type':'other','result':'passed'}]):
            with self.subTest(events=events):
                self.assertEqual(evaluate([self.rule],events)['satisfied'],0)
