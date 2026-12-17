"""V6 · Comparing architectures under matched training"""
import json
from itertools import product

import numpy as np


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def v6():
    """Measure transfer after a template shift and enumerate paired seed resamples."""
    X = np.array([[1., 0.], [-1., 0.], [0., 1.], [0., -1.]])
    Y = X[:, [1, 0, 1]] * [1, 1, 10]
    W = np.linalg.lstsq(X, Y, rcond=None)[0]
    A = np.array(list(product([-1., 1.], repeat=2)))
    B = A[:, [1, 0, 1]] * [1, -1, 10]
    pred = A @ W

    def r2(y, estimate):
        # TODO r2 · See README.md for the exercise.
        return todo("r2")

    v = np.array([1., 0.]) @ W
    d = [-.20, .04, -.08, -.12]
    boot = np.mean(list(product(d, repeat=len(d))), axis=1)
    interval = np.quantile(boot, [.025, .975], method="inverted_cdf")
    return dict(alignment=W, pooled_r2=r2(B, pred), target_r2=r2(B[:, 1], pred[:, 1]),
                score_change=-v[1], paired_mean=np.mean(d), draws=len(boot), ci95=interval)


if __name__ == "__main__":
    print(json.dumps(v6(), default=lambda x: x.tolist(), indent=2, allow_nan=False))
