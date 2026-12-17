import unittest
import numpy as np
from lab import v6


def check(x, y):
    np.testing.assert_allclose(x, y, rtol=1e-9, atol=1e-9)


class ChapterV6(unittest.TestCase):
    def test_experiment(self):
        r = v6()
        check(r['alignment'], [[0, 1, 0], [1, 0, 10]])
        check(r['pooled_r2'], 1-4/102)
        check(r['target_r2'], -3)
        check(r['score_change'], -1)
        check(r['paired_mean'], -.09)
        check(r['draws'], 4**4)
        check(r['ci95'], [-.17, 0])


if __name__ == "__main__":
    unittest.main()
