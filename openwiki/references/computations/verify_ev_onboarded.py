#!/usr/bin/env python3
"""verify-ev-onboarded attested computation.

Decides, for one essential variable, whether each of its keep-up pgSTAC collections is
actually usable by an agent: discoverable, current, holding the rolling window, drawable
through TiTiler and (optionally) registered in SDAP. Read-only: GET requests only.

The catalog needs a Bearer token (since late 2026). It is read from the environment variable
named by --token-env (default CZDT_STAC_TOKEN), sent only to the catalog's own host, and never
written to the receipt.

Per collection (the EV concept's `layers` with kind stac and role keep-up, or --collection):
  exists        GET /stac/collections/{id} answers 200 with JSON (a login page is a failure)
  titled        the collection has a non-empty title (agents show the id otherwise)   [warn]
  current       newest item is at most --max-lag days old (default: the EV's allowance)
  window        items fall on >= --min-days distinct days of the last --window days
  extent        the newest item's bbox lies inside the collection's spatial extent
  assets        the newest item carries both `asset` (COG) and `zarr`
  draws         a titiler-pgstac tile over the item's bbox, on the newest day, has pixels
  sdap          (only with --sdap-base-url) the SDAP /list names --sdap-collection

Receipt JSON on stdout; exit 0 when every collection passes its hard checks, 3 otherwise.
"""
import argparse
import datetime as dt
import hashlib
import io
import json
import math
import os
import sys
from urllib.parse import urlparse

import requests
import yaml

HARD = ("exists", "current", "window", "extent", "assets", "draws")
TIMEOUT = 60


class HostBearer(requests.auth.AuthBase):
    """Send the Bearer token only to the catalog's own host."""

    def __init__(self, token, catalog_url):
        self.token, self.host = token, urlparse(catalog_url).netloc

    def __call__(self, r):
        if urlparse(r.url).netloc == self.host:
            r.headers["Authorization"] = f"Bearer {self.token}"
        return r


def as_json(r):
    """The response's JSON object, or None when the body is not JSON (the login page)."""
    try:
        j = r.json()
    except ValueError:
        return None
    return j if isinstance(j, dict) else None


def load_ev(path):
    text = open(path, encoding="utf-8").read()
    meta = yaml.safe_load(text[3:].split("\n---", 1)[0])
    return meta, hashlib.sha256(text.encode()).hexdigest()


def keepup_collections(meta):
    return [L for L in meta.get("layers", []) if L.get("kind") == "stac" and L.get("role") == "keep-up"]


def tile_xy(lon, lat, z):
    n = 2 ** z
    x = int((lon + 180.0) / 360.0 * n)
    y = int((1 - math.asinh(math.tan(math.radians(max(-85.0, min(85.0, lat))))) / math.pi) / 2 * n)
    return min(n - 1, max(0, x)), min(n - 1, max(0, y))


def drawn_fraction(png):
    try:
        from PIL import Image
    except ImportError:          # no Pillow: a PNG body is the best evidence available
        return None
    import numpy as np
    a = np.asarray(Image.open(io.BytesIO(png)).convert("RGBA"))[..., 3]
    return float((a > 0).mean())


def days_in_window(s, stac, cid, start, end, page_limit=10):
    url = f"{stac}/search"
    params = {"collections": cid, "datetime": f"{start}T00:00:00Z/{end}T23:59:59Z", "limit": 500}
    days, pages = set(), 0
    while url and pages < page_limit:
        r = s.get(url, params=params, timeout=TIMEOUT)
        r.raise_for_status()
        j = r.json()
        for f in j.get("features", []):
            p = f.get("properties", {})
            d = p.get("datetime") or p.get("start_datetime")
            if d:
                days.add(d[:10])
        nxt = next((l for l in j.get("links", []) if l.get("rel") == "next"), None)
        url, params, pages = (nxt["href"], None, pages + 1) if nxt else (None, None, pages + 1)
    return sorted(days)


def check_collection(s, stac, titiler, L, today, window, min_days, max_lag):
    cid = L.get("collection") or L["id"]
    out = {"collection": cid, "checks": {}}
    c = out["checks"]
    r = s.get(f"{stac}/collections/{cid}", timeout=TIMEOUT)
    coll = as_json(r) if r.status_code == 200 else None
    c["exists"] = {"ok": coll is not None, "status": r.status_code}
    if coll is None:
        if r.status_code == 200:
            c["exists"]["reason"] = "not JSON: the catalog answered with a login page; set the token"
        return out
    c["titled"] = {"ok": bool(coll.get("title")), "title": coll.get("title")}
    cb = coll["extent"]["spatial"]["bbox"][0]

    r = s.get(f"{stac}/search", params={"collections": cid, "limit": 1, "sortby": "-datetime"}, timeout=TIMEOUT)
    feats = (as_json(r) or {}).get("features", []) if r.status_code == 200 else []
    if not feats:
        for k in ("current", "window", "extent", "assets", "draws"):
            c[k] = {"ok": False, "reason": "no items"}
        return out
    f = feats[0]
    p = f.get("properties", {})
    newest = (p.get("datetime") or p.get("end_datetime"))[:10]
    lag = (today - dt.date.fromisoformat(newest)).days
    max_lag = L.get("max_lag_days", max_lag)
    c["current"] = {"ok": lag <= max_lag, "newest_item": newest, "lag_days": lag, "max_lag_days": max_lag}

    start = (today - dt.timedelta(days=window)).isoformat()
    days = days_in_window(s, stac, cid, start, today.isoformat())
    c["window"] = {"ok": len(days) >= min_days, "window_start": start, "window_end": today.isoformat(),
                   "days_with_items": len(days), "min_days": min_days, "first_day": days[0] if days else None}

    ib = f.get("bbox") or cb
    inside = all(ib[i] >= cb[i] - 0.5 for i in (0, 1)) and all(ib[i] <= cb[i] + 0.5 for i in (2, 3))
    c["extent"] = {"ok": inside, "collection_bbox": [round(x, 3) for x in cb], "item_bbox": [round(x, 3) for x in ib]}

    keys = sorted(f.get("assets", {}))
    c["assets"] = {"ok": {"asset", "zarr"} <= set(keys), "keys": keys}

    viz = L.get("titiler") or {}
    q = {"assets": "asset", "datetime": f"{newest}T00:00:00Z/{newest}T23:59:59Z"}
    if viz.get("rescale"):
        q["rescale"] = f"{viz['rescale'][0]},{viz['rescale'][1]}"
    if viz.get("colormap"):
        q["colormap_name"] = viz["colormap"]
    span = max(1e-6, ib[2] - ib[0], ib[3] - ib[1])
    z = max(1, min(10, int(math.log2(360.0 / span)) + 1))
    tried = []
    for fx, fy in ((0.5, 0.5), (0.25, 0.25), (0.75, 0.25), (0.25, 0.75), (0.75, 0.75)):
        x, y = tile_xy(ib[0] + fx * (ib[2] - ib[0]), ib[3] - fy * (ib[3] - ib[1]), z)
        tr = s.get(f"{titiler}/collections/{cid}/tiles/WebMercatorQuad/{z}/{x}/{y}", params=q, timeout=TIMEOUT)
        png = tr.status_code == 200 and tr.content[:4] == b"\x89PNG"
        jpeg = tr.status_code == 200 and tr.content[:3] == b"\xff\xd8\xff"   # TiTiler's choice when no pixel is masked
        frac = drawn_fraction(tr.content) if png else (1.0 if jpeg else 0.0)
        tried.append({"tile": f"{z}/{x}/{y}", "status": tr.status_code, "drawn_fraction": frac})
        if (png or jpeg) and (frac is None or frac > 0):
            break
    c["draws"] = {"ok": any(t["status"] == 200 and (t["drawn_fraction"] is None or t["drawn_fraction"] > 0)
                            for t in tried), "tried": tried}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ev", required=True, help="path to an /essential-variables/<slug>.md concept")
    ap.add_argument("--stac", default="https://iss.czdt.smce.nasa.gov/stac")
    ap.add_argument("--titiler", default="https://iss.czdt.smce.nasa.gov/titilerpgstac")
    ap.add_argument("--collection", action="append", help="check only these collection ids (repeatable)")
    ap.add_argument("--window", type=int, default=None, help="rolling window, days (default: the EV's)")
    ap.add_argument("--min-days", type=int, default=None, help="distinct days required (default: window - 3)")
    ap.add_argument("--max-lag", type=int, default=7, help="days; a layer's own max_lag_days wins")
    ap.add_argument("--today", type=dt.date.fromisoformat, default=dt.datetime.now(dt.timezone.utc).date())
    ap.add_argument("--sdap-base-url")
    ap.add_argument("--sdap-collection", action="append", default=[])
    ap.add_argument("--token-env", default="CZDT_STAC_TOKEN",
                    help="environment variable holding the catalog's Bearer token (default: CZDT_STAC_TOKEN)")
    args = ap.parse_args(argv)

    meta, ev_sha = load_ev(args.ev)
    window = args.window or meta.get("keepup_window_days") or 31
    min_days = args.min_days if args.min_days is not None else max(1, window - 3)
    layers = keepup_collections(meta)
    if args.collection:
        want = set(args.collection)
        layers = [L for L in layers if (L.get("collection") or L["id"]) in want] + \
                 [{"id": c, "collection": c} for c in want - {L.get("collection") or L["id"] for L in layers}]

    s = requests.Session()
    s.headers["User-Agent"] = "czdt-okf-verify-ev-onboarded"
    token = os.environ.get(args.token_env)
    if token:
        s.auth = HostBearer(token, args.stac)
    results = [check_collection(s, args.stac.rstrip("/"), args.titiler.rstrip("/"), L, args.today,
                                window, min_days, args.max_lag) for L in layers]
    for r in results:
        r["ok"] = all(r["checks"].get(k, {}).get("ok") for k in HARD)

    sdap = None
    if args.sdap_base_url:
        names = []
        try:
            resp = s.get(f"{args.sdap_base_url.rstrip('/')}/list", params={"nocached": True}, timeout=TIMEOUT)
            resp.raise_for_status()
            names = [c.get("shortName") for c in resp.json()]
            sdap = {"listed": len(names), "missing": [n for n in args.sdap_collection if n not in names]}
        except Exception as exc:  # noqa: BLE001 - recorded in the receipt
            sdap = {"error": str(exc)[:200], "missing": list(args.sdap_collection)}
        sdap["ok"] = not sdap["missing"] and "error" not in sdap

    receipt = {
        "computation": "verify-ev-onboarded",
        "ev": meta.get("title"), "ev_sha256": ev_sha,
        "stac": args.stac, "titiler": args.titiler, "today": args.today.isoformat(),
        "window_days": window, "min_days": min_days, "max_lag_days": args.max_lag,
        "checked_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "selected": sorted(args.collection) if args.collection else None,
        "collections": results,
        "sdap": sdap,
        "checked": len(results),
        "failed": [r["collection"] for r in results if not r["ok"]],
    }
    receipt["ok"] = bool(results) and not receipt["failed"] and (sdap is None or sdap["ok"])
    json.dump(receipt, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0 if receipt["ok"] else 3


if __name__ == "__main__":
    sys.exit(main())
