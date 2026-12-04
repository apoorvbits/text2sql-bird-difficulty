"""Checks for the hand-written statistics in analysis.py (run: python test_stats.py)."""
import numpy as np
from scipy import stats
from sklearn.linear_model import LogisticRegression

from analysis import holm, logit_cluster, mcnemar_exact, wilson

# Wilson interval: textbook example 81/263 -> (0.2553, 0.3662) (Brown, Cai & DasGupta style check)
lo, hi = wilson(81, 263)
assert abs(lo - 0.2553) < 1e-3 and abs(hi - 0.3662) < 1e-3, (lo, hi)
# exact McNemar equals a two-sided exact binomial test on the discordant pairs
for b, c in [(3, 11), (10, 10), (0, 7), (25, 12)]:
    assert abs(mcnemar_exact(b, c) - stats.binomtest(min(b, c), b + c, 0.5).pvalue) < 1e-9
# Holm
assert np.allclose(holm([0.01, 0.04, 0.03]), [0.03, 0.06, 0.06])
# logistic regression coefficients equal an unpenalized fit
rng = np.random.default_rng(0)
X = rng.normal(size=(500, 3))
y = (rng.random(500) < 1 / (1 + np.exp(-(0.3 + X @ [1.0, -0.5, 0.0])))).astype(float)
fit = logit_cluster(np.hstack([np.ones((500, 1)), X]), y, rng.integers(0, 11, 500))
sk = LogisticRegression(C=np.inf, max_iter=5000, tol=1e-10).fit(X, y)
assert np.allclose(fit["beta"], np.r_[sk.intercept_, sk.coef_[0]], atol=1e-4), (fit["beta"], sk.coef_)
# with one observation per cluster, CR1 equals the HC1-style robust covariance
fit1 = logit_cluster(np.hstack([np.ones((500, 1)), X]), y, np.arange(500))
p = 1 / (1 + np.exp(-(np.hstack([np.ones((500, 1)), X]) @ fit1["beta"])))
Xc = np.hstack([np.ones((500, 1)), X])
Hinv = np.linalg.inv(Xc.T @ (Xc * (p * (1 - p))[:, None]))
u = Xc * (y - p)[:, None]
V = (500 / 499) * (499 / 496) * Hinv @ (u.T @ u) @ Hinv
assert np.allclose(fit1["V"], V)
print("all statistics checks passed")
