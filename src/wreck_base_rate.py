"""Independent base rate: expected shipwrecks inside the MH370 phase-2 sonar footprint.

Route-flux model. For each route family / era k:
    E_k = N_voyages_k * f_cross_k * p_leg_k * (L_in_k / L_leg_k)
where f_cross is the fraction of that family's tracks that cross the searched segment of the
7th arc, p_leg the probability a voyage is lost in open water (foundered, burned, or posted
missing) on the open-ocean leg that contains the crossing, L_leg that leg's length, and
L_in = W / sin(theta) the track length inside a strip of width W crossed at angle theta.
Losses are assumed uniform in distance along the open-ocean leg (stated limitation).
Presence-based components (WWII area density, fishing, whaling) use
    E = density or vessel-years in strip * loss rate * years.
All inputs and their provenance are documented in refs/wreck_base_rate.md.
numpy only, seeded. Run: .venv/bin/python -I src/wreck_base_rate.py
"""
import json
import os
import sys

import numpy as np
import pathlib

SEED = 20261214
N = 200_000
HERE = os.path.dirname(os.path.abspath(__file__))
OUT_JSON = os.path.join(HERE, "..", "refs", "wreck_base_rate.json")

rng = np.random.default_rng(SEED)


def U(a, b):
    return rng.uniform(a, b, N)


def LU(a, b):
    return np.exp(rng.uniform(np.log(a), np.log(b), N))


def gamma(shape):
    return rng.gamma(shape, 1.0, N)


# ---- footprint geometry -------------------------------------------------------------
# Strip along the arc from 39.3S 86.6E to 32.8S 96.3E (~1,000-1,130 km long).
# Imaged (deep-tow + SAS + AUV) ~104,000 km2 -> mean width ~95-115 km. Full area 120,000 km2.
W = U(95.0, 115.0)                      # km, imaged-strip width
A_IMAGED = 104_000.0
A_FULL = 120_000.0
A_strip = W * (A_IMAGED / 105.0)        # km2, scales with W (104k at W=105)


def L_in(theta_lo, theta_hi):
    th = np.radians(U(theta_lo, theta_hi))
    return W / np.sin(th)


comp = {}      # name -> expected count per draw (imaged footprint)
iron = {}      # name -> fraction iron/steel per draw
meta = {}

# 1. VOC outward Cape -> Batavia via Brouwer route, 1616-1795
n = 4722 * U(0.75, 0.90)                # DAS: 4,722 outward voyages 1595-1795 (verified); share post-1616 & via Brouwer route (judgment)
f = U(0.25, 0.65)                       # share of tracks crossing segment (judgment; route ran ~36S via Amsterdam/St Paul 37.8-38.7S)
p = LU(0.0005, 0.003)                   # open-water loss per Cape-Java leg (anchor: ~3 known missing / ~3,900 voyages)
L = U(8000, 11000)
comp["VOC_1616_1795"] = n * f * p * L_in(20, 45) / L
iron["VOC_1616_1795"] = np.zeros(N)
meta["VOC_1616_1795"] = dict(era="1616-1795", propulsion="sail", hull="wood")

# 2. Other East Indiamen + sail to Java/China by the eastern (Brouwer-type) passage, 1700-1849
n = U(10, 60) * 150
f = U(0.20, 0.60)
p = LU(0.0005, 0.004)
L = U(8000, 11000)
comp["other_sail_east_1700_1849"] = n * f * p * L_in(20, 45) / L
iron["other_sail_east_1700_1849"] = np.zeros(N)
meta["other_sail_east_1700_1849"] = dict(era="1700-1849", propulsion="sail", hull="wood")

# 3. Sail via Cape to Sunda Strait / Far East (coal, general), 1850-1879
n = U(150, 600) * 30
f = U(0.20, 0.60)
p = LU(0.0006, 0.004)
L = U(8000, 11000)
comp["sail_east_1850_1879"] = n * f * p * L_in(20, 45) / L
iron["sail_east_1850_1879"] = U(0.05, 0.30)
meta["sail_east_1850_1879"] = dict(era="1850-1879", propulsion="sail", hull="wood/composite/iron")

# 4. Same, 1880-1914 (declining sail, iron/steel hulls dominant)
n = U(100, 500) * 35
f = U(0.20, 0.60)
p = LU(0.0006, 0.004)
L = U(8000, 11000)
comp["sail_east_1880_1914"] = n * f * p * L_in(20, 45) / L
iron["sail_east_1880_1914"] = U(0.50, 0.90)
meta["sail_east_1880_1914"] = dict(era="1880-1914", propulsion="sail", hull="iron/steel mostly")

# 5. Sail bound for Western/South Australia whose track clips the SW end, 1830-1914
n = U(20, 150) * 85
f = U(0.05, 0.30)
p = LU(0.0006, 0.004)
L = U(9000, 12000)
comp["sail_australia_1830_1914"] = n * f * p * L_in(30, 60) / L
iron["sail_australia_1830_1914"] = U(0.20, 0.60)
meta["sail_australia_1830_1914"] = dict(era="1830-1914", propulsion="sail", hull="mixed")

# 6. Steam/motor 1870-1938: Durban/Cape/Mauritius <-> Australia, Cape <-> Far East via south
n = U(200, 1000) * 69
f = U(0.05, 0.35)                       # Durban-Fremantle great circle crosses the SW end; Cape-Fremantle GC passes ~41-42S (computed)
p = LU(0.0001, 0.0008)
L = U(9000, 12000)
comp["steam_1870_1938"] = n * f * p * L_in(30, 60) / L
iron["steam_1870_1938"] = np.ones(N)
meta["steam_1870_1938"] = dict(era="1870-1938", propulsion="steam", hull="iron/steel")

# 7. WWII 1939-45: area density from sinkings with published positions in box 24-40S, 70-105E
#    9 sinkings listed in refs/wreck_base_rate.md (none inside the strip).
R = 6371.0
A_box = R**2 * np.radians(105 - 70) * (np.sin(np.radians(40)) - np.sin(np.radians(24)))
lam_box = gamma(9 + 0.5)                # Jeffreys-type posterior on the box rate given 9 events
w_sp = U(0.3, 1.2)                      # strip at the box's low-traffic southern edge (judgment)
m_unk = U(1.0, 1.6)                     # losses with no published position (judgment)
comp["WWII_1939_1945"] = lam_box * (A_strip / A_box) * w_sp * m_unk
iron["WWII_1939_1945"] = np.ones(N)
meta["WWII_1939_1945"] = dict(era="1939-1945", propulsion="steam/motor", hull="steel")

# 8. Modern merchant 1946-2014
n = U(500, 3000) * 69
f = U(0.05, 0.30)
r = LU(0.001, 0.005)                    # total losses per ship-year (Allianz recent ~0.1%; older decades higher)
f_deep = U(0.10, 0.30)
days = U(12, 20)
p = r * f_deep * days / 365.0
L = U(9000, 12000)
comp["modern_merchant_1946_2014"] = n * f * p * L_in(30, 60) / L
iron["modern_merchant_1946_2014"] = np.ones(N)
meta["modern_merchant_1946_2014"] = dict(era="1946-2014", propulsion="motor", hull="steel")

# 9. Distant-water fishing (tuna longline), 1955-2014: presence-based
present = U(0.05, 1.0) * (A_strip / A_IMAGED)    # mean vessels inside imaged strip at any time
loss = LU(0.002, 0.01)                            # losses per vessel-year
sink_here = U(0.5, 1.0)
comp["fishing_1955_2014"] = present * loss * sink_here * 60
iron["fishing_1955_2014"] = U(0.8, 1.0)
meta["fishing_1955_2014"] = dict(era="1955-2014", propulsion="motor", hull="steel mostly")

# 10. Whalers on offshore grounds, 1790-1880: presence-based
present = U(0.02, 0.4) * (A_strip / A_IMAGED)    # mean whalers inside strip (judgment)
loss = LU(0.002, 0.01)
comp["whaling_1790_1880"] = present * loss * 90
iron["whaling_1790_1880"] = np.zeros(N)
meta["whaling_1790_1880"] = dict(era="1790-1900", propulsion="sail", hull="wood")

# Shared multipliers, applied to every component (correlated across eras):
#  - route-model completeness (traffic not in any listed family), judgment U(1.0, 1.5)
#  - shared bias in the loss-rate anchoring (all p's come from the same thin sources), judgment LU(0.5, 2)
complete = U(1.0, 1.5)
bias = LU(0.5, 2.0)
for k in comp:
    if k == "WWII_1939_1945":
        continue   # area-density component, already carries its own unknown-position multiplier
    comp[k] = comp[k] * complete * bias

total = sum(comp.values())
ironsteel = sum(comp[k] * iron[k] for k in comp)
frac_iron = ironsteel / total
total_full = total * (A_FULL / A_IMAGED)
_modern = comp['modern_merchant_1946_2014'] + comp['fishing_1955_2014']
np.savez_compressed(pathlib.Path(__file__).resolve().parents[1] / 'work/base_rate_draws.npz', total=total, historic=total - _modern, modern=_modern)

# Poisson predictive (actual number present), mixture over lambda
n_pred = rng.poisson(total)


def pct(x):
    q = np.percentile(x, [5, 50, 95])
    return {"p5": float(q[0]), "p50": float(q[1]), "p95": float(q[2]), "mean": float(np.mean(x))}


def ranks(x):
    return np.argsort(np.argsort(x)).astype(float)


share = {k: float(np.mean(comp[k]) / np.mean(total)) for k in comp}
rho = {k: float(np.corrcoef(ranks(comp[k]), ranks(total))[0, 1]) for k in comp}

# era grouping
groups = {
    "1616-1849 sail (wood)": ["VOC_1616_1795", "other_sail_east_1700_1849", "whaling_1790_1880"],
    "1850-1914 sail": ["sail_east_1850_1879", "sail_east_1880_1914", "sail_australia_1830_1914"],
    "1870-1938 steam": ["steam_1870_1938"],
    "1939-1945 WWII": ["WWII_1939_1945"],
    "1946-2014 modern (merchant + fishing)": ["modern_merchant_1946_2014", "fishing_1955_2014"],
}
by_era = {g: pct(sum(comp[k] for k in ks)) for g, ks in groups.items()}
hist_1850_1914 = sum(comp[k] for k in groups["1850-1914 sail"])

out = {
    "seed": SEED,
    "draws": N,
    "footprint": "imaged ~104,000 km2 (strip ~1,000 km x 95-115 km along 7th arc, 39.3S 86.6E to 32.8S 96.3E)",
    "expected_count_imaged": pct(total),
    "expected_count_full_120k": pct(total_full),
    "predictive_count_imaged": {
        "P(N=0)": float(np.mean(n_pred == 0)),
        "P(N>=1)": float(np.mean(n_pred >= 1)),
        "P(N>=2)": float(np.mean(n_pred >= 2)),
        "P(N>=3)": float(np.mean(n_pred >= 3)),
        "p5_p50_p95": [int(v) for v in np.percentile(n_pred, [5, 50, 95])],
    },
    "fraction_iron_steel": pct(frac_iron),
    "expected_iron_steel": pct(ironsteel),
    "expected_wood": pct(total - ironsteel),
    "by_era": by_era,
    "by_component": {k: dict(**pct(comp[k]), share_of_mean=share[k], rank_corr_with_total=rho[k],
                             **meta[k]) for k in comp},
    "sail_1850_1914_expected": pct(hist_1850_1914),
    "consistency_check": {
        "note": "2 historic wrecks reported (wooden coal ship, iron sailing ship). Not an input.",
        "P(Poisson(lambda)>=2) over draws": float(np.mean(n_pred >= 2)),
        "P(>=2 present from 1850-1914 sail alone)": float(np.mean(rng.poisson(hist_1850_1914) >= 2)),
    },
}

if __name__ == "__main__":
    with open(OUT_JSON, "w") as fh:
        json.dump(out, fh, indent=2)
    json.dump(out, sys.stdout, indent=2)
    print()
