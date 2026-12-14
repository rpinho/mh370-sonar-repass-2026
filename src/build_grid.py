"""Build the 0.05 deg cell grid along the 7th arc (FREEZE.md sections 2-3).

Outputs: work/grid.npz (one row per kept cell) and results/grid_summary.json.

Per cell:
  - geometry: centre lon/lat, signed across-arc distance (km, + away from the satellite), foot latitude on the arc,
    along-arc km (0 at the arc's 32S crossing, + southward), cell area (km^2, WGS84 ellipsoid via an equal-area projection);
  - c: imaged fraction from GA's phase-2 5 m mosaic, zoom-12 web-mercator tiles (alpha > 0), each pixel assigned to the
    cell containing its centre and weighted by its ground area (cos^2 lat); a 404 tile counts as unimaged;
  - f_deeptow, f_sas: area fractions covered by the served outlines (SAS = union of DHJ and GoPhoenix hulls), and label;
  - terrain from the 150 m bathy strips: median / P90 slope (deg), roughness (std of the residual after a 3x3 plane fit, m),
    mean depth (m, positive down), valid-pixel count.

Roughness definition: for a least-squares plane fitted to a 3x3 window on a regular grid, the fitted value at the centre equals
the window mean, so the centre residual is z - mean3x3(z). Cell roughness = std of those residuals over the cell's pixels
(windows touching nodata are dropped).

Usage: .venv/bin/python -I src/build_grid.py
"""
import concurrent.futures as cf
import io
import json
import math
import pathlib
import time
import urllib.error
import urllib.request

import numpy as np
import rasterio
import shapely
from PIL import Image
from pyproj import Transformer
from scipy.ndimage import uniform_filter

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT.parent / "agy_swarm_1213" / "mh370_sonar_audit" / "data" / "raw"
TILES = ROOT / "data" / "tiles_z12"
URL = "https://mh370-tiles.ausseabed.gov.au/MH370_Phase2_5m_WGS84/L{z}R{y}C{x}.png"
Z = 12
TS = 256
DLL = 0.05
LON0, LON1, LAT0, LAT1 = 84.0, 97.0, -40.0, -32.0  # LAT1 = north edge
NI = int(round((LON1 - LON0) / DLL))  # 260 columns
NJ = int(round((LAT1 - LAT0) / DLL))  # 160 rows, row 0 at the north edge
RE = 6371.0
SAT = (0.0, 64.5)  # sub-satellite point (lat, lon)
R_DEFAULT = 43.96
MAXD = 60.0


# ---------------------------------------------------------------- arc geometry
def central_angle_az(lat, lon, lat0=SAT[0], lon0=SAT[1]):
    """Central angle (deg) and initial azimuth (rad, from north, clockwise) from (lat0, lon0) to (lat, lon), sphere."""
    p0, l0 = math.radians(lat0), math.radians(lon0)
    p, l = np.radians(lat), np.radians(lon)
    dl = l - l0
    cosd = np.sin(p0) * np.sin(p) + np.cos(p0) * np.cos(p) * np.cos(dl)
    d = np.degrees(np.arccos(np.clip(cosd, -1, 1)))
    az = np.arctan2(np.sin(dl) * np.cos(p), np.cos(p0) * np.sin(p) - np.sin(p0) * np.cos(p) * np.cos(dl))
    return d, az


def fit_radius(points):
    lat = np.array([p[0] for p in points], float)
    lon = np.array([p[1] for p in points], float)
    d, _ = central_angle_az(lat, lon)
    return float(np.mean(d)), float(np.std(d)), float(np.max(np.abs(d - d.mean())) * math.pi / 180 * RE)


def arc_radius():
    """Radius of the 7th arc: fitted to ATSB 7th-arc points in refs/search_facts.json if present, else 43.96 deg."""
    f = ROOT / "refs" / "search_facts.json"
    info = {"radius_deg": R_DEFAULT, "source": "fallback 43.96 deg (lead46); refs/search_facts.json not present"}
    if not f.exists():
        return R_DEFAULT, info
    try:
        facts = json.loads(f.read_text())
    except Exception as e:  # file still being written
        info["source"] = f"fallback 43.96 deg; refs/search_facts.json unreadable ({e})"
        return R_DEFAULT, info
    pts = find_arc_points(facts)
    if len(pts) < 2:
        info["source"] = "fallback 43.96 deg; refs/search_facts.json has no usable 7th-arc lat/lon points"
        return R_DEFAULT, info
    r, sd, maxdev = fit_radius(pts)
    info.update({"fitted_radius_deg": r, "fit_sd_deg": sd, "fit_max_dev_km": maxdev, "n_points": len(pts),
                 "fallback_vs_fit_km": (R_DEFAULT - r) * math.pi / 180 * RE})
    info["radius_deg"] = r
    info["source"] = "fitted to ATSB 7th-arc points in refs/search_facts.json (mean central angle from 0N 64.5E)"
    return r, info


def find_arc_points(obj):
    """Collect (lat, lon) pairs from any list under a key mentioning '7th'/'arc' in search_facts.json."""
    out = []

    def as_pt(v):
        if isinstance(v, dict):
            la = next((v[k] for k in ("lat", "latitude", "lat_deg") if k in v), None)
            lo = next((v[k] for k in ("lon", "longitude", "lon_deg", "lng") if k in v), None)
            if la is not None and lo is not None:
                return float(la), float(lo)
        if isinstance(v, (list, tuple)) and len(v) >= 2 and all(isinstance(x, (int, float)) for x in v[:2]):
            return float(v[0]), float(v[1])
        return None

    def walk(o, hot):
        if isinstance(o, dict):
            for k, v in o.items():
                walk(v, hot or ("arc" in k.lower() or "7th" in k.lower()))
        elif isinstance(o, list):
            for v in o:
                p = as_pt(v) if hot else None
                if p is not None:
                    out.append(p)
                else:
                    walk(v, hot)
    walk(obj, False)
    out = [p for p in out if -45 < p[0] < -15 and 75 < p[1] < 110]
    return out


def arc_coords(lat, lon, R):
    d, az = central_angle_az(lat, lon)
    across = (d - R) * math.pi / 180 * RE  # + away from the satellite
    th_ref = math.acos(math.sin(math.radians(-32.0)) / math.sin(math.radians(R)))  # azimuth of the arc's 32S point
    along = (az - th_ref) * math.sin(math.radians(R)) * RE  # + southward
    foot_lat = np.degrees(np.arcsin(math.sin(math.radians(R)) * np.cos(az)))
    return across, along, foot_lat


# ---------------------------------------------------------------- tiles
def lonlat_to_tile(lon, lat, z=Z):
    n = 2 ** z
    x = (lon + 180) / 360 * n
    y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n
    return x, y


def tiles_for_box(lon0, lat0, lon1, lat1):
    x0, y0 = lonlat_to_tile(lon0, lat1)
    x1, y1 = lonlat_to_tile(lon1, lat0)
    return {(x, y) for x in range(int(x0), int(x1) + 1) for y in range(int(y0), int(y1) + 1)}


def fetch(xy):
    x, y = xy
    p = TILES / f"L{Z}R{y}C{x}.png"
    m = TILES / f"L{Z}R{y}C{x}.404"
    if p.exists() or m.exists():
        return xy, "cached"
    err = None
    for k in range(5):
        try:
            req = urllib.request.Request(URL.format(z=Z, y=y, x=x), headers={"User-Agent": "open-science-grid/1.0"})
            data = urllib.request.urlopen(req, timeout=60).read()
            Image.open(io.BytesIO(data)).verify()
            tmp = p.with_suffix(".part")
            tmp.write_bytes(data)
            tmp.rename(p)
            return xy, "ok"
        except urllib.error.HTTPError as e:
            if e.code == 404:
                m.write_text("")
                return xy, "404"
            err = f"HTTP {e.code}"
        except Exception as e:
            err = repr(e)
        time.sleep(2 * (k + 1))
    return xy, f"FAIL {err}"


def fetch_all(tiles):
    TILES.mkdir(parents=True, exist_ok=True)
    stats, fails = {}, []
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        for i, (xy, st) in enumerate(ex.map(fetch, sorted(tiles))):
            key = st.split()[0]
            stats[key] = stats.get(key, 0) + 1
            if key == "FAIL":
                fails.append({"x": xy[0], "y": xy[1], "error": st})
            if (i + 1) % 500 == 0:
                print(f"  tiles {i + 1}/{len(tiles)} {stats}", flush=True)
    return stats, fails


_px = (np.arange(TS) + 0.5) / TS


def tile_pixels(x, y):
    """Pixel-centre lon/lat (256x256) and ground-area weight (cos^2 lat) for tile (x, y)."""
    n = 2 ** Z
    lon = (x + _px) / n * 360 - 180
    lat = np.degrees(np.arctan(np.sinh(np.pi * (1 - 2 * (y + _px) / n))))
    LON, LAT = np.meshgrid(lon, lat)
    return LON, LAT, np.cos(np.radians(LAT)) ** 2


def tile_alpha(x, y):
    p = TILES / f"L{Z}R{y}C{x}.png"
    if p.exists():
        return np.asarray(Image.open(p).convert("RGBA").getchannel("A")) > 0, "png"
    if (TILES / f"L{Z}R{y}C{x}.404").exists():
        return np.zeros((TS, TS), bool), "404"
    return None, "missing"


def imaged_by_cell(tiles):
    tot = np.zeros(NI * NJ)
    img = np.zeros(NI * NJ)
    for x, y in tiles:
        a, st = tile_alpha(x, y)
        if a is None:
            continue
        LON, LAT, w = tile_pixels(x, y)
        i = np.floor((LON - LON0) / DLL).astype(int)
        j = np.floor((LAT1 - LAT) / DLL).astype(int)
        ok = (i >= 0) & (i < NI) & (j >= 0) & (j < NJ)
        idx = (j * NI + i)[ok]
        tot += np.bincount(idx, weights=w[ok], minlength=NI * NJ)
        img += np.bincount(idx, weights=(w * a)[ok], minlength=NI * NJ)
    return tot, img


def box_fraction(lon0, lat0, lon1, lat1):
    tiles = tiles_for_box(lon0, lat0, lon1, lat1)
    tot = img = 0.0
    n404 = npng = nmiss = 0
    for x, y in tiles:
        a, st = tile_alpha(x, y)
        if a is None:
            nmiss += 1
            continue
        n404 += st == "404"
        npng += st == "png"
        LON, LAT, w = tile_pixels(x, y)
        m = (LON >= lon0) & (LON < lon1) & (LAT >= lat0) & (LAT < lat1)
        tot += w[m].sum()
        img += (w * a)[m].sum()
    return {"box": [lon0, lat0, lon1, lat1], "tiles": len(tiles), "tiles_png": npng, "tiles_404": n404,
            "tiles_missing": nmiss, "imaged_fraction": round(img / tot, 4) if tot else None}


# ---------------------------------------------------------------- outlines
def outline_fractions(cell_polys_ll):
    tr = Transformer.from_crs("EPSG:4326", "+proj=laea +lat_0=-36 +lon_0=90.5 +ellps=WGS84 +units=m", always_xy=True)

    def proj(g):
        return shapely.transform(g, lambda c: np.column_stack(tr.transform(c[:, 0], c[:, 1])))

    cells = np.array([proj(g) for g in cell_polys_ll])
    area = shapely.area(cells)
    dom = shapely.box(LON0 - 0.5, LAT0 - 0.5, LON1 + 0.5, LAT1 + 0.5)
    out = {}
    geoms = {}
    for name in ("phase2_sss_deeptow", "phase2_sas_dhj", "phase2_sas_gophoenix"):
        gj = json.loads((RAW / f"{name}.geojson").read_text())
        g = shapely.union_all([shapely.make_valid(shapely.geometry.shape(f["geometry"])) for f in gj["features"]])
        geoms[name] = shapely.make_valid(proj(shapely.intersection(g, dom)))
    geoms["sas"] = shapely.make_valid(shapely.union(geoms["phase2_sas_dhj"], geoms["phase2_sas_gophoenix"]))
    tree = shapely.STRtree(cells)
    for name in ("phase2_sss_deeptow", "sas"):
        frac = np.zeros(len(cells))
        parts = shapely.get_parts(geoms[name])
        for part in parts:
            idx = tree.query(part)
            if len(idx):
                frac[idx] += shapely.area(shapely.intersection(cells[idx], part))
        out[name] = np.clip(frac / area, 0, 1)
    return out["phase2_sss_deeptow"], out["sas"], area / 1e6


def cell_poly(lon_w, lat_n, k=6):
    """Cell polygon in lon/lat, edges densified so they stay curved correctly after projection."""
    t = np.linspace(0, 1, k)
    lo = lon_w + DLL * t
    la = lat_n - DLL * t
    ring = np.concatenate([np.column_stack([lo, np.full(k, lat_n)]), np.column_stack([np.full(k, lon_w + DLL), la]),
                           np.column_stack([lo[::-1], np.full(k, lat_n - DLL)]), np.column_stack([np.full(k, lon_w), la[::-1]])])
    return shapely.Polygon(ring)


# ---------------------------------------------------------------- terrain
def terrain_by_cell(keep_ids):
    keep = set(keep_ids.tolist())
    rows = []  # (cell id, slope, resid, depth)
    for f in sorted(RAW.glob("bathy_S*.tif")):
        s0, s1 = [int(v) for v in f.stem.split("_S")[1].split("_")]  # S32_33 -> band -33 <= lat < -32
        with rasterio.open(f) as d:
            z = d.read(1).astype(float)
            if d.nodata is not None:
                z[z == d.nodata] = np.nan
            t = d.transform
            assert t.b == 0 and t.d == 0
            nr, nc = z.shape
            lon = t.c + (np.arange(nc) + 0.5) * t.a
            lat = t.f + (np.arange(nr) + 0.5) * t.e
        z[z >= 0] = np.nan  # land / bad
        dy = abs(t.e) * math.pi / 180 * RE * 1000.0  # m
        dx = abs(t.a) * math.pi / 180 * RE * 1000.0 * np.cos(np.radians(lat))  # m, per row
        gy = np.gradient(z, axis=0) / dy  # sign irrelevant for slope magnitude
        gx = np.gradient(z, axis=1) / dx[:, None]
        slope = np.degrees(np.arctan(np.hypot(gx, gy)))
        resid = z - uniform_filter(z, size=3, mode="nearest")  # NaN-propagating: windows touching nodata -> NaN
        LON, LAT = np.meshgrid(lon, lat)
        band = (LAT < -s0) & (LAT >= -s1)
        i = np.floor((LON - LON0) / DLL).astype(int)
        j = np.floor((LAT1 - LAT) / DLL).astype(int)
        ok = band & (i >= 0) & (i < NI) & (j >= 0) & (j < NJ) & np.isfinite(z)
        cid = (j * NI + i)[ok]
        m = np.fromiter((c in keep for c in cid), bool, len(cid))
        rows.append(np.column_stack([cid[m], slope[ok][m], resid[ok][m], -z[ok][m]]))
    R = np.concatenate(rows)
    R = R[np.argsort(R[:, 0], kind="stable")]
    ids, start = np.unique(R[:, 0].astype(int), return_index=True)
    res = {}
    for cid, a, b in zip(ids, start, np.append(start[1:], len(R))):
        s = R[a:b, 1]
        r = R[a:b, 2]
        s = s[np.isfinite(s)]
        r = r[np.isfinite(r)]
        res[cid] = (np.median(s) if len(s) else np.nan, np.percentile(s, 90) if len(s) else np.nan,
                    np.std(r) if len(r) > 3 else np.nan, np.mean(R[a:b, 3]), b - a)
    return res


# ---------------------------------------------------------------- main
def main():
    t0 = time.time()
    R, rinfo = arc_radius()
    jj, ii = np.meshgrid(np.arange(NJ), np.arange(NI), indexing="ij")
    clat = LAT1 - (jj + 0.5) * DLL
    clon = LON0 + (ii + 0.5) * DLL
    across, along, foot = arc_coords(clat, clon, R)
    keep = np.abs(across) <= MAXD
    cid = (jj * NI + ii)[keep]
    lat_c, lon_c = clat[keep], clon[keep]
    print(f"radius {R:.4f} deg ({rinfo['source']}); kept cells {keep.sum()}", flush=True)

    # 1. tiles
    need = set()
    for lo, la in zip(lon_c, lat_c):
        need |= tiles_for_box(lo - DLL / 2, la - DLL / 2, lo + DLL / 2, la + DLL / 2)
    val_boxes = {"gap_38p4_38p9S_86p7_87p7E": (86.7, -38.9, 87.7, -38.4),
                 "outside_search_30p25S_80p3E": (80.0, -30.5, 80.6, -30.0),
                 "S34_35_lane_34p60S_92p98E": (92.93, -34.65, 93.03, -34.55)}
    vt = set().union(*[tiles_for_box(*b) for b in val_boxes.values()])
    print(f"tiles needed: grid {len(need)}, validation extra {len(vt - need)}", flush=True)
    stats, fails = fetch_all(need | vt)
    print(f"fetch stats {stats}, failures {len(fails)}", flush=True)
    tot, img = imaged_by_cell(need)
    c = np.where(tot[cid] > 0, img[cid] / np.maximum(tot[cid], 1e-30), np.nan)

    # 2. outlines + area
    polys = [cell_poly(lo - DLL / 2, la + DLL / 2) for lo, la in zip(lon_c, lat_c)]
    f_dt, f_sas, area = outline_fractions(polys)
    label = np.full(len(cid), "unimaged", dtype=object)
    cc = np.nan_to_num(c)
    label[cc >= 0.5] = "other_auv"
    label[f_sas >= 0.5] = "sas"
    label[f_dt >= 0.5] = "deeptow"
    print(f"outlines done {time.time() - t0:.0f}s", flush=True)

    # 3. terrain
    ter = terrain_by_cell(cid)
    T = np.array([ter.get(k, (np.nan,) * 4 + (0,)) for k in cid], float)
    print(f"terrain done {time.time() - t0:.0f}s", flush=True)

    out = ROOT / "work" / "grid.npz"
    out.parent.mkdir(exist_ok=True)
    np.savez_compressed(out, cell_id=cid, lat=lat_c, lon=lon_c, across_km=across[keep], along_km=along[keep],
                        foot_lat=foot[keep], area_km2=area, c=c, f_deeptow=f_dt, f_sas=f_sas, label=label.astype(str),
                        slope_med=T[:, 0], slope_p90=T[:, 1], rough_m=T[:, 2], depth_m=T[:, 3], n_bathy_px=T[:, 4].astype(int),
                        arc_radius_deg=R, dll=DLL, grid_origin=np.array([LON0, LAT1]))

    # summary
    labs = ["deeptow", "sas", "other_auv", "unimaged"]
    sl = T[:, 0]
    fin = np.isfinite(sl)
    validation = {k: box_fraction(*b) for k, b in val_boxes.items()}
    for k, (a0, b0, a1, b1) in val_boxes.items():
        m = (lon_c > a0) & (lon_c < a1) & (lat_c > b0) & (lat_c < b1)
        validation[k]["grid_cells_with_centre_in_box"] = int(m.sum())
        if m.any():
            validation[k]["grid_mean_c"] = round(float(np.nanmean(c[m])), 4)
            validation[k]["grid_labels"] = {l: int((label[m] == l).sum()) for l in labs}
    validation["S34_35_lane_point_0p02deg_box"] = box_fraction(92.97, -34.61, 92.99, -34.59)
    validation["S34_35_lane_note"] = ("blank lane is a NE-SW strip ~4-6 km wide between an isolated imaged swath on its NW side and "
                                      "fully imaged seabed to its SE; 0.1 deg box averages mix all three")
    outside = (f_dt < 0.01) & (f_sas < 0.01)
    summ = {
        "grid": {"dll_deg": DLL, "bbox": [LON0, LAT0, LON1, LAT1], "max_abs_across_km": MAXD, "n_cells": int(len(cid)),
                 "arc": {"centre_lat_lon": list(SAT), "sphere_radius_km": RE, **rinfo},
                 "along_km_zero": "arc crossing of 32S, positive southward", "across_sign": "+ away from satellite",
                 "foot_lat_range": [float(foot[keep].min()), float(foot[keep].max())],
                 "total_area_km2": round(float(area.sum()), 1)},
        "tiles": {"zoom": Z, "requested": len(need | vt), "grid_tiles": len(need), "fetch_stats": stats, "failures": fails,
                  "grid_tiles_404_unimaged": sum((TILES / f"L{Z}R{y}C{x}.404").exists() for x, y in need),
                  "cells_with_no_tile_pixels": int(np.isnan(c).sum())},
        "imaged": {"total_imaged_area_km2": round(float(np.nansum(c * area)), 1),
                   "cells_c_ge_0p5": int((cc >= 0.5).sum()), "cells_c_gt_0": int((cc > 0).sum()),
                   "c_quantiles_p10_50_90": [round(float(q), 3) for q in np.nanpercentile(c, [10, 50, 90])]},
        "labels": {l: {"cells": int((label == l).sum()), "area_km2": round(float(area[label == l].sum()), 1),
                       "imaged_area_km2": round(float(np.nansum((c * area)[label == l])), 1),
                       "mean_c": round(float(np.nanmean(c[label == l])), 3) if (label == l).any() else None} for l in labs},
        "flags": {
            "deeptow_label_but_c_lt_0p5": int(((label == "deeptow") & (cc < 0.5)).sum()),
            "sas_label_but_c_lt_0p5": int(((label == "sas") & (cc < 0.5)).sum()),
            "c_gt_0_outside_all_outlines_(f<0.01)": int((outside & (cc > 0)).sum()),
            "c_ge_0p5_outside_all_outlines": int((outside & (cc >= 0.5)).sum()),
            "imaged_area_outside_all_outlines_km2": round(float(np.nansum((c * area)[outside])), 1),
            "cells_with_outline_ge_0p5_and_c_lt_0p1": int((((f_dt >= 0.5) | (f_sas >= 0.5)) & (cc < 0.1)).sum()),
        },
        "terrain": {"cells_with_terrain": int(fin.sum()), "cells_without_terrain": int((~fin).sum()),
                    "no_terrain_note": "bathy strips cover 32-39S only (and finite strip width); cells outside get NaN",
                    "slope_med_deg_quantiles_p10_25_50_75_90": [round(float(q), 2) for q in np.percentile(sl[fin], [10, 25, 50, 75, 90])],
                    "slope_med_hist_deg": {f"{a}-{b}": int(((sl >= a) & (sl < b)).sum()) for a, b in [(0, 2), (2, 5), (5, 10), (10, 15), (15, 25), (25, 90)]},
                    "slope_p90_deg_median": round(float(np.nanmedian(T[:, 1])), 2),
                    "rough_m_quantiles_p10_50_90": [round(float(q), 2) for q in np.nanpercentile(T[:, 2], [10, 50, 90])],
                    "depth_m_quantiles_p10_50_90": [round(float(q), 0) for q in np.nanpercentile(T[:, 3], [10, 50, 90])],
                    "by_label_median_slope": {l: (round(float(np.nanmedian(sl[label == l])), 2) if np.isfinite(sl[label == l]).any() else None) for l in labs},
                    "bathy_pixel_m_approx": "0.0022 deg lon x ~0.0018 deg lat (~200 m x ~200 m at 36S); metric spacing per row used"},
        "validation": validation,
        "runtime_s": round(time.time() - t0, 1),
    }
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results" / "grid_summary.json").write_text(json.dumps(summ, indent=1))
    print(json.dumps({k: summ[k] for k in ("imaged", "labels", "flags", "validation")}, indent=1))


if __name__ == "__main__":
    main()
