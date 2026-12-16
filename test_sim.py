import unittest
from sim import run_evolution


class TestMotionVisionSim(unittest.TestCase):
    def test_deterministic_evolution_improves_or_preserves_fitness(self):
        r1 = run_evolution(generations=20, pop_size=16, seed=7)
        r2 = run_evolution(generations=20, pop_size=16, seed=7)
        self.assertEqual(r1, r2)
        self.assertEqual(len(r1["milestones"]), 3)
        self.assertGreaterEqual(r1["milestones"][-1]["fitness"], r1["milestones"][0]["fitness"])


if __name__ == "__main__":
    unittest.main()
