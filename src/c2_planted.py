"""C2 (planted targets in the GA 5 m mosaic) and C4 (real-wreck positive check).
Zoom-14 tiles (~7.6 m px at 37S). Intensity = G channel of the copper colour map (monotone).
Detector (fixed before running): residual = I - median(I, 31 px); z = residual / (1.4826 MAD); hot = z > 2.5;
score = mean(hot) in a 13x13 px window; alarms = connected components of score > tau. tau set on unplanted tiles so that
false alarms <= 0.05 per km2 (FREEZE C2).
Planting: field ellipse (length 100-800 m, aspect 0.3-0.7), pieces drawn from the Q16 piece-size model (results/frag.json:
'piece_model' {A_med, b_draws}), each piece raising its pixel toward the tile's P99.9 intensity by its area fill factor, with a
half-strength shadow pixel on the far side in a fixed per-field direction.
Writes results/c2_planted.json, results/c4_wrecks.json."""
import json, math, pathlib, sys, time, urllib.request, io
import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = pathlib.Path(__file__).resolve().parents[1]
TILES = ROOT / "data/tiles_z14"; TILES.mkdir(parents=True, exist_ok=True)
URL = "https://mh370-tiles.ausseabed.gov.au/MH370_Phase2_5m_WGS84/L{z}R{y}C{x}.png"
Z = 14
rng = np.random.default_rng(1602)


def tile_xy(lon, lat, z=Z):
    n = 2 ** z
    x = int((lon + 180) / 360 * n)
    y = int((1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n)
    return x, y


def tile_px_m(lat, z=Z):
    return 40075016.7 * math.cos(math.radians(lat)) / (256 * 2 ** z)


def get_tile(x, y, z=Z):
    p = TILES / f"L{z}R{y}C{x}.png"
    if not p.exists():
        for k in range(3):
            try:
                b = urllib.request.urlopen(URL.format(z=z, y=y, x=x), timeout=60).read()
                p.write_bytes(b); break
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    p.write_bytes(b""); break
                time.sleep(2)
            except Exception:
                time.sleep(2)
    if not p.exists() or p.stat().st_size == 0:
        return None
    a = np.asarray(Image.open(p).convert("RGBA")).astype(float)
    return a[..., 1], a[..., 3] > 0


def zmap(I, valid):
    J = I.copy(); J[~valid] = np.median(I[valid]) if valid.any() else 0
    bg = ndimage.median_filter(J, size=31)
    r = J - bg
    mad = np.median(np.abs(r[valid] - np.median(r[valid]))) * 1.4826 + 1e-6
    z = r / mad; z[~valid] = 0
    return z


def score(z, valid):
    hot = (z > 2.5).astype(float)
    s = ndimage.uniform_filter(hot, 13)
    s[~ndimage.binary_erosion(valid, iterations=8)] = 0
    return s


def pieces_for_field(model, rng):
    """Return piece sizes (m) >= 1 m for one MH370-like field."""
    b = rng.choice(model["b_draws"]); A = model["A_med"] * math.exp(rng.normal(0, model.get("A_logsd", 0.5)))
    n = rng.poisson(A)  # N(>=1 m) = A
    u = rng.random(n)
    return (1 - u) ** (-1 / b)  # Pareto, s >= 1


def plant(I, valid, model, px, rng):
    H, W = I.shape
    L = rng.uniform(100, 800) / px; Wd = L * rng.uniform(0.3, 0.7); th = rng.uniform(0, np.pi)
    for _ in range(50):
        cy, cx = rng.uniform(40, H - 40), rng.uniform(40, W - 40)
        if valid[int(cy), int(cx)]:
            break
    sizes = pieces_for_field(model, rng)
    sat = np.percentile(I[valid], 99.9)
    J = I.copy(); mask = np.zeros_like(valid)
    sd = rng.uniform(0, 2 * np.pi); dy, dx = round(math.sin(sd)), round(math.cos(sd))
    for s in sizes:
        r = math.sqrt(rng.random()); a = rng.uniform(0, 2 * np.pi)
        u, v = r * L / 2 * math.cos(a), r * Wd / 2 * math.sin(a)
        yy = int(cy + u * math.sin(th) + v * math.cos(th)); xx = int(cx + u * math.cos(th) - v * math.sin(th))
        if not (0 <= yy < H and 0 <= xx < W) or not valid[yy, xx]:
            continue
        fill = min(1.0, (s * s * 0.3) / (px * px))  # piece plan area ~0.3 s^2
        J[yy, xx] = J[yy, xx] + fill * (sat - J[yy, xx])
        y2, x2 = yy + dy, xx + dx
        if 0 <= y2 < H and 0 <= x2 < W:
            J[y2, x2] = J[y2, x2] * (1 - 0.5 * fill)
    yy, xx = np.mgrid[0:H, 0:W]
    u = (xx - cx) * math.cos(th) + (yy - cy) * math.sin(th); v = -(xx - cx) * math.sin(th) + (yy - cy) * math.cos(th)
    mask = (u / (L / 2 + 50 / px)) ** 2 + (v / (Wd / 2 + 50 / px)) ** 2 <= 1
    return J, mask


def main():
    grid = np.load(ROOT / "work/grid.npz", allow_pickle=True)
    frag = json.loads((ROOT / "results/frag.json").read_text())
    model = frag["piece_model"]
    lat, lon, c = grid["lat"], grid["lon"], grid["c"]
    slope = grid["slope_med"]
    idx = np.where(c >= 0.5)[0]
    pick = rng.choice(idx, 300, replace=False)
    tiles = []
    for i in pick:
        x, y = tile_xy(lon[i], lat[i])
        t = get_tile(x, y)
        if t is None or t[1].mean() < 0.5:
            continue
        tiles.append((i, t))
    # unplanted: false-alarm calibration
    Z_ = [(i, zmap(I, v), v) for i, (I, v) in tiles]
    S0 = [(i, score(z, v), v) for i, z, v in Z_]
    area_km2 = sum(v.sum() * tile_px_m(lat[i]) ** 2 / 1e6 for i, _, v in S0)
    taus = np.linspace(0.05, 0.6, 56)
    fa = []
    for tau in taus:
        n = sum(ndimage.label(s > tau)[1] for _, s, _ in S0)
        fa.append(n / area_km2)
    fa = np.array(fa)
    ok = np.where(fa <= 0.05)[0]
    tau = float(taus[ok[0]]) if ok.size else float(taus[-1])
    # planted
    rec = []
    for (i, (I, v)) in tiles:
        px = tile_px_m(lat[i])
        for k in range(4):
            J, m = plant(I, v, model, px, rng)
            s = score(zmap(J, v), v)
            lab, n = ndimage.label(s > tau)
            hit = bool(n and np.any(lab[m] > 0))
            rec.append((int(i), float(slope[i]), hit))
    rec = np.array([(r[1], r[2]) for r in rec], float)
    out = {"tau": tau, "fa_per_km2_at_tau": float(fa[taus == tau][0]), "n_tiles": len(tiles), "area_km2": area_km2,
           "n_plants": int(len(rec))}
    classes = [(0, 5), (5, 10), (10, 90)]
    for lo, hi in classes:
        sel = (rec[:, 0] >= lo) & (rec[:, 0] < hi)
        k, n = int(rec[sel, 1].sum()), int(sel.sum())
        out[f"recovery_slope_{lo}_{hi}"] = {"k": k, "n": n, "rate": k / n if n else None}
    flat = out["recovery_slope_0_5"]["rate"]
    out["C2_pass"] = bool(flat is not None and flat >= 0.80)
    out["g_emp"] = {f"{lo}_{hi}": (out[f"recovery_slope_{lo}_{hi}"]["rate"] / flat if flat and out[f"recovery_slope_{lo}_{hi}"]["rate"] is not None else None) for lo, hi in classes}
    # false alarm by slope class (descriptive)
    for lo, hi in classes:
        ss = [(s, v, i) for i, s, v in S0 if lo <= slope[i] < hi]
        a = sum(v.sum() * tile_px_m(lat[i]) ** 2 / 1e6 for s, v, i in ss)
        n = sum(ndimage.label(s > tau)[1] for s, v, i in ss)
        out[f"fa_per_km2_slope_{lo}_{hi}"] = n / a if a else None
    (ROOT / "results/c2_planted.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))
    # C4 real wrecks
    wrecks = {"IOS-001": (-(37 + 40 / 60 + 18 / 3600), 89 + 23 / 60 + 5 / 3600), "IOS-002": (-(37 + 53 / 60 + 28 / 3600), 88 + 59 / 60 + 14 / 3600)}
    c4 = {"tau": tau}
    for name, (la, lo) in wrecks.items():
        x, y = tile_xy(lo, la)
        n = 2 ** Z
        fx = (lo + 180) / 360 * n - x
        fy = (1 - math.log(math.tan(math.radians(la)) + 1 / math.cos(math.radians(la))) / math.pi) / 2 * n - y
        t = get_tile(x, y)
        if t is None:
            c4[name] = "no tile"; continue
        I, v = t
        s = score(zmap(I, v), v)
        px = tile_px_m(la)
        yy, xx = np.mgrid[0:256, 0:256]
        d = np.hypot(yy - fy * 256, xx - fx * 256) * px
        near = d <= 500
        lab, nl = ndimage.label(s > tau)
        c4[name] = {"tile": [x, y], "valid_frac": float(v.mean()), "max_score_within_500m": float(s[near].max()),
                    "tile_score_p99": float(np.percentile(s[v], 99)), "detected_within_500m": bool(np.any(lab[near] > 0)),
                    "n_alarms_in_tile": int(nl), "note": "position within tile; edge effects if near tile border"}
        Image.fromarray(np.clip(I, 0, 255).astype(np.uint8)).resize((512, 512)).save(ROOT / f"results/c4_{name}.png")
    (ROOT / "results/c4_wrecks.json").write_text(json.dumps(c4, indent=1))
    print(json.dumps(c4, indent=1))


if __name__ == "__main__":
    main()
