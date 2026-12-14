"""Fit list for the v1p07 corner document: by default the 15 row bests of the v1p07 results table (the lowest best
chi2 per source and band; author 2026-12-14 ~20:47: "I meant only the 15 best fits"); with --all, all 90 fits
(ULXspectra p07-star docs/v1p07/results.md, best_eval/*.json), with what the corners need per fit.

    python3 manifest_v1p07.py P07S_DOCS EVAL_JSONL [--all] > manifest.json

P07S_DOCS: ULXspectra-p07s/docs/v1p07 (results.md, best_eval/, capped_half_burn_79a1.json).
EVAL_JSONL: an evaluation of the 90 bests under bc0e790 that records n_E, the number of fitted SED points
(ULXspectra-s1c docs/stage1_c/eval_final49.jsonl, lines with code "base").
Per fit: run directory; burn as in the results table (archive: the run's burn; capped runs and HolmII BH1s:
decision 79 (a1) half-chain burn 7500); thinning tau/2; N/tau (results table; half-chain value for 79 (a1));
flags; dof = n_E - number of free parameters; row (source + band) and whether the fit is the row best."""
import os, re, sys, json, glob
ALL = "--all" in sys.argv
DOCS, EV = [a for a in sys.argv[1:] if a != "--all"][:2]
M = "/aux/muses01b/glipunova/rabota/ULX_spectra/mcmcfit"
CAP = json.load(open(os.path.join(DOCS, "capped_half_burn_79a1.json")))
nE = {}
for l in open(EV):
    d = json.loads(l)
    if d["code"] == "base":
        nE[d["run"].replace("mcmc_", "")] = d["n_E"]
T = {}
for l in open(os.path.join(DOCS, "results.md")):
    c = [x.strip() for x in l.strip().strip("|").split("|")]
    if len(c) >= 9 and re.match(r"^[A-Za-z0-9]+\.[A-Za-z0-9]+\.", c[0]):
        T[c[0]] = dict(group=c[1], steps=c[2], status=c[7])
out = []
for f in sorted(glob.glob(os.path.join(DOCS, "best_eval", "*.json"))):
    b = json.load(open(f)); r = os.path.basename(f)[:-5]
    src, pre, tag = r.split(".", 2)
    rd = [d for d in (f"{M}/ULXspectra-v1p07/results/mcmc_{r}", f"{M}/ULXspectra-c43b/results/mcmc_{r}") if os.path.isdir(d)][0]
    t = T[r]; st = t["status"]
    m = re.search(r"(\d+) \(τ (\d+)", t["steps"]); N, tau = int(m.group(1)), float(m.group(2))
    e = dict(run=r, source=src, preset=pre, tag=tag, band="0.3-1.7 keV" if "1p7" in tag else "0.3-10 keV",
             run_dir=rd, best_json=f, best_eval=b["best_eval"], k=len(b["best_eval_params"]), n_E=nE[r],
             group=t["group"], steps=t["steps"], archive=os.path.exists(os.path.join(rd, "posterior.npz")))
    e["dof"] = e["n_E"] - e["k"]
    flags = []
    if r in CAP:
        c = CAP[r]; e["burn_step"] = 7500; e["tau"] = c["tau_half"]; e["N_over_tau"] = c["N_over_tau"]
        e["N_tau_note"] = "half chain (decision 79 a1)"
        if "CAP" in t["steps"]:
            flags.append("capped")
        flags.append("half-chain burn 7500 (decision 79 a1)")
        if "NON-STATIONARY" in st:
            flags.append("non-stationary")
    else:
        e["burn_step"] = None; e["tau"] = tau; e["N_over_tau"] = N / tau; e["N_tau_note"] = "whole run"
    if "μ < 0.14 caveat" in st:
        flags.append("μ < 0.14 caveat (decision 76)")
    if r == "NGC5408.NS6sw.v1p07_0p3-10keV":
        flags.append("two non-mixing modes, reported by mode (decision 80)"); e["by_mode"] = True
    e["flags"] = flags
    out.append(e)
rows = {}
for e in out:
    rows.setdefault((e["source"], e["band"]), []).append(e)
for k, v in rows.items():
    best = min(v, key=lambda e: e["best_eval"])
    for e in v:
        e["row"] = f"{k[0]} {k[1]}"; e["row_best"] = e is best
if not ALL:
    out = [e for e in out if e["row_best"]]
print(json.dumps(out, indent=1, ensure_ascii=False))
