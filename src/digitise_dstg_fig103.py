"""Extract the DSTG latitude pdf (Davey et al. 2016, Fig. 10.3) from the book's vector graphics.

Fig. 10.3 (book p. 90, PDF page index 101) is a MATLAB vector plot, so the curve vertices are read
exactly from the PDF drawing commands (no pixel digitising). Axis calibration from the tick marks:
x = 77.0 pt -> -50 deg, x = 379.0 pt -> +50 deg; lower panel y = 306.7 pt -> 0, y = 207.0 pt -> 0.4.

Usage: uv run --with pymupdf python -I src/digitise_dstg_fig103.py BOOK.pdf OUT.json
"""
import json
import sys

import pymupdf


def panel_curve(drawings, idx, y_zero, y_top):
    best = {}
    for i in idx:
        for it in drawings[i]["items"]:
            if it[0] == "l":
                ps = [it[1], it[2]]
            elif it[0] == "c":
                ps = [it[1], it[4]]  # end points only, not Bezier control points
            else:
                ps = []
            for p in ps:
                lat = round(-50 + (p.x - 77.0) * 100 / (379.0 - 77.0), 3)
                f = max(0.0, (y_zero - p.y) / (y_zero - y_top) * 0.4)
                best[lat] = max(f, best.get(lat, 0.0))
    return sorted(best.items())


def cdf(curve):
    tot, cum = 0.0, [(curve[0][0], 0.0)]
    for (a, fa), (b, fb) in zip(curve, curve[1:]):
        tot += (b - a) * (fa + fb) / 2
        cum.append((b, tot))
    return tot, cum


def quantile(cum, tot, p):
    t = p * tot
    for (a, ca), (b, cb) in zip(cum, cum[1:]):
        if cb >= t:
            return a + (b - a) * ((t - ca) / (cb - ca) if cb > ca else 0)
    return cum[-1][0]


def mass(curve, lo, hi):
    """Trapezoid mass of the piecewise-linear curve between lo and hi (deg)."""
    xs = [x for x, _ in curve]
    def f(x):
        for (a, fa), (b, fb) in zip(curve, curve[1:]):
            if a <= x <= b:
                return fa + (fb - fa) * (x - a) / (b - a) if b > a else fa
        return 0.0
    pts = sorted({lo, hi, *[x for x in xs if lo < x < hi]})
    return sum((b - a) * (f(a) + f(b)) / 2 for a, b in zip(pts, pts[1:]))


def main(book, out):
    page = pymupdf.open(book)[101]
    dr = page.get_drawings()
    blue = [i for i, d in enumerate(dr) if d.get("color") and abs(d["color"][2] - 0.631) < 0.01]
    lower = [i for i in blue if dr[i]["rect"].y0 > 200]  # "BFO measurements" panel
    upper = [i for i in blue if dr[i]["rect"].y1 < 200]  # "No BFO measurements" panel
    res = {}
    for name, idx, y0, y1 in [("with_bfo", lower, 306.7, 207.0), ("no_bfo", upper, 168.2, 68.4)]:
        c = panel_curve(dr, idx, y0, y1)
        tot, cum = cdf(c)
        res[name] = {
            "raw_area_per_deg": round(tot, 4),
            "pctl": {str(p): round(quantile(cum, tot, p), 2)
                     for p in [0.025, 0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95, 0.975]},
            "mode_lat": max(c, key=lambda r: r[1])[0],
            "pdf_table": [[a, round(b / tot, 5)] for a, b in c],
        }
        if name == "with_bfo":
            res[name]["band_mass"] = {f"{lo}..{lo + 1}": round(mass(c, lo, lo + 1) / tot, 4)
                                      for lo in range(-42, -31)}
    json.dump(res, open(out, "w"), indent=1)
    for k, v in res.items():
        print(k, v["raw_area_per_deg"], v["mode_lat"], v["pctl"], v.get("band_mass"))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
