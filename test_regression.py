import unittest
from main import compile_policy, evaluate

class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.rule = dict(id='r1', event_type='evaluation', field='result', equals='passed')

    def test_duplicate_ids(self):
        with self.assertRaises(ValueError):
            compile_policy({'requirements':[self.rule,self.rule]})

    def test_matching_event(self):
        result = evaluate([self.rule],[{'type':'evaluation','result':'passed','action_id':'a'}],action_id='a')
        self.assertEqual(result['satisfied'],1)

    def test_missing_or_wrong_event(self):
        for events in ([], [{'type':'evaluation','result':'failed'}], [{'type':'other','result':'passed'}]):
            with self.subTest(events=events):
                self.assertEqual(evaluate([self.rule],[dict(e,action_id='a') for e in events],action_id='a')['satisfied'],0)

    def test_cross_action_evidence(self):
        for event in ({'type':'evaluation','result':'passed','action_id':'b'}, {'type':'evaluation','result':'passed'}):
            self.assertEqual(evaluate([self.rule],[event],action_id='a')['satisfied'],0)

    def test_empty_action_id(self):
        with self.assertRaises(ValueError):
            evaluate([self.rule],[],action_id='')
