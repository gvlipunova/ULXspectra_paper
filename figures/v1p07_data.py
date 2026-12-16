"""Fits of the v1p07 round (paper v2, decision 93, 2026-12-16) for the paper's own figure scripts.

Same interface as final_round_data.py (ROWS, FULL, SOFT, FAILS_MC, load, table6_preset, best_params, posterior),
so a figure script switches round with the environment variable PAPER_FITS=v1p07.

Read-only inputs (absolute paths):
  ULXspectra-p07s/docs/v1p07/results.md (ULXspectra origin/p07-star 6f4309c (= local 7553b9d), branch p07-star; decisions 69-81 applied): the 90 runs
  ULXspectra-p07s/docs/v1p07/best_eval/<run>.json: chi2 and point of the best fit (decision 67)
  ULXspectra-p07s/docs/v1p07/capped_half_burn_79a1.json: runs at the step cap (decision 79 a1)
  run directories: ULXspectra-v1p07/results (v1p07 runs) and ULXspectra-c43b/results (C44-round runs)
Reduced chi2 = best_eval / (n - k), n from posterior_summary.txt (n = chi2 0.08^2 / rms^2), k = number of free
parameters (free_params.txt). Posterior ranges: posterior_summary.txt (as run), or, for the runs at the step cap,
the second half of the chain (as in tab:bestfit_params; make_bestfit_params_table_v1p07.half_burn).
"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_bestfit_params_table_v1p07 as mk

FULL, SOFT = "0.3-10 keV", "0.3-1.7 keV"
ROWS = [("HolmII", "HolmII", FULL, "BH"), ("HolmIX", "HolmIX", FULL, "BH"), ("M101ULS", "M101ULS", FULL, "BH"),
        ("M51ULS", "M51ULS", FULL, "NS"), ("M81ULS", "M81ULS", FULL, "NS"), ("NGC1313B", "NGC1313B", FULL, "BH"),
        ("NGC1313H", "NGC1313H", FULL, "NS"), ("NGC247S", "NGC247S", FULL, None),
        ("NGC247SS", "NGC247SS", FULL, None), ("NGC247SS, <1.7 keV", "NGC247SS", SOFT, None),
        ("NGC300", "NGC300", FULL, "NS"), ("NGC5408", "NGC5408", FULL, "BH"), ("NGC55", "NGC55", FULL, "BH"),
        ("NGC6946", "NGC6946", FULL, "BH"), ("NGC7793", "NGC7793", FULL, "NS")]
FAILS_MC = {("M81ULS", FULL, "BH4s"), ("M81ULS", FULL, "BH1s")}   # decision 98 (author 2026-12-16): both fail the 1e6 MC check
# (BH4s chi2 0.233 -> 294; BH1s 0.326 -> 8.73, rms 0.061 > 0.055 dex; calc via strategy 13:25 and 13:47)
B_DEFAULT = mk.P07


def _caveat(status):
    return "μ < 0.14" in status


def load(b=None):
    cap = json.load(open(mk.P07 + "/capped_half_burn_79a1.json"))
    fits = {}
    for r in mk.table_rows():
        band = SOFT if r["band"] == "1p7" else FULL
        d = mk.run_dir(r["run"])
        be = json.load(open(mk.P07 + "/best_eval/" + r["run"] + ".json"))
        _, fq = mk.post_summary(d)
        n = round(fq["chi2"] * mk.SIG ** 2 / fq["rms_log_dev"] ** 2)
        k = len([l for l in open(d + "/free_params.txt") if l.strip()])
        fits[(r["src"], band, r["pre"])] = dict(
            source=r["src"], band=band, preset=r["pre"], run=r["run"], run_dir=d, chi2=be["best_eval"], n=n, k=k,
            red_chi2=be["best_eval"] / (n - k), mu_caveat=_caveat(r["status"]),
            verdict=cap[r["run"]].get("verdict") if r["run"] in cap else None, best_eval_params=be["best_eval_params"])
    best = {}
    for (s, b_, p), f in fits.items():
        e = best.setdefault((s, b_), {})
        for fam in ("BH", "NS"):
            if p.startswith(fam) and (("best_" + fam) not in e or f["chi2"] < fits[(s, b_, e["best_" + fam])]["chi2"]):
                e["best_" + fam] = p
        if "best" not in e or f["chi2"] < fits[(s, b_, e["best"])]["chi2"]:
            e["best"] = p
    return fits, best


def table6_preset(best, src, band):
    return best[(src, band)]["best"]


def best_params(fit):
    return dict(fit["best_eval_params"])


def posterior(fit, name):
    """(median, minus, plus) as posterior_summary.txt 'physical parameters' (linear M for log_m_bh); for runs at the
    step cap from the second half of the chain."""
    if fit["verdict"]:
        names, q = mk.half_burn(fit["run_dir"])
        m, lo, hi = q[names.index(name)]
    else:
        s, _ = mk.post_summary(fit["run_dir"])
        m, lo, hi = s[name]
    if name.startswith("log_"):
        m, lo, hi = 10 ** m, 10 ** lo, 10 ** hi
    return m, m - lo, hi - m
