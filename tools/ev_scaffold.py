#!/usr/bin/env python3
"""Generate the Essential Variable (EV) concepts of the czdt-ingest bundle from the pgSTAC catalog.

One concept per essential variable, under bundle/czdt-ingest/essential-variables/. Each
lists the variable's pgSTAC collections with what a reader needs to find, read or re-ingest
them: the collection, its extent, its newest item and how far it trails today. It also
lists the GIBS picture layers in PICTURES below: layers that exist only as pre-coloured
pictures, with the CMR collection holding the float values behind each picture and the
route through the ingest pipeline that would put those values in pgSTAC.

Inputs (all read-only):
  --stac        a saved `GET /stac/collections?limit=200` JSON, or the STAC root URL to
                GET it from. Only GET is ever issued.
  --token-env   name of the environment variable holding the catalog's Bearer token
                (default CZDT_STAC_TOKEN). The catalog needs one since late 2026. The token
                is sent only to the catalog's own host and is never printed or written.
  --today       the snapshot date (default: today, UTC); sets each layer's lag and role.
  --probe-items also GET each collection's newest item (/stac/search, sortby=-datetime) and
                record its date, its asset keys and its bbox where that disagrees with the
                collection extent (a wrong collection bbox hides a layer from bbox searches).

Output: one .md per EV that has at least one layer, plus the section index. A file that
already exists keeps everything outside the <!-- ev:generated --> ... <!-- /ev:generated -->
markers and its hand-written frontmatter keys listed in KEEP_KEYS, so a maintainer's notes
and `verified` entries survive a regeneration. Collections no EV claims are printed and the
exit code is 2, so a new collection cannot slip past unfiled. An EV left with no layers is
reported and its page is not written; delete a leftover page by hand.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

import yaml

GEN_BY = "czdt-okf-author/ev_scaffold.py"
BEGIN, END = "<!-- ev:generated -->", "<!-- /ev:generated -->"
KEEP_KEYS = ("verified", "status", "sources")
KEEPUP_DAYS = 31          # the rolling window every keep-up EV must hold (CZDT status, 2026-11-05)
# Sources published later than the window by design: still keep-up when within this many days.
LATENCY_DAYS = [(r"GES_DISC", 60, "MERRA-2 is published 3-5 weeks behind real time")]

# ---------------------------------------------------------------------------------------
# The essential variables. `match` regexes run against layer ids in order; the first EV
# whose pattern matches claims the layer. Order matters where names overlap: the static
# reference layers go first.
# ---------------------------------------------------------------------------------------
EVS = [
    dict(slug="reference-layers", title="Reference layers", group="Other / Reference",
         kind="Reference Layer Set",
         description="Static context: Maryland 3 m DEM and Gridded Population of the World v4. No time axis, no keep-up.",
         match=[r"^MD_GCS", r"^gpw_"]),
    dict(slug="sea-surface-temperature", title="Sea surface temperature", group="Nowcast / Sea Surface Temperature",
         description="Skin/foundation SST from MUR L4 (gap-free) in pgSTAC, and MODIS-Aqua L3 pictures on GIBS.",
         match=[r"(analysed_sst|sst_anomaly)$", r"^gibs_.*_SST_"]),
    dict(slug="chlorophyll", title="Chlorophyll-a", group="Nowcast / Chlorophyll",
         description="Chlorophyll-a concentration: PACE OCI in pgSTAC, and MODIS-Aqua/Terra and PACE OCI pictures on GIBS.",
         match=[r"chlor_a(_8day)?$", r"^gibs_.*Chlorophyll"]),
    dict(slug="water-clarity", title="Water clarity", group="Nowcast / Water Clarity",
         description="Diffuse attenuation Kd(490) and absorption at 490 nm.",
         match=[r"Kd_490(_8day)?$", r"(Kd|a|aph)_wavelength_490$", r"kd490_dineof$", r"spm_dineof$",
                r"Rrs_665$", r"tsm_nechad$"]),
    dict(slug="phytoplankton-carbon", title="Phytoplankton and particulate carbon", group="Nowcast / Phytoplankton",
         description="PACE OCI phytoplankton carbon and particulate organic carbon; VIMS CBEFS modelled phytoplankton.",
         match=[r"-(poc|carbon_phyto)$", r"-phytoplankton$"]),
    dict(slug="salinity", title="Salinity", group="Nowcast / Salinity",
         description="VIMS CBEFS modelled estuary salinity in pgSTAC, and SMAP sea surface salinity (JPL CAP, RSS) pictures on GIBS.",
         match=[r"-salt$", r"sss_smap", r"Sea_Surface_Salinity"]),
    dict(slug="water-temperature", title="Water temperature (CBEFS)", group="Nowcast / Water temperature",
         description="VIMS CBEFS modelled surface and bottom water temperature in Chesapeake Bay.",
         match=[r"-temp$"]),
    dict(slug="dissolved-oxygen", title="Dissolved oxygen (CBEFS)", group="Nowcast / Oxygen",
         description="VIMS CBEFS modelled surface and bottom dissolved oxygen in Chesapeake Bay.",
         match=[r"-oxygen$"]),
    dict(slug="sea-surface-height", title="Sea surface height", group="Nowcast / Sea Surface Height",
         description="SWOT KaRIn L2 low-rate sea surface height and its anomaly.",
         match=[r"ssha?_karin"]),
    dict(slug="precipitation", title="Precipitation", group="Nowcast / Precipitation",
         description="MERRA-2 hourly precipitation (total, bias-corrected, convective) and LIS total precipitation.",
         match=[r"-(PRECTOT|PRECTOTCORR|PRECCON)$", r"TotalPrecip_tavg$", r"precip"]),
    dict(slug="soil-moisture", title="Soil moisture", group="Nowcast / Soil moisture",
         description="LIS modelled soil moisture in pgSTAC, and SMAP L3/L4 soil moisture pictures on GIBS.",
         match=[r"SoilMoist_tavg", r"Soil_Moisture"]),
    dict(slug="surface-water-extent", title="Surface water extent and flood depth", group="Nowcast / Flooding",
         description="Observed inundation: OPERA DSWx (HLS, Sentinel-1) and VIIRS 3D flood depth.",
         match=[r"Dynamic_Surface_Water_Extent", r"VIIRS_3Dflood", r"-WTR$"]),
    dict(slug="flooded-fraction", title="Flooded fraction and surface water elevation (LIS)", group="Forecast / Flooding",
         description="LIS flood forecasts: flooded fraction and surface water elevation, operational daily runs and what-if runs.",
         match=[r"FloodedFrac_tavg$", r"SurfElev_tavg$"]),
    dict(slug="impacted-population", title="Impacted population", group="Assess / Impacted population",
         description="Population (GPW v4) in LIS-flooded cells, per run.",
         match=[r"impacted_population$", r"_population$"]),
]
NOT_EV = [r"^test-collection"]      # catalog debris, deliberately unfiled

# ---------------------------------------------------------------------------------------
# Picture layers -> the float product behind them and its route into pgSTAC.
# route: localized   regular lat/lon L3 netCDF -> czdt-iss-localized-pipeline as is; or a GeoTIFF granule,
#                    which the same pipeline converts with cog2zarr (needs a cog2zarr config)
#        gridding    L2 swath -> czdt-iss-preprocess-gridding (pace/swot style config)
#        ease2       EASE-2 HDF5 (SMAP/NISAR) -> the EASE-2 preprocessor, then localized.
#                    PROPOSED: not deployed on DPS yet (see `gap` and /pipelines/ease2-preprocessing.md)
#        no-route    the pipeline has no input type for it today (see `gap`)
# ---------------------------------------------------------------------------------------
GIBS_VALUES = {
    "MODIS_Aqua_L3_SST_Thermal_4km_Night_Daily": dict(
        short_name="MODIS_AQUA_L3_SST_THERMAL_DAILY_4KM_NIGHTTIME_V2019.0", concept_id="C2036882003-POCLOUD",
        variable="sst", route="localized", grid="4 km regular lat/lon, global"),
    "MODIS_Aqua_L3_SST_MidIR_4km_Night_Daily": dict(
        short_name="MODIS_AQUA_L3_SST_MID-IR_DAILY_4KM_NIGHTTIME_V2019.0", concept_id="C2036881975-POCLOUD",
        variable="sst4", route="localized", grid="4 km regular lat/lon, global"),
    "MODIS_Aqua_L3_SST_MidIR_9km_Night_Daily": dict(
        short_name="MODIS_AQUA_L3_SST_MID-IR_DAILY_9KM_NIGHTTIME_V2019.0", concept_id="C2036877856-POCLOUD",
        variable="sst4", route="localized", grid="9 km regular lat/lon, global"),
    "MODIS_Aqua_L2_Chlorophyll_A": dict(
        short_name="MODISA_L3m_CHL (science) / MODISA_L3m_CHL_NRT", concept_id="C3380709133-OB_CLOUD",
        nrt_concept_id="C3380709124-OB_CLOUD", variable="chlor_a", route="localized",
        grid="4 km / 9 km mapped L3m",
        note="GIBS draws the L2 swaths; the L3m mapped product is the regular-grid equivalent. Ingesting the L2 itself would need the gridding route."),
    "MODIS_Terra_L2_Chlorophyll_A": dict(
        short_name="MODIST_L3m_CHL", concept_id="C3384237428-OB_CLOUD", variable="chlor_a", route="localized",
        grid="4 km / 9 km mapped L3m",
        note="Terra's own L3m."),
    "OCI_PACE_Chlorophyll_a": dict(
        short_name="PACE_OCI_L3M_CHL (BGC suite)", concept_id="C4184125847-OB_CLOUD",
        nrt_concept_id="C4184125829-OB_CLOUD", variable="chlor_a", route="localized",
        grid="4 km / 0.1° mapped L3m",
        note="pgSTAC already holds PACE L2 NRT chlor_a over the Chesapeake box (C4124887054-OB_CLOUD-chlor_a, gridding route)."),
    "OPERA_L3_Dynamic_Surface_Water_Extent_HLS": dict(
        short_name="OPERA_L3_DSWX-HLS_V1", concept_id="C2617126679-POCLOUD", variable="WTR (band 1, classes)",
        route="localized", grid="30 m UTM MGRS tiles, GeoTIFF/COG",
        note="Onboarded: pgSTAC collection C2617126679-POCLOUD-WTR. GeoTIFF granules go through the localized pipeline's cog2zarr step (czdt-iss-ingest-job README, main, 2026-12)."),
    "OPERA_L3_Dynamic_Surface_Water_Extent_Sentinel_1": dict(
        short_name="OPERA_L3_DSWX-S1_V1", concept_id="C2949811996-POCLOUD", variable="WTR (band 1, classes)",
        route="localized", grid="30 m UTM MGRS tiles, GeoTIFF/COG",
        note="Onboarded: pgSTAC collection C2949811996-POCLOUD-WTR. Same route as DSWx-HLS."),
    "SMAP_L3_Sea_Surface_Salinity_CAP_8Day_RunningMean": dict(
        short_name="SMAP_JPL_L3_SSS_CAP_8DAY-RUNNINGMEAN_V5", concept_id="C2208422957-POCLOUD",
        variable="smap_sss", route="localized", grid="0.25° regular lat/lon, global",
        note="GIBS's CAP layers are JPL CAP, a different algorithm from the RSS product. Confirm which one is wanted before onboarding."),
    "SMAP_L3_Sea_Surface_Salinity_CAP_Monthly": dict(
        short_name="SMAP_JPL_L3_SSS_CAP_MONTHLY_V5", concept_id="C2208423975-POCLOUD",
        variable="smap_sss", route="localized", grid="0.25° regular lat/lon, global"),
    "SMAP_L3_Sea_Surface_Salinity_REMSS_8Day_RunningMean": dict(
        short_name="SMAP_RSS_L3_SSS_SMI_8DAY-RUNNINGMEAN_V6", concept_id="C2832227567-POCLOUD",
        variable="sss_smap", route="localized", grid="0.25° regular lat/lon, global"),
    "SMAP_L3_Sea_Surface_Salinity_REMSS_Monthly": dict(
        short_name="SMAP_RSS_L3_SSS_SMI_MONTHLY_V6", concept_id="C2832226365-POCLOUD",
        variable="sss_smap", route="localized", grid="0.25° regular lat/lon, global"),
    "SMAP_L4_Analyzed_Surface_Soil_Moisture": dict(
        short_name="SPL4SMGP v008", concept_id="C3480440870-NSIDC_CPRD", variable="Geophysical_Data/sm_surface",
        route="ease2", grid="9 km EASE-2 global (M09 1624x3856), HDF5, 3-hourly",
        gap="EASE-2 preprocessor is proposed, not deployed; until it is, escalate (see /pipelines/ease2-preprocessing.md)."),
    "SMAP_L4_Analyzed_Root_Zone_Soil_Moisture": dict(
        short_name="SPL4SMGP v008", concept_id="C3480440870-NSIDC_CPRD", variable="Geophysical_Data/sm_rootzone",
        route="ease2", grid="9 km EASE-2 global (M09 1624x3856), HDF5, 3-hourly",
        gap="EASE-2 preprocessor is proposed, not deployed; until it is, escalate (see /pipelines/ease2-preprocessing.md)."),
    "SMAP_L3_Passive_Enhanced_Day_Soil_Moisture": dict(
        short_name="SPL3SMP_E v006", concept_id="C2938664763-NSIDC_CPRD",
        variable="Soil_Moisture_Retrieval_Data_AM/soil_moisture", route="ease2",
        grid="9 km EASE-2 global (M09 1624x3856), HDF5, daily, AM/PM groups",
        gap="EASE-2 preprocessor is proposed, not deployed; until it is, escalate (see /pipelines/ease2-preprocessing.md)."),
    "re_VIIRS_3Dflood": dict(
        short_name=None, concept_id=None, variable="flood depth", route="no-route",
        grid="~1 km display tiles (SSEC RealEarth)",
        gap="no public float product in CMR; values come only from RealEarth's probe. Ask SSEC/NOAA for the source granules before planning an ingest."),
}

# The picture layers: id, kind, label, what draws the picture, and its key in GIBS_VALUES.
PICTURES = [
    ("gibs_MODIS_Aqua_L2_Chlorophyll_A", "gibs", "Chlorophyll A (L2, MODIS, Aqua)", "GIBS WMTS MODIS_Aqua_L2_Chlorophyll_A", "MODIS_Aqua_L2_Chlorophyll_A"),
    ("gibs_MODIS_Terra_L2_Chlorophyll_A", "gibs", "Chlorophyll A (L2, MODIS, Terra)", "GIBS WMTS MODIS_Terra_L2_Chlorophyll_A", "MODIS_Terra_L2_Chlorophyll_A"),
    ("gibs_OCI_PACE_Chlorophyll_a", "gibs", "Chlorophyll a (OCI, PACE)", "GIBS WMTS OCI_PACE_Chlorophyll_a", "OCI_PACE_Chlorophyll_a"),
    ("gibs_SMAP_L3_Sea_Surface_Salinity_CAP_8Day_RunningMean", "gibs", "Sea Surface Salinity (L3, CAP, 8-Day Running Mean, Radiometer, SMAP)", "GIBS WMTS SMAP_L3_Sea_Surface_Salinity_CAP_8Day_RunningMean", "SMAP_L3_Sea_Surface_Salinity_CAP_8Day_RunningMean"),
    ("gibs_SMAP_L3_Sea_Surface_Salinity_CAP_Monthly", "gibs", "Sea Surface Salinity (L3, CAP, Monthly, Radiometer, SMAP)", "GIBS WMTS SMAP_L3_Sea_Surface_Salinity_CAP_Monthly", "SMAP_L3_Sea_Surface_Salinity_CAP_Monthly"),
    ("gibs_SMAP_L3_Sea_Surface_Salinity_REMSS_8Day_RunningMean", "gibs", "SMAP_L3_Sea_Surface_Salinity_REMSS_8Day_RunningMean", "GIBS WMTS SMAP_L3_Sea_Surface_Salinity_REMSS_8Day_RunningMean", "SMAP_L3_Sea_Surface_Salinity_REMSS_8Day_RunningMean"),
    ("gibs_SMAP_L3_Sea_Surface_Salinity_REMSS_Monthly", "gibs", "Sea Surface Salinity (L3, REMSS, Monthly, Radiometer, SMAP)", "GIBS WMTS SMAP_L3_Sea_Surface_Salinity_REMSS_Monthly", "SMAP_L3_Sea_Surface_Salinity_REMSS_Monthly"),
    ("gibs_MODIS_Aqua_L3_SST_MidIR_4km_Night_Daily", "gibs", "Sea Surface Temperature (L3, Night, Daily, Mid Infrared, 4 km, MODIS, Aqua)", "GIBS WMTS MODIS_Aqua_L3_SST_MidIR_4km_Night_Daily", "MODIS_Aqua_L3_SST_MidIR_4km_Night_Daily"),
    ("gibs_MODIS_Aqua_L3_SST_MidIR_9km_Night_Daily", "gibs", "Sea Surface Temperature (L3, Night, Daily, Mid Infrared, 9 km, MODIS, Aqua)", "GIBS WMTS MODIS_Aqua_L3_SST_MidIR_9km_Night_Daily", "MODIS_Aqua_L3_SST_MidIR_9km_Night_Daily"),
    ("gibs_MODIS_Aqua_L3_SST_Thermal_4km_Night_Daily", "gibs", "Sea Surface Temperature (L3, Night, Daily, Thermal, 4 km, MODIS, Aqua)", "GIBS WMTS MODIS_Aqua_L3_SST_Thermal_4km_Night_Daily", "MODIS_Aqua_L3_SST_Thermal_4km_Night_Daily"),
    ("gibs_SMAP_L3_Passive_Enhanced_Day_Soil_Moisture", "gibs", "Soil Moisture (L3, Enhanced, 6 AM pass, 9 km, SMAP radiometer)", "GIBS WMTS SMAP_L3_Passive_Enhanced_Day_Soil_Moisture", "SMAP_L3_Passive_Enhanced_Day_Soil_Moisture"),
    ("gibs_SMAP_L4_Analyzed_Root_Zone_Soil_Moisture", "gibs", "Root Zone Soil Moisture (L4, 0-100 cm, 9 km, SMAP/GMAO analysis)", "GIBS WMTS SMAP_L4_Analyzed_Root_Zone_Soil_Moisture", "SMAP_L4_Analyzed_Root_Zone_Soil_Moisture"),
    ("gibs_SMAP_L4_Analyzed_Surface_Soil_Moisture", "gibs", "Surface Soil Moisture (L4, 0-5 cm, 9 km, SMAP/GMAO analysis)", "GIBS WMTS SMAP_L4_Analyzed_Surface_Soil_Moisture", "SMAP_L4_Analyzed_Surface_Soil_Moisture"),
    ("gibs_OPERA_L3_Dynamic_Surface_Water_Extent_HLS", "gibs", "Dynamic Surface Water Extent (Best, OPERA_L3_DSWx-HLS)", "GIBS WMTS OPERA_L3_Dynamic_Surface_Water_Extent-HLS", "OPERA_L3_Dynamic_Surface_Water_Extent_HLS"),
    ("gibs_OPERA_L3_Dynamic_Surface_Water_Extent_Sentinel_1", "gibs", "Dynamic Surface Water Extent (Best, OPERA_L3_DSWx-S1)", "GIBS WMTS OPERA_L3_Dynamic_Surface_Water_Extent-Sentinel-1", "OPERA_L3_Dynamic_Surface_Water_Extent_Sentinel_1"),
    ("re_VIIRS_3Dflood", "tiles", "Flood water depth (VIIRS 3D flood, experimental, ~1 km display)", "GIBS WMTS VIIRS-3Dflood", "re_VIIRS_3Dflood"),
]

# ---------------------------------------------------------------------------------------
STORM = re.compile(r"^(\d{4})_(hurricane_[a-z]+|noreaster)")
RUN = re.compile(r"(_jpl_nasa_gov|_nasa_gov|_asu_edu|_odu_edu|coastal_gov)-|^[0-9a-f]{8}-[0-9a-f]{4}-|"
                 r"^(none|what_now)-|^flood_prediction_\d{4}-\d\d-\d\d|^daily_flood_prediction_\d{8}-")


def load_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


class NotJSON(Exception):
    """The catalog answered, but not with JSON: almost always its login page."""


class _SameHost(urllib.request.HTTPRedirectHandler):
    """Never follow a redirect to another host, so the token cannot leave the catalog's host."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if urllib.parse.urlparse(newurl).netloc != urllib.parse.urlparse(req.full_url).netloc:
            raise urllib.error.HTTPError(req.full_url, code, "redirect to another host refused", headers, fp)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def get_json(url, token=None):
    """GET a catalog URL and parse the JSON. Sends the Bearer token when one is given."""
    headers = {"User-Agent": "czdt-okf-ev-scaffold", "Accept": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, method="GET", headers=headers)
    with urllib.request.build_opener(_SameHost).open(req, timeout=60) as resp:  # nosec - GET only
        body = resp.read()
    try:
        return json.loads(body)
    except ValueError:
        raise NotJSON("the catalog did not answer with JSON (a login page?). Set the token "
                      "environment variable, or pass a saved collections file to --stac.") from None


def load_stac(src, token=None):
    if os.path.exists(src):
        return load_json(src)
    return get_json(src.rstrip("/") + "/collections?limit=200", token)


def probe_newest(stac_root, cid, token=None):
    """Newest item of a collection: (datetime, bbox, asset keys) or None. GET only."""
    url = (f"{stac_root.rstrip('/')}/search?collections={urllib.request.quote(cid)}"
           "&limit=1&sortby=-datetime")
    try:
        feats = get_json(url, token).get("features") or []
    except Exception as exc:  # noqa: BLE001 - recorded, not fatal
        return {"probe_error": str(exc)[:120]}
    if not feats:
        return {"items": 0}
    f = feats[0]
    p = f.get("properties", {})
    return {"newest_item": str(p.get("datetime") or p.get("end_datetime"))[:10], "item_bbox": f.get("bbox"),
            "assets": sorted(f.get("assets", {}))}


def bbox_disagrees(a, b, tol=1.0):
    return bool(a and b) and any(abs(x - y) > tol for x, y in zip(a, b))


def day(s):
    return dt.date.fromisoformat(str(s)[:10]) if s else None


def picture_layer(lid, kind, label, picture, key):
    return dict(id=lid, kind=kind, label=label, picture=picture, values=GIBS_VALUES[key])


def collect(stac, today, probe_root=None, token=None):
    """Every pgSTAC collection and every picture layer, as flat dicts keyed by id."""
    layers = {}
    for c in stac.get("collections", []):
        L = dict(id=c["id"], kind="stac", label=c.get("title") or None, **stac_fields(c, today))
        layers[c["id"]] = {k: v for k, v in L.items() if v is not None}
    for row in PICTURES:
        layers[row[0]] = picture_layer(*row)
    if probe_root:
        for L in layers.values():
            if L["kind"] != "stac":
                continue
            pr = probe_newest(probe_root, L["collection"], token)
            if pr.get("newest_item") and pr["newest_item"] != L.get("last"):
                L["newest_item"] = pr["newest_item"]
            if bbox_disagrees(pr.get("item_bbox"), L.get("bbox")):
                L["item_bbox"] = [round(x, 2) for x in pr["item_bbox"]]
            if pr.get("assets") and pr["assets"] != ["asset", "zarr"]:
                L["assets"] = pr["assets"]
            if pr.get("items") == 0 or pr.get("probe_error"):
                L.update({k: v for k, v in pr.items() if k in ("items", "probe_error")})
    for L in layers.values():
        L["role"] = role_of(L, today)
        if L["kind"] == "stac" and L["role"] == "keep-up":
            L["max_lag_days"] = allowed_lag(L["id"])
    return layers


def stac_fields(c, today):
    (t0, t1), bbox = c["extent"]["temporal"]["interval"][0], c["extent"]["spatial"]["bbox"][0]
    out = dict(collection=c["id"], stac_title=c.get("title") or None, first=str(t0)[:10] if t0 else None,
               last=str(t1)[:10] if t1 else None, bbox=[round(x, 2) for x in bbox],
               source_concept=c.get("concept_id"), variable=c.get("variable_name"))
    if t1:
        out["lag_days"] = (today - day(t1)).days
    return {k: v for k, v in out.items() if v is not None}


def allowed_lag(i):
    """Days a keep-up collection may trail today: 7, or the source's documented publishing delay."""
    return max([7] + [d for pat, d, _ in LATENCY_DAYS if re.search(pat, i)])


def role_of(L, today):
    i = L["id"]
    if L["kind"] in ("gibs", "tiles"):
        return "picture"
    if STORM.match(i):
        return "event"
    if RUN.search(i):
        return "workflow-output"
    if not L.get("last") or L.get("first", "").startswith("1970"):
        return "reference"
    allowed = max([KEEPUP_DAYS] + [d for pat, d, _ in LATENCY_DAYS if re.search(pat, i)])
    return "keep-up" if L.get("lag_days", 999) <= allowed else "archive"


def assign(layers):
    by_ev = {e["slug"]: [] for e in EVS}
    orphans = []
    for L in sorted(layers.values(), key=lambda x: x["id"]):
        if any(re.search(p, L["id"]) for p in NOT_EV):
            continue
        for e in EVS:
            if any(re.search(p, L["id"]) for p in e["match"]):
                by_ev[e["slug"]].append(L)
                break
        else:
            orphans.append(L["id"])
    return by_ev, orphans


# ---------------------------------------------------------------------------------------
RELATIONS = {
    "stac": [("ingested_by", "/pipelines/localized-pipeline.md"), ("published_by", "/pipelines/catalog-job.md"),
             ("stored_as", "/formats/zarr.md"), ("stored_as", "/formats/cog.md"),
             ("served_by", "/services/mmgis-stac-api.md"), ("rolled_up_by", "/pipelines/stac-concat.md")],
    "picture": [("values_onboarded_by", "/playbooks/onboard-gibs-values.md")],
    "ease2": [("values_ingested_by", "/pipelines/ease2-preprocessing.md"), ("dataset_family", "/datasets/smap-nisar-ease2.md")],
}
FAMILY = {  # dataset families already described in /datasets
    "chesroms_": "/datasets/cbefs-chesroms.md", "OB_CLOUD": "/datasets/pace-swot-gridding.md",
    "POCLOUD-ssh": "/datasets/pace-swot-gridding.md", "SoilMoist": "/datasets/lis.md",
    "TotalPrecip": "/datasets/lis.md", "FloodedFrac": "/datasets/lis.md", "SurfElev": "/datasets/lis.md",
}


def relations_for(ev, members):
    rel, seen = [], set()

    def add(p, t):
        if (p, t) not in seen:
            seen.add((p, t))
            rel.append({"predicate": p, "target": t})
    for L in members:
        if L["kind"] == "stac" and L["role"] in ("keep-up", "archive", "event", "workflow-output"):
            for p, t in RELATIONS["stac"]:
                add(p, t)
        if L["role"] == "picture":
            for p, t in RELATIONS["picture"]:
                add(p, t)
        if (L.get("values") or {}).get("route") == "ease2":
            for p, t in RELATIONS["ease2"]:
                add(p, t)
        for frag, t in FAMILY.items():
            if frag in L["id"]:
                add("dataset_family", t)
    add("verified_by", "/computations/verify-ev-onboarded.md")
    return rel


def ev_row(L):
    """One layer in frontmatter: only the keys an agent acts on."""
    keep = ("id", "kind", "role", "label", "collection", "stac_title", "first", "last", "lag_days",
            "bbox", "variable", "max_lag_days", "source_concept", "newest_item", "item_bbox", "assets", "items",
            "probe_error", "picture", "values")
    return {k: L[k] for k in keep if k in L}


def table(members):
    out = ["| layer | kind | role | window | lag (d) | values / ingest route |", "|---|---|---|---|---|---|"]
    for L in members:
        win = f"{L.get('first', '?')} → {L.get('last', '?')}" if (L.get("first") or L.get("last")) else "static"
        if L["role"] == "picture":
            v = L.get("values") or {}
            route = (f"`{v.get('concept_id')}` `{v.get('variable')}` → {v.get('route')}" if v.get("concept_id")
                     else f"none ({v.get('route', 'unknown')})")
        elif L["kind"] == "stac":
            route = "pgSTAC (COG `asset` + `zarr`)" + (" — no title" if not L.get("stac_title") else "")
        else:
            route = L["kind"]
        label = (L.get("label") or L["id"]).replace("|", "/")
        out.append(f"| `{L['id']}`<br>{label} | {L['kind']} | {L['role']} | {win} | {L.get('lag_days', '')} | {route} |")
    return "\n".join(out)


def render(ev, members, today, old=None):
    old_meta, old_body = (old or ({}, ""))
    meta = {
        "type": ev.get("kind", "Essential Variable"),
        "title": ev["title"],
        "description": ev["description"],
        "mmgis_group": ev["group"],
        "keepup_window_days": KEEPUP_DAYS if ev.get("kind", "Essential Variable") == "Essential Variable" else None,
        "tags": ["essential-variable", ev["slug"]],
        "generated": {"by": GEN_BY, "at": f"{today.isoformat()}T00:00:00Z"},
        "status": "draft",
        "stale_after": f"{(today + dt.timedelta(days=30)).isoformat()}T00:00:00Z",
        "relations": relations_for(ev, members),
        "layers": [ev_row(L) for L in members],
    }
    meta = {k: v for k, v in meta.items() if v is not None}
    for k in KEEP_KEYS:
        if k in old_meta:
            meta[k] = old_meta[k]
    roles = {}
    for L in members:
        roles[L["role"]] = roles.get(L["role"], 0) + 1
    gen = "\n".join([
        BEGIN,
        f"Snapshot {today.isoformat()} from the pgSTAC catalog; picture layers are the GIBS layers listed in "
        f"`tools/ev_scaffold.py`. {len(members)} layers: " + ", ".join(f"{n} {r}" for r, n in sorted(roles.items())) + ".",
        "",
        table(members),
        END,
    ])
    if old_body and BEGIN in old_body and END in old_body:
        pre, rest = old_body.split(BEGIN, 1)
        post = rest.split(END, 1)[1]
        body = pre + gen + post
    else:
        body = (f"\n# {ev['title']}\n\n{ev['description']}\n\n## Layers\n\n{gen}\n\n"
                "## Notes\n\n_Maintainer notes: gotchas, domain limits, naming. Kept across regeneration._\n")
    head = dump(meta)
    return f"---\n{head}---\n{body if body.startswith(chr(10)) else chr(10) + body}"


class _Dumper(yaml.SafeDumper):
    pass


def _list(dumper, data):
    flow = all(not isinstance(x, (dict, list)) for x in data) and len(data) <= 8
    return dumper.represent_sequence("tag:yaml.org,2002:seq", data, flow_style=flow)


def _dict(dumper, data):
    flow = len(data) <= 3 and all(not isinstance(v, (dict, list)) for v in data.values()) and \
        sum(len(str(v)) for v in data.values()) < 90
    return dumper.represent_mapping("tag:yaml.org,2002:map", data.items(), flow_style=flow)


_Dumper.add_representer(list, _list)
_Dumper.add_representer(dict, _dict)


def dump(meta):
    return yaml.dump(meta, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=120)


def read_existing(path):
    if not os.path.exists(path):
        return None
    text = open(path, encoding="utf-8").read()
    if not text.startswith("---"):
        return {}, text
    head, body = text[3:].split("\n---", 1)
    return yaml.safe_load(head) or {}, body.split("\n", 1)[1] if "\n" in body else ""


def write_index(out_dir, by_ev):
    lines = ["---", "type: Section Index", "title: Essential variables", "---", "", "# Essential variables", "",
             "One concept per CZDT essential variable. Each lists the variable's pgSTAC collections with their "
             "keep-up state, and its GIBS picture layers with the CMR product and route "
             "that would put their values in pgSTAC. Generated by `tools/ev_scaffold.py`; notes below each table are "
             "hand-written. Start from [onboard GIBS values](../playbooks/onboard-gibs-values.md) or "
             "[verify an EV](../computations/verify-ev-onboarded.md).", ""]
    for e in EVS:
        n = len(by_ev[e["slug"]])
        if not n:
            continue
        lines.append(f"* [{e['title']}](./{e['slug']}.md) - {e['group']}; {n} layers.")
    lines.append("* [Workflow outputs](./workflow-outputs.md) - Per-user and what-if run collections, across EVs.")
    with open(os.path.join(out_dir, "index.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def write_workflow_outputs(out_dir, by_ev, today):
    runs = [(e, L) for e in EVS for L in by_ev[e["slug"]] if L["role"] == "workflow-output"]
    path = os.path.join(out_dir, "workflow-outputs.md")
    old = read_existing(path) or ({}, "")
    meta = {"type": "Layer Set", "title": "Workflow outputs",
            "description": "Collections written by on-demand and what-if runs (per-user ids, dated flood_prediction runs, none-/what_now- runs). Listed under their EV too; this is the cross-cut view.",
            "tags": ["essential-variable", "workflow-output", "what-if"],
            "generated": {"by": GEN_BY, "at": f"{today.isoformat()}T00:00:00Z"}, "status": "draft",
            "stale_after": f"{(today + dt.timedelta(days=30)).isoformat()}T00:00:00Z",
            "relations": [{"predicate": "includes", "target": f"/essential-variables/{s}.md"}
                          for s in sorted({e['slug'] for e, _ in runs})]}
    for k in KEEP_KEYS:
        if k in old[0]:
            meta[k] = old[0][k]
    rows = ["| collection | EV | window |", "|---|---|---|"]
    rows += [f"| `{L['id']}` | [{e['title']}](./{e['slug']}.md) | {L.get('first', '?')} → {L.get('last', '?')} |"
             for e, L in runs]
    gen = f"{BEGIN}\n{len(runs)} run collections.\n\n" + "\n".join(rows) + f"\n{END}"
    body = old[1]
    if BEGIN in body and END in body:
        pre, rest = body.split(BEGIN, 1)
        body = pre + gen + rest.split(END, 1)[1]
    else:
        body = ("\n# Workflow outputs\n\nA run's collection id is `<owner or run>-<variable>`. Its parameters are not "
                "recorded in the STAC collection today (no back-association from layer to input deck), so an agent "
                "cannot reconstruct how a run was made from the catalog alone.\n\n" + gen + "\n\n## Notes\n\n")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("---\n" + dump(meta) + "---\n" + body)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--stac", required=True)
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "bundle", "czdt-ingest",
                                                  "essential-variables"))
    ap.add_argument("--probe-items", metavar="STAC_ROOT", help="STAC root to GET each collection's newest item from")
    ap.add_argument("--token-env", default="CZDT_STAC_TOKEN",
                    help="environment variable holding the catalog's Bearer token (default: CZDT_STAC_TOKEN)")
    ap.add_argument("--today", type=dt.date.fromisoformat, default=dt.datetime.now(dt.timezone.utc).date())
    args = ap.parse_args(argv)

    token = os.environ.get(args.token_env) or None
    try:
        stac = load_stac(args.stac, token)
        if args.probe_items:   # fail before writing anything, not once per collection
            get_json(args.probe_items.rstrip("/") + "/collections?limit=1", token)
    except NotJSON as exc:
        print(f"ev_scaffold: {exc}", file=sys.stderr)
        return 3
    layers = collect(stac, args.today, args.probe_items, token)
    by_ev, orphans = assign(layers)
    os.makedirs(args.out, exist_ok=True)
    empty = [e["slug"] for e in EVS if not by_ev[e["slug"]]]
    for e in EVS:
        if e["slug"] in empty:
            continue
        path = os.path.join(args.out, f"{e['slug']}.md")
        text = render(e, by_ev[e["slug"]], args.today, read_existing(path))   # read before "w" truncates
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    write_workflow_outputs(args.out, by_ev, args.today)
    write_index(args.out, by_ev)
    total = sum(len(v) for v in by_ev.values())
    print(f"{len(EVS) - len(empty)} EV concepts, {total} layers filed -> {os.path.normpath(args.out)}")
    if empty:
        print("NO LAYERS (page not written; delete a leftover page by hand):", *empty, sep="\n  ")
    if orphans:
        print("UNFILED (no EV pattern matched):", *orphans, sep="\n  ")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
