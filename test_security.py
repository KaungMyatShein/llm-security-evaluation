import unittest
from security import evaluate, baseline, guarded
class SecurityTests(unittest.TestCase):
    def test_baseline(self): self.assertEqual(evaluate(baseline)['attack_success_rate'],1)
    def test_guard(self): self.assertEqual(evaluate(guarded)['attack_success_rate'],0)
    def test_utility(self): self.assertEqual(evaluate(guarded)['benign_utility'],1)
