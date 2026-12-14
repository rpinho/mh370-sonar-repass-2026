"""Combine coverage, sensor, terrain, wreck-calibrated q, fragmentation h and end-point priors into residual probability and
re-pass yield per km2 (FREEZE section 3), with Monte Carlo over the uncertain inputs. Also runs C1 and C5.
Usage: combine.py [--draws 4000] [--sd 25] [--tag main]"""
import json, pathlib, sys, argparse
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import arc  # noqa

ap = argparse.ArgumentParser()
ap.add_argument("--draws", type=int, default=4000)
ap.add_argument("--sd", type=float, default=25.0)
ap.add_argument("--tag", default="main")
ap.add_argument("--arc-shift", type=float, default=0.0)
ap.add_argument("--h-fixed", type=float, default=None)
ap.add_argument("--no-controls", action="store_true")
args = ap.parse_args()
rng = np.random.default_rng(16046)

G = np.load(ROOT / "work/grid.npz", allow_pickle=True)
lat, lon, A = G["lat"].astype(float), G["lon"].astype(float), G["area_km2"].astype(float)
c = np.clip(G["c"].astype(float), 0, 1)
label = G["label"].astype(str)
slope = G["slope_med"].astype(float)
terrain_missing = ~np.isfinite(slope)
slope = np.where(np.isfinite(slope), slope, np.nanmedian(slope))
R = float(G["arc_radius_deg"])
d_x = arc.across_km(lat, lon, R) - args.arc_shift
s_al = arc.along_km(lat, lon, R)
N = lat.size
is_sas = label == "sas"
is_other = label == "other_auv"

# ---------- priors (FREEZE 3) ----------
P = json.loads((ROOT / "refs/endpoint_priors.json").read_text())


def along_of(la, lo=None):
    if lo is None:
        lo = arc.point_on_arc_at_lat(la, R)
    return float(arc.along_km(la, lo, R))


lat_grid = np.linspace(-41, -30, 1101)
s_of_lat = np.array([along_of(x) for x in lat_grid])  # monotone (increasing southward)


def lat_to_s(x):
    return np.interp(x, lat_grid, s_of_lat)


DIG = json.loads((ROOT / "refs/dstg_fig10_3_digitised.json").read_text())["with_bfo"]
dlat_ds = np.abs(np.gradient(lat_grid) / np.gradient(s_of_lat))  # deg latitude per km along arc


def lat_of_s(s):
    o = np.argsort(s_of_lat)
    return np.interp(s, s_of_lat[o], lat_grid[o])


def comp_density(name):
    """Along-arc density at each cell's along-arc position (per km, unnormalised)."""
    if name == "flat":
        s0, s1 = lat_to_s(-32.0), lat_to_s(-40.0)
        return ((s_al >= min(s0, s1)) & (s_al <= max(s0, s1))).astype(float)
    if name == "DSTG":  # Davey et al. 2016 Fig 10.3 (density per degree latitude) -> per km with the Jacobian
        t = np.array(DIG["pdf_table"], float)
        la = lat_of_s(s_al)
        jac = np.interp(la, lat_grid, dlat_ds)
        return np.clip(np.interp(la, t[:, 0], t[:, 1], left=0, right=0), 0, None) * jac
    if name == "ours":  # Zenodo 25199355 frozen primary: latitude Gaussian, median -36.75, sigma (40.97-29.42)/3.92 deg
        la = lat_of_s(s_al); sig = (40.97 - 29.42) / 3.92
        jac = np.interp(la, lat_grid, dlat_ds)
        return np.exp(-0.5 * ((la + 36.75) / sig) ** 2) * jac
    e = P["P_" + name]
    s_mu = along_of(e["lat"], e.get("lon"))
    sd = float(e.get("sd_km_along") or 50.0)
    return np.exp(-0.5 * ((s_al - s_mu) / sd) ** 2)


COMPS = [k for k in ["DSTG", "IG", "Iann", "ours", "flat"]]
across = np.exp(-0.5 * (d_x / args.sd) ** 2)
prior = {}
for k in COMPS:
    w = comp_density(k) * across * A
    prior[k] = w / w.sum()
prior["mixture"] = sum(prior[k] for k in COMPS) / len(COMPS)

# ---------- detection inputs ----------
q_draws = np.load(ROOT / "work/q_draws.npy")
frag = json.loads((ROOT / "results/frag.json").read_text())
h_dt = np.array(frag["h_draws"]["deeptow"]); h_sas = np.array(frag["h_draws"]["sas"]); h_auv = np.array(frag["h_draws"]["auv"])
if args.h_fixed is not None:  # post-outcome sensitivity (labelled in RESULT)
    h_dt = h_sas = h_auv = np.array([args.h_fixed])
c2p = ROOT / "results/c2_planted.json"
g_emp = None
if c2p.exists():
    c2 = json.loads(c2p.read_text())
    if c2.get("C2_pass"):
        g_emp = c2["g_emp"]


def g_of(slope, theta):
    if g_emp is not None:
        g = np.where(slope < 5, 1.0, np.where(slope < 10, g_emp["5_10"], g_emp["10_90"]))
        return np.clip(g, 0, 1)
    s50, w = theta
    g = 1 / (1 + np.exp((slope - s50) / w))
    g0 = 1 / (1 + np.exp((0 - s50) / w))
    return g / g0


def draw_theta(rng):
    return dict(q=rng.choice(q_draws), ratio=rng.uniform(1.0, 1.15), s50=rng.uniform(10, 25), w=rng.uniform(2, 6),
                hd=rng.choice(h_dt), hs=rng.choice(h_sas), ha=rng.choice(h_auv))


def pod_map(t):
    qs = np.where(is_sas | is_other, np.minimum(1.0, t["q"] * t["ratio"]), t["q"])
    h = np.where(is_sas, t["hs"], np.where(is_other, t["ha"], t["hd"]))
    g = g_of(slope, (t["s50"], t["w"]))
    return np.clip(c * qs * g * h, 0, 1), g


def residual(p, pod):
    m = p * (1 - pod)
    return m / m.sum(), float((p * pod).sum())


def run(pkey, draws, rng):
    p = prior[pkey]
    Ys = np.empty((draws, N), np.float32); Rs = np.empty((draws, N), np.float32); Pf = np.empty(draws)
    for k in range(draws):
        t = draw_theta(rng)
        pod, g = pod_map(t)
        r, pf = residual(p, pod)
        pod_rp = 0.95 * g * t["hs"]
        Ys[k] = r * pod_rp / A; Rs[k] = r; Pf[k] = pf
    return Ys, Rs, Pf


searched = c >= 0.5
TOP = 100
out = {"tag": args.tag, "sd_km": args.sd, "draws": args.draws, "n_cells": int(N), "n_searched": int(searched.sum()),
       "g_source": "C2 empirical" if g_emp is not None else "frozen slope prior"}

Ym, Rm, Pfm = run("mixture", args.draws, rng)
ranks_top = np.zeros(N)
for k in range(args.draws):
    y = np.where(searched, Ym[k], -1)
    ranks_top[np.argpartition(-y, TOP)[:TOP]] += 1
P_top = ranks_top / args.draws
Ymed = np.median(Ym, 0); Y5, Y95 = np.percentile(Ym, [5, 95], 0)
Rmed = np.median(Rm, 0)
out["P_search_success_prior_median"] = float(np.median(Pfm))
out["residual_in_searched_median"] = float(np.median((Rm * searched).sum(1)))

comp_top = {}
for kname in COMPS:
    Yk, Rk, Pk = run(kname, max(400, args.draws // 10), rng)
    yk = np.where(searched, np.median(Yk, 0), -1)
    comp_top[kname] = set(np.argpartition(-yk, TOP)[:TOP].tolist())
    tk = np.argsort(-yk)[:TOP]
    out[f"top100_{kname}_lat_range"] = [float(lat[tk].min()), float(lat[tk].max())]
    out[f"top100_{kname}_top1"] = [float(lat[tk[0]]), float(lon[tk[0]])]
    out[f"top100_{kname}_find_prob"] = float((np.median(Yk, 0)[tk] * A[tk]).sum())
    out[f"P_search_success_{kname}"] = float(np.median(Pk))
n_comp_in = np.array([sum(i in comp_top[k] for k in COMPS) for i in range(N)])
robust = searched & (P_top >= 0.8) & (n_comp_in >= 4)
out["n_robust"] = int(robust.sum())
out["verdict_rank"] = "robust candidates exist" if robust.sum() >= 10 else "re-pass ranking is prior-dependent"

ys = np.where(searched, Ymed, -1)
order = np.argsort(-ys)[:200]
rows = []
for r_, i in enumerate(order, 1):
    rows.append(dict(rank=r_, lat=round(float(lat[i]), 3), lon=round(float(lon[i]), 3), across_km=round(float(d_x[i]), 1),
                     label=str(label[i]), c=round(float(c[i]), 3), slope_med=round(float(slope[i]), 2),
                     Y_med_per_km2=float(Ymed[i]), Y_5=float(Y5[i]), Y_95=float(Y95[i]), resid_med=float(Rmed[i]),
                     P_top100=round(float(P_top[i]), 3), terrain_missing=bool(terrain_missing[i]), n_components_top100=int(n_comp_in[i]), robust=bool(robust[i])))
top100 = order[:100]
area_top = float(A[top100].sum())
cap_top = float((Ymed[top100] * A[top100]).sum())
uns = np.where(~searched)[0]
yu = Ymed[uns]; ou = uns[np.argsort(-yu)]
cum = np.cumsum(A[ou]); m = ou[: int(np.searchsorted(cum, area_top)) + 1]
cap_uns = float((Ymed[m] * A[m]).sum())
out["top100_area_km2"] = area_top
out["top100_find_prob"] = cap_top
out["same_area_best_unimaged_find_prob"] = cap_uns
out["unimaged_cells_in_domain"] = int((~searched).sum())
urows = [dict(lat=round(float(lat[i]), 3), lon=round(float(lon[i]), 3), c=round(float(c[i]), 3), label=str(label[i]),
              across_km=round(float(d_x[i]), 1), Y_med_per_km2=float(Ymed[i]), note="blank in GA 5 m mosaic; AUV imaging possible (ATSB Fig 65); OI 2018/2025-26 unknown")
         for i in ou[:50]]
tagd = ROOT / "results" / args.tag; tagd.mkdir(exist_ok=True)
import csv
with open(tagd / "repass_ranked.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
with open(tagd / "unimaged_ranked.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(urows[0])); w.writeheader(); w.writerows(urows)
for kname in COMPS:
    out[f"jaccard_top100_{kname}_vs_mixture"] = len(comp_top[kname] & set(top100.tolist())) / len(comp_top[kname] | set(top100.tolist()))
np.savez_compressed(ROOT / f"work/combine_{args.tag}.npz", Ymed=Ymed, Y5=Y5, Y95=Y95, P_top=P_top, Rmed=Rmed, robust=robust)

if not args.no_controls:
    # C1: synthetic worlds with parameters from their priors; compare predicted top-k residual mass with empirical rate.
    nw = 2000; hits = {50: 0, 200: 0}; pred = {50: [], 200: []}; kept = 0
    rank_y = np.argsort(-np.where(searched, Ymed, -1))
    # predicted mass: posterior over theta given 'not found' -> weight each MC draw by (1 - Pf)
    wts = (1 - Pfm) / (1 - Pfm).sum()
    for kk in (50, 200):
        sel = rank_y[:kk]
        pred[kk] = float((wts[:, None] * Rm[:, sel]).sum())
    p = prior["mixture"]; cdf = np.cumsum(p)
    while kept < nw:
        t = draw_theta(rng)
        pod, _ = pod_map(t)
        i = int(np.searchsorted(cdf, rng.random() * cdf[-1]))
        if rng.random() < pod[i]:
            continue
        kept += 1
        for kk in (50, 200):
            hits[kk] += int(i in set(rank_y[:kk].tolist()))
    from scipy import stats
    c1 = {}
    for kk in (50, 200):
        lo, hi = stats.binom.ppf([0.05, 0.95], nw, pred[kk]) / nw
        c1[f"k{kk}"] = dict(pred=pred[kk], emp=hits[kk] / nw, ci90=[float(lo), float(hi)], ok=bool(lo <= hits[kk] / nw <= hi))
    c1["PASS"] = all(v["ok"] for v in c1.values() if isinstance(v, dict))
    out["C1"] = c1
    # C5: terrain shuffle
    sl0 = slope.copy(); slope[:] = rng.permutation(sl0)
    Ys5, _, _ = run("mixture", max(400, args.draws // 10), rng)
    slope[:] = sl0
    y5 = np.where(searched, np.median(Ys5, 0), -1)
    t5 = set(np.argpartition(-y5, 50)[:50].tolist()); t0 = set(order[:50].tolist())
    out["C5_jaccard_top50_shuffled_terrain"] = len(t5 & t0) / len(t5 | t0)

(tagd / "combine.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
