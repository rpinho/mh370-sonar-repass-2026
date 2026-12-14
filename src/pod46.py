"""Q46: posterior of q (deep-tow detection probability for wreck-like targets) from wrecks found vs expected.
n ~ Poisson(q * Lambda), q ~ U(0,1), Lambda from Monte Carlo draws of a denominator. FREEZE section 5 + amendment A2.
Writes results/pod46.json and work/q_draws.npy (primary posterior draws)."""
import json, pathlib
import numpy as np
from scipy import stats

ROOT = pathlib.Path(__file__).resolve().parents[1]
rng = np.random.default_rng(46)
QG = np.linspace(0.0005, 0.9995, 1000)


def post(lam, n):
    lam = rng.choice(lam, min(lam.size, 20000), replace=False)
    L = np.array([stats.poisson.pmf(n, q * lam).mean() for q in QG])
    return L / L.sum(), lam


def summ(p, n, lam):
    cdf = np.cumsum(p); pct = lambda x: float(np.interp(x, cdf, QG))
    return {"n": n, "Lambda_pct": [float(x) for x in np.percentile(lam, [5, 50, 95])],
            "median": pct(0.5), "ci90": [pct(0.05), pct(0.95)], "ci90_width": pct(0.95) - pct(0.05),
            "P_q_ge_0.9": float(p[QG >= 0.9].sum()), "P_q_lt_0.5": float(p[QG < 0.5].sum()), "P_q_lt_0.3": float(p[QG < 0.3].sum()),
            "null_q0.9_P_n_le_obs": float(stats.poisson.cdf(n, 0.9 * lam).mean()),
            "P_n_ge_obs_at_q1": float(stats.poisson.sf(n - 1, lam).mean()),
            "Lambda_needed_median_if_q0.9": float(n / 0.9)}


z = np.load(ROOT / "work/base_rate_draws.npz")
old = np.load(ROOT / "results/lead46_lambda_draws.npz")  # copy of mh370_search_theory_1213/lead46_detection/work/lambda_draws.npz
lam46 = np.asarray(old[old.files[0]]).ravel()
out = {}
p, lam = post(z["total"], 4); out["primary_n4_all_eras"] = summ(p, 4, lam)
np.save(ROOT / "work/q_draws.npy", rng.choice(QG, 20000, p=p))
for name, L in [("hist_n2_new_pre1946", z["historic"]), ("hist_n2_lead46", lam46),
                ("hist_n2_pooled", np.concatenate([rng.choice(z["historic"], 20000), rng.choice(lam46, 20000)]))]:
    p2, l2 = post(L, 2); out[name] = summ(p2, 2, l2)
p3, l3 = post(z["modern"], 2); out["modern_n2_new"] = summ(p3, 2, l3)
P = out["primary_n4_all_eras"]
out["verdict"] = {"official_0.9_contradicted": P["null_q0.9_P_n_le_obs"] < 0.05, "denominator_limited": P["ci90_width"] > 0.6,
                  "count_exceeds_denominator": P["P_n_ge_obs_at_q1"] < 0.05}
(ROOT / "results/pod46.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
