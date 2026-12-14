"""Q16 fragmentation model (FREEZE section 3) and C3 leave-one-out.
Per accident: fit N(>=s) = A s^-b from counts_by_size (>= 2 thresholds) or from (n_pieces at s_min, largest piece at N=1).
High-energy = not in-flight breakup and (vs_fpm > 10000 or impact_speed_kt > 250).
MH370: A_777 = (A_i / mass_i) pooled * 175 t; b from high-energy fits. h_s = P(resolvable at sensor far-range resolution d_s).
Resolvable: N(>= 3d) >= 3 or N(>= 10d) >= 1 (Poisson draws).
Writes results/frag.json."""
import json, math, pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
rng = np.random.default_rng(1616)
M_777 = 175.0
S_MIN_UNSTATED = (0.1, 0.5)  # judgment: smallest size counted when a report gives only a piece count


def load():
    acc = []
    for f in ["refs/crash_set_A.json", "refs/crash_set_B.json"]:
        p = ROOT / f
        if p.exists():
            d = json.loads(p.read_text())
            acc += d if isinstance(d, list) else d.get("accidents", list(d.values()))
    return acc


def maxdim(p):
    d = p.get("dims_m")
    if d is None:
        return None
    if isinstance(d, (int, float)):
        return float(d)
    d = [x for x in d if isinstance(x, (int, float))]
    return float(max(d)) if d else None


def fit(a, rng=None):
    """Return (A at s=1 m, b, method) or None. If rng given, draw s_min for count-only fits."""
    cbs = [x for x in (a.get("counts_by_size") or []) if x.get("n") and x.get("min_m")]
    lp = [maxdim(p) for p in (a.get("largest_pieces") or [])]
    lp = sorted([x for x in lp if x], reverse=True)
    pts = [(float(x["min_m"]), float(x["n"])) for x in cbs]
    if lp:
        # rank-size points from listed largest pieces: k-th largest has N(>= s_k) = k
        pts += [(s, k + 1) for k, s in enumerate(lp[:5])]
    if a.get("n_pieces") and not cbs:
        smin = rng.uniform(*S_MIN_UNSTATED) if rng is not None else float(np.mean(S_MIN_UNSTATED))
        pts.append((smin, float(a["n_pieces"])))
    pts = [(s, n) for s, n in pts if s > 0 and n > 0]
    if len({round(s, 3) for s, _ in pts}) < 2:
        return None
    x = np.log([s for s, _ in pts]); y = np.log([n for _, n in pts])
    b, lnA = np.polyfit(x, y, 1)
    b = -b
    if b <= 0.2:
        return None
    return float(math.exp(lnA)), float(b), "counts" if cbs else ("count+largest" if a.get("n_pieces") else "largest only")


def high_energy(a):
    if a.get("inflight_breakup") in (True, "yes", "true", "True"):
        return False
    vs = a.get("vs_fpm") or 0; v = a.get("impact_speed_kt") or 0
    try:
        return float(vs) > 10000 or float(v) > 250
    except Exception:
        return False


def main():
    acc = load()
    facts = json.loads((ROOT / "refs/search_facts.json").read_text())
    # A3: ATSB publishes no deep-tow pixel resolution; its spec is "2 m^3 object reliably to 1000 m range" (OPS pp.54,61).
    # So 3d = 2**(1/3) m (the spec object's size) -> d = 0.42 m for deep-tow and the AUV's same 75 kHz EdgeTech sonar;
    # SAS (ProSAS) 0.1 m (OPS p.59).
    d_s = {"deeptow": 2 ** (1 / 3) / 3, "sas": 0.1, "auv": 2 ** (1 / 3) / 3}
    out = {"accidents": [], "sensor_res_m": d_s}
    fits = {}
    for a in acc:
        f = fit(a)
        he = high_energy(a)
        out["accidents"].append(dict(id=a.get("id"), mass_t=a.get("mass_t"), high_energy=he, fit=f))
        if f and a.get("mass_t"):
            fits[a["id"]] = (f, float(a["mass_t"]), he, a)
    he_ids = [k for k, v in fits.items() if v[2]]
    out["high_energy_fitted"] = he_ids
    # C3: leave-one-out over high-energy fitted cases
    loo = []
    for k in he_ids:
        others = [fits[j] for j in he_ids if j != k]
        if len(others) < 2:
            continue
        Apt = float(np.median([f[0][0] / m for f, m, _, _ in others]))
        bb = float(np.median([f[0][1] for f, _, _, _ in others]))
        (A_k, b_k, meth), m_k, _, a = fits[k]
        pred_N1 = Apt * m_k
        lp = sorted([x for x in (maxdim(p) for p in (a.get("largest_pieces") or [])) if x], reverse=True)
        pred_smax = pred_N1 ** (1 / bb)
        obs_N1 = A_k
        target = "N(>=1m)" if meth == "counts" else "largest piece"
        if target == "N(>=1m)":
            ratio = pred_N1 / obs_N1
        else:
            ratio = pred_smax / lp[0] if lp else None
        loo.append(dict(id=k, target=target, ratio=ratio, within3=bool(ratio is not None and 1 / 3 <= ratio <= 3),
                        pred_N1=pred_N1, fit_N1=obs_N1, pred_smax=pred_smax, obs_smax=lp[0] if lp else None))
    nv = [x for x in loo if x["ratio"] is not None]
    out["C3_loo"] = loo
    out["C3_frac_within3"] = (sum(x["within3"] for x in nv) / len(nv)) if nv else None
    out["C3_pass"] = bool(nv and out["C3_frac_within3"] >= 0.7 and len(nv) >= 3)
    # MH370 model draws
    model_ids = he_ids if len(he_ids) >= 1 else []
    out["piece_model_from"] = model_ids
    if len(model_ids) >= 1:
        he_ids_m = model_ids
        Apts = np.array([fits[j][0][0] / fits[j][1] for j in he_ids_m]); bs = np.array([fits[j][0][1] for j in he_ids_m])
    elif False:
        Apts = np.array([fits[j][0][0] / fits[j][1] for j in he_ids]); bs = np.array([fits[j][0][1] for j in he_ids])
    else:
        Apts = np.array([np.nan]); bs = np.array([np.nan])
    nd = 4000
    out["piece_model"] = dict(A_med=float(np.nanmedian(Apts) * M_777), A_logsd=float(max(0.5, np.nanstd(np.log(Apts)))),
                              b_draws=[float(x) for x in bs], mass_t=M_777)
    h = {}
    for s, d in d_s.items():
        if d is None or not np.isfinite(Apts).all():
            h[s] = rng.uniform(0.5, 1.0, nd).tolist(); continue
        ok = np.empty(nd, bool)
        for i in range(nd):
            j = rng.integers(len(Apts))
            A = Apts[j] * M_777 * math.exp(rng.normal(0, 0.3)); b = bs[rng.integers(len(bs))]
            dd = float(d) * rng.uniform(0.8, 1.25)
            n3 = rng.poisson(A * (3 * dd) ** -b); n10 = rng.poisson(A * (10 * dd) ** -b)
            ok[i] = n3 >= 3 or n10 >= 1
        # h as a beta posterior around the MC fraction (uncertainty from the case spread)
        h[s] = ok.astype(float).tolist()
        h[s] = rng.beta(1 + ok.sum(), 1 + (~ok).sum(), nd).tolist()
    out["h_model_descriptive_median"] = {s: float(np.median(v)) for s, v in h.items()}
    if not out["C3_pass"]:
        h = {s: rng.uniform(0.5, 1.0, nd).tolist() for s in h}  # FREEZE C3 fallback: Q16 'not calibrated'
    out["h_used"] = "model" if out["C3_pass"] else "FREEZE fallback U(0.5,1.0)"
    out["h_draws"] = h
    out["h_median"] = {s: float(np.median(v)) for s, v in h.items()}
    (ROOT / "results/frag.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: v for k, v in out.items() if k not in ("h_draws",)}, indent=1, default=str)[:6000])


if __name__ == "__main__":
    main()
