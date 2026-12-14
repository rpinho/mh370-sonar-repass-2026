"""7th-arc geometry on a sphere: small circle about the sub-satellite point (0N, 64.5E)."""
import numpy as np

RE = 6371.0
P_LAT, P_LON = 0.0, 64.5
R_DEG = 43.96  # lead46 fallback; refit in fit_radius() if ATSB points are available


def gc_dist_deg(lat1, lon1, lat2, lon2):
    la1, lo1, la2, lo2 = map(np.radians, (lat1, lon1, lat2, lon2))
    a = np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2
    return np.degrees(2 * np.arcsin(np.sqrt(np.clip(a, 0, 1))))


def bearing_deg(lat1, lon1, lat2, lon2):
    la1, lo1, la2, lo2 = map(np.radians, (lat1, lon1, lat2, lon2))
    y = np.sin(lo2 - lo1) * np.cos(la2)
    x = np.cos(la1) * np.sin(la2) - np.sin(la1) * np.cos(la2) * np.cos(lo2 - lo1)
    return np.degrees(np.arctan2(y, x))


def fit_radius(pts):
    pts = np.asarray(pts, float)
    return float(np.mean(gc_dist_deg(P_LAT, P_LON, pts[:, 0], pts[:, 1])))


def across_km(lat, lon, R=R_DEG):
    """Signed distance from the arc, km; positive = farther from the satellite."""
    return (gc_dist_deg(P_LAT, P_LON, lat, lon) - R) * np.radians(1) * RE


def along_km(lat, lon, R=R_DEG):
    """Arc length along the arc, km, measured by bearing from the sub-satellite point (increasing southward/westward)."""
    b = bearing_deg(P_LAT, P_LON, lat, lon)
    return b * np.radians(1) * RE * np.sin(np.radians(R))


def point_on_arc_at_lat(lat, R=R_DEG):
    """Longitude east of the pole on the arc at a given latitude (southern-Indian-Ocean branch)."""
    lons = np.linspace(80, 110, 30001)
    d = gc_dist_deg(P_LAT, P_LON, lat, lons) - R
    i = np.argmin(np.abs(d))
    return float(lons[i])
