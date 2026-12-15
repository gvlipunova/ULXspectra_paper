"""Corner plots with chi2 of one v1p07 refit (author 2026-12-14: "remake for the version-1 refits figures with
corners to show chi2 values").

    python3 corners_chi2_v1p07.py MANIFEST.json RUN OUTDIR        (cwd: a ULXspectra tree at bc0e790)

The four corners of corners_v1 (replot_corners_v1.py / build_corners_v1.py, ULXspectra-mc 88dedfc): the sampled
free parameters, the same in physical units, derived geometry (DEFAULT_GEOMETRY_REQUESTED_CORNER_SPEC_NAMES) and
derived emission (DEFAULT_EMISSION_REQUESTED_CORNER_SPEC_NAMES), from the fitter's own definitions
(psrcs/corner_specs_mcmc.py, psrcs/corners_tools.py). Added:
  - every sample coloured by Delta chi2 = chi2 - chi2_best (chi2_best = best_eval of the results table, decision 67),
    with a colour bar that gives Delta chi2 and absolute chi2;
  - the best_eval point marked (red star and lines). For the derived corners its quantities come from one model
    evaluation at the best_eval parameters under the run's own settings; the chi2 of that evaluation is checked
    against best_eval;
  - in the title: best chi2, dof (fitted SED points - free parameters), N/tau and the flags of the results table.
Samples: the production chain as in the results table. Archived runs (posterior.npz): burn-in removed, thinned by
tau_max/2 (the archive). Runs with the full chain (chain.npy): burn from run_settings.json, thinned by tau/2 of the
results table. Capped runs and HolmII BH1s: decision 79 (a1) half-chain burn, samples from step 7500 on.
Contours and histograms: corner.corner of all these samples (16/50/84 % in the titles, as corners_v1). The scatter
layers are rasterized (vector axes and text).
NGC5408 NS6sw (decision 80 a, two modes that do not mix): one set of corners per mode, split at log x_launch = 2.2
(mode B, the best: log x 3.0-3.9; mode A: 1.1-1.4).

Version 2 (author 2026-12-15 ~14:2x: "Sampled parameters in physical units page - is not needed. derived geometry
contains rin and inclination again. Can you try to get rid of repetitions and systemize the order of corner plots"):
  - three corners per fit: sampled, derived geometry, derived emission (the physical-units corner is no longer made;
    env CORNER_KINDS to choose);
  - a derived quantity that is a sampled free parameter of the fit in another form (SAMPLED_FORM: m = 10^log_m_bh,
    R_in,disc = r_in_factor, cos theta_w = omega_frac, ...) is left out; so is a derived quantity that is exactly a
    monotonic function of one sampled parameter in this fit's samples (rank correlation |rho| = 1 to 1e-9, e.g.
    x_sp = x_launch in the windless NS presets); a near-proportionality (x_sp ~ mdot0 in NS fits, |rho| 0.96-0.99997)
    is physics, not a repeat, and stays; both removals are recorded in log.json;
  - one canonical quantity order in every corner for all presets (CANON), absent quantities skipped.
"""
import os, sys, io, json, contextlib, textwrap
import numpy as np

MAN, RUN, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
RES = float(os.environ.get("CORNER_PPI", 130))     # raster resolution of the scatter layers at 7 in printed width
NCOL = int(os.environ.get("CORNER_NCOL", 3000))    # samples drawn coloured by chi2 (random subset; contours use all)
E = {e["run"]: e for e in json.load(open(MAN))}[RUN]
RD = E["run_dir"]
S = json.load(open(os.path.join(RD, "run_settings.json")))
os.environ["MODEL_PRESET"] = S["MODEL_PRESET"]
sys.path.insert(0, os.getcwd())
from psrcs.run_overrides import from_run_dir
from_run_dir(RD)
with contextlib.redirect_stdout(io.StringIO()):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import corner
    from psrcs import params_mcmc as pm, likelihood
    from psrcs import corner_specs_mcmc as cs
    from psrcs.corners_tools import physical_value_from_spec, label_for_physical_corner, select_dynamic_columns
    from psrcs.config_mcmc import FREE_PARAMS, PARAM_LABELS, BLOBS_DTYPE
    from psrcs.io_utils import read_spectrum, filter_spectrum, thin_for_fit
    from psrcs.params_mcmc import theta_to_params
from psrcs.corners_tools import PARAM_SPECS as _P
PARAM_SPECS = {s.name: s for s in _P}

# ---- samples, as in the results table
if E["archive"]:
    z = np.load(os.path.join(RD, "posterior.npz"), allow_pickle=True)
    meta = json.loads(str(z["meta"]))
    ch, bl = z["chain"], z["blobs"]
    steps = meta["burn"] + meta["thin"] * np.arange(ch.shape[0])
    keep = steps >= (E["burn_step"] or 0)
    ch, bl = ch[keep], bl[keep]
    burn_txt = (f"burn {E['burn_step']} (decision 79 a1), " if E["burn_step"] else f"burn {meta['burn']}, ") + \
               f"thin {meta['thin']} (archive)"
else:
    c = np.load(os.path.join(RD, "chain.npy"), mmap_mode="r"); b = np.load(os.path.join(RD, "blobs.npy"), mmap_mode="r")
    burn = E["burn_step"] or int(S.get("adaptive", {}).get("burn", S.get("burn", 0)))
    thin = max(1, int(E["tau"] // 2))
    sl = slice(burn, c.shape[0], thin)
    ch, bl = np.array(c[sl]), np.array(b[sl])
    burn_txt = f"burn {burn}" + (" (decision 79 a1)" if E["burn_step"] else "") + f", thin {thin} (τ/2)"
flat, fbl = ch.reshape(-1, ch.shape[-1]), bl.reshape(-1)
assert flat.shape[1] == len(FREE_PARAMS) == E["k"], (flat.shape, FREE_PARAMS)

# ---- the best_eval point and its blob (one model evaluation under the run's settings)
BE = json.load(open(E["best_json"]))
th_best = np.array([BE["best_eval_params"][n] for n in FREE_PARAMS], float)
WT = os.path.dirname(os.path.dirname(os.path.abspath(RD)))
df = S["datafile"] if os.path.isabs(S["datafile"]) else os.path.join(WT, S["datafile"])
with contextlib.redirect_stdout(io.StringIO()):
    Ed, yd = read_spectrum(df)
    Ed, yd, _ = filter_spectrum(Ed, yd, Emin=S["KEV_min"], Emax=S["KEV_max"], ymin=S["LMIN"], ymax=None,
                                require_positive=True, verbose=False)
    Ed, yd = thin_for_fit(Ed, yd, S.get("thin", "index"), S.get("points_per_decade"))
    res = likelihood.log_probability(th_best, Ed, yd, None, S["sigma_log"])
blob_best = np.array([tuple(res[1:])], dtype=BLOBS_DTYPE)[0]
chi2_best = float(E["best_eval"])
assert len(Ed) == E["n_E"], (len(Ed), E["n_E"])
assert abs(float(blob_best["chi2"]) - chi2_best) <= 1e-6 * max(1.0, chi2_best), (float(blob_best["chi2"]), chi2_best)

chi2 = np.asarray(fbl["chi2"], float)
ok = np.isfinite(chi2) & np.all(np.isfinite(flat), axis=1)
flat, fbl, chi2 = flat[ok], fbl[ok], chi2[ok]


# derived quantities that are a sampled free parameter in another form (corner_specs_mcmc.py definitions)
SAMPLED_FORM = {"m": "log_m_bh", "log_m_bh": "log_m_bh", "mdot0": "log_mdot0", "log_mdot0": "log_mdot0",
                "Rin_disc": "r_in_factor", "Rout_disc": "log_r_out_factor", "log_Rout_disc": "log_r_out_factor",
                "log_wind_inner_launch_x": "log_wind_inner_launch_x", "log_magn_eta": "log_magn_eta",
                "beta_w": "beta_w", "eps_w": "eps_w", "w_cosinus": "omega_frac", "incl": "incl_deg"}
# canonical order, the same for every preset: mass, accretion rate; radii from inside out (inner disc radius,
# magnetospheric, spherization, launch, wind photosphere in/out, outer disc radius); wind (eps_w, fraction lost,
# beta_w, opening); angles (omega, i); emission: temperatures from inside out (disc, funnel wall, wind visible, wind
# global), then the temperature correction factor and the wind-to-disc luminosity ratio
CANON = ["log_m_bh", "m", "log_mdot0", "mdot0", "r_in_factor", "Rin_disc", "log_magn_eta", "log_x_rsp",
         "log_wind_inner_launch_x", "log_x_wind_in", "log_x_wind_out", "log_r_out_factor", "log_Rout_disc",
         "Rout_disc", "eps_w", "mdot_w_over_mdot0", "beta_w", "w_cosinus", "omega_frac", "incl_deg", "incl",
         "kTdisc_corr_max_global_keV", "kT_wall_keV", "kTwind_thick_corr_max_visible_keV",
         "kTwind_thick_corr_max_global_keV", "f_T_cor", "L_iso_wind2disc"]
KINDS = os.environ.get("CORNER_KINDS", "sampled_free_params,requested_2a,requested_2b").split(",")


def canon_sort(names):
    return sorted(range(len(names)), key=lambda j: (CANON.index(names[j]) if names[j] in CANON else len(CANON), j))


def rank(x):
    r = np.empty(len(x)); r[np.argsort(x, kind="stable")] = np.arange(len(x)); return r


def kind_samples(kind, th, blobs):
    """(names, labels, values (n, m)) of one corner kind for parameter vectors th with blobs."""
    if kind == "sampled_free_params":
        o = canon_sort(list(FREE_PARAMS))
        return [FREE_PARAMS[j] for j in o], [PARAM_LABELS.get(FREE_PARAMS[j], FREE_PARAMS[j]) for j in o], \
            np.asarray(th, float)[:, o]
    if kind == "physical_params":
        sp = [PARAM_SPECS[n] for n in FREE_PARAMS]
        v = [[physical_value_from_spec(theta_to_params(t)[n], s) for n, s in zip(FREE_PARAMS, sp)] for t in th]
        return list(FREE_PARAMS), [label_for_physical_corner(s) for s in sp], np.asarray(v, float)
    names = list(cs.DEFAULT_GEOMETRY_REQUESTED_CORNER_SPEC_NAMES if kind == "requested_2a"
                 else cs.DEFAULT_EMISSION_REQUESTED_CORNER_SPEC_NAMES)
    names = [n for n in names if SAMPLED_FORM.get(n) not in FREE_PARAMS]     # repeats of sampled parameters out
    names = [names[j] for j in canon_sort(names)]
    rows = []
    for t, b in zip(th, blobs):
        p = theta_to_params(t); r = []
        for n in names:
            try:
                r.append(float(cs.CORNER_SPECS[n]["func"](p, b)))
            except Exception:
                r.append(np.nan)
        rows.append(r)
    return names, [cs.CORNER_SPECS[n]["label"] for n in names], np.asarray(rows, float)


KIND_TXT = {"sampled_free_params": "sampled free parameters", "physical_params": "physical units",
            "requested_2a": "derived geometry", "requested_2b": "derived emission"}
modes = [("", np.ones(len(flat), bool))]
if E.get("by_mode"):
    ix = FREE_PARAMS.index("log_wind_inner_launch_x")
    modes = [("mode B (best)", flat[:, ix] > 2.2), ("mode A", flat[:, ix] <= 2.2)]
os.makedirs(OUT, exist_ok=True)
log = dict(run=RUN, n_samples=int(len(flat)), burn=burn_txt, chi2_best_eval=chi2_best,
           chi2_best_point_reevaluated=float(blob_best["chi2"]), chi2_min_sample=float(chi2.min()), made=[], not_drawn=[],
           repeats_removed={})
for kind in ("requested_2a", "requested_2b"):
    allnames = list(cs.DEFAULT_GEOMETRY_REQUESTED_CORNER_SPEC_NAMES if kind == "requested_2a"
                    else cs.DEFAULT_EMISSION_REQUESTED_CORNER_SPEC_NAMES)
    log["repeats_removed"][kind] = [f"{n} (= {SAMPLED_FORM[n]})" for n in allnames if SAMPLED_FORM.get(n) in FREE_PARAMS]
rng = np.random.default_rng(12345)
for mlab, mm in modes:
    for kind in KINDS:
        names, labels, X = kind_samples(kind, flat[mm], fbl[mm])
        _, _, Xb = kind_samples(kind, th_best[None, :], np.array([blob_best]))
        c2 = chi2[mm]
        # quantities undefined in every sample (e.g. wind quantities without a wind: as corners_v1) or in more than
        # 5% of the samples (e.g. the wind photosphere where most samples have none) are left out and named in the
        # title; then the few samples in which a remaining quantity is undefined
        fin = np.isfinite(X).mean(axis=0)
        good = fin >= 0.95
        dead = [n for n, g in zip(names, good) if not g]
        part = [f"{n} ({100 * (1 - f):.0f}% undefined)" for n, f, g in zip(names, fin, good) if not g and f > 0]
        X, Xb, names, labels = X[:, good], Xb[:, good], [n for n, g in zip(names, good) if g], [l for l, g in zip(labels, good) if g]
        rowok = np.all(np.isfinite(X), axis=1)
        n_row_out = int((~rowok).sum())
        X, c2 = X[rowok], c2[rowok]
        if len(X) < 50:
            log["not_drawn"].append(f"{kind}{' ' + mlab if mlab else ''}: {len(X)} samples with all quantities defined")
            continue
        if kind != "sampled_free_params":
            # a derived quantity that is exactly a monotonic function of one sampled parameter is a repeat too
            rk = [rank(flat[mm][rowok][:, q]) for q in range(flat.shape[1])]
            mono = []
            for j, n in enumerate(names):
                if np.std(X[:, j]) <= 1e-12 * max(1.0, abs(np.mean(X[:, j]))):
                    continue
                rx = rank(X[:, j])
                for q, r in enumerate(rk):
                    if np.std(r) > 0 and abs(np.corrcoef(rx, r)[0, 1]) >= 1 - 1e-9:
                        mono.append((j, f"{n} (monotonic in {FREE_PARAMS[q]})")); break
            if mono:
                kj = [j for j in range(len(names)) if j not in {m_[0] for m_ in mono}]
                log["repeats_removed"][kind + (" " + mlab if mlab else "")] = \
                    log["repeats_removed"].get(kind, []) + [m_[1] for m_ in mono]
                X, Xb, names, labels = X[:, kj], Xb[:, kj], [names[j] for j in kj], [labels[j] for j in kj]
        Xd, nd, ld, keep, skipped = select_dynamic_columns(X, names, labels=labels, min_std=1e-12)
        tag = f"{kind}" + (f".mode{mlab.split()[1]}" if mlab else "")
        if Xd.shape[1] < 2:
            log["not_drawn"].append(f"{tag}: {Xd.shape[1]} quantity(ies) vary (undefined in every sample: {dead or 'none'}"
                                    f"; constant: {[s[0] for s in skipped]})")
            continue
        xb = Xb[0, keep]
        nd_ = Xd.shape[1]
        rngs = []
        for j in range(nd_):
            lo, hi = np.percentile(Xd[:, j], [0, 100])
            if np.isfinite(xb[j]):
                lo, hi = min(lo, xb[j]), max(hi, xb[j])
            pad = 0.03 * (hi - lo) if hi > lo else 0.5
            rngs.append((lo - pad, hi + pad))
        # v2: small corners (2-3 quantities) get a minimum size (6.5 in), so that their panels fill a sensible share of
        # the page; larger corners keep corner's own size (about 2 in per panel)
        fig0 = plt.subplots(nd_, nd_, figsize=(6.5, 6.5))[0] if nd_ <= 3 else None
        fig = corner.corner(Xd, fig=fig0, labels=ld, range=rngs, bins=30, quantiles=[0.16, 0.5, 0.84], show_titles=True,
                            title_fmt=".3g", title_kwargs={"fontsize": 10}, label_kwargs={"fontsize": 11},
                            plot_datapoints=False, plot_density=False, fill_contours=False, no_fill_contours=True,
                            contour_kwargs={"colors": "k", "linewidths": 0.7}, hist_kwargs={"color": "k", "lw": 0.8})
        ax = np.array(fig.axes).reshape(nd_, nd_)
        d = np.maximum(c2 - chi2_best, 0.0)                  # stored samples can sit < 1e-6 below best_eval (rounding)
        vmax = max(np.percentile(d, 95), 1.0)
        bnd = np.linspace(0.0, vmax, 11)                     # 10 discrete colour levels, 0 to the 95th percentile
        cmap = plt.get_cmap("viridis_r", 11)                  # 10 levels + the "above" colour
        norm = matplotlib.colors.BoundaryNorm(bnd, cmap.N, extend="max")
        sub = rng.choice(len(d), size=min(len(d), NCOL), replace=False)
        sub = sub[np.argsort(-d[sub])]                       # best samples drawn last, on top
        cidx = np.minimum(np.digitize(d[sub], bnd[1:]), 10)  # colour index 0-9 by level, 10 above the 95th percentile
        rgb = (np.asarray(cmap(np.arange(11)))[:, :3] * 255).round().astype(np.uint8)
        npx = max(60, int(RES * 7.0 / nd_ * 0.85))           # panel size in pixels at RES per inch of a 7 in page width
        for i in range(nd_):
            for j in range(i + 1):
                a = ax[i, j]
                if np.isfinite(xb[j]):
                    a.axvline(xb[j], color="red", lw=0.7, alpha=0.8, zorder=4)
                if i == j:
                    continue
                xl, yl = a.get_xlim(), a.get_ylim()
                # the rasterized scatter layer: samples painted as 2x2-pixel points into an opaque image with a white
                # background (only the 11 colours of the bar and white, so the PDF stores a small indexed image)
                img = np.full((npx, npx, 3), 255, np.uint8)
                px = ((Xd[sub, j] - xl[0]) / (xl[1] - xl[0]) * npx).astype(int)
                py = npx - 1 - ((Xd[sub, i] - yl[0]) / (yl[1] - yl[0]) * npx).astype(int)
                for dx in (0, 1):
                    for dy in (0, -1):
                        u, v = px + dx, py + dy
                        m = (u >= 0) & (u < npx) & (v >= 0) & (v < npx)
                        img[v[m], u[m]] = rgb[cidx[m]]             # later (better) samples overwrite earlier ones
                a.imshow(img, extent=(xl[0], xl[1], yl[0], yl[1]), aspect="auto", interpolation="nearest",
                         origin="upper", zorder=0.5)
                if np.isfinite(xb[i]):
                    a.axhline(xb[i], color="red", lw=0.7, alpha=0.8, zorder=4)
                    a.plot(xb[j], xb[i], marker="*", ms=11, mfc="red", mec="k", mew=0.5, zorder=5)
                a.set_xlim(xl); a.set_ylim(yl)
        cax = fig.add_axes([0.70, 0.62, 0.025, 0.30])
        cb = fig.colorbar(matplotlib.cm.ScalarMappable(norm=norm, cmap=cmap), cax=cax, extend="max")
        tk = bnd[::2]
        cb.set_ticks(tk); cb.set_ticklabels([f"{t:.3g}" for t in tk])
        cb.set_label(r"$\Delta\chi^2 = \chi^2 - \chi^2_{\rm best}$ (right)", fontsize=11)
        cax.tick_params(labelsize=9)
        for t in tk:                                         # absolute chi2 on the left of the bar
            cax.annotate(f"{t + chi2_best:.4g}", (0, t), xycoords=("axes fraction", "data"), xytext=(-4, 0),
                         textcoords="offset points", ha="right", va="center", fontsize=9)
        cax.annotate(r"$\chi^2$ (left)", (0.5, 1.0), xycoords="axes fraction", xytext=(0, 16),
                     textcoords="offset points", ha="center", va="bottom", fontsize=11)
        fl = E["flags"]
        title = (f"{E['source']} {E['preset']} ({E['band']}), run {E['tag']}" + (f": {mlab}" if mlab else "") +
                 f" — {KIND_TXT[kind]}\n"
                 rf"best $\chi^2$ = {chi2_best:.3f} (best_eval; red star), dof = {E['dof']} "
                 rf"({E['n_E']} points $-$ {E['k']} free), $\chi^2$/dof = {chi2_best / E['dof']:.3g}; "
                 rf"N/$\tau$ = {E['N_over_tau']:.1f} ({E['N_tau_note']})"
                 + ("\n" + "; ".join(fl) if fl else "") +
                 f"\n{len(Xd)} samples ({burn_txt})" +
                 (f"; {n_row_out} samples with an undefined quantity left out" if n_row_out else "") +
                 (f"; at the best point undefined: {', '.join(nd[j] for j in range(nd_) if not np.isfinite(xb[j]))}"
                  if not np.all(np.isfinite(xb)) else "") +
                 f"; colour: {len(sub)} of them" +
                 ("; quantities left out: see the caption" if part else ""))
        # v2: the long notes (quantities left out, repeats) are in the document text, not in the title; the title is
        # wrapped to the width of the corner, so that it never makes the figure wider than the corner itself
        fs = 12 if nd_ > 4 else 10
        W = fig.get_size_inches()[0]
        ncar = max(40, int(W * 72 / (0.55 * fs)))
        title = "\n".join(textwrap.fill(t, ncar, break_on_hyphens=False) for t in title.split("\n"))
        fig.suptitle(title, x=0.02, y=1.0 + 0.012 * (title.count("\n") + 1) * 7 / max(nd_, 3), ha="left",
                     fontsize=fs)
        f = os.path.join(OUT, f"corner_{tag}.pdf")
        fig.savefig(f, bbox_inches="tight", dpi=max(45, int(RES * 7.0 / W)))
        plt.close(fig)
        log["made"].append(dict(file=os.path.basename(f), n=int(len(Xd)), n_row_out=n_row_out, quantities=nd, left_out_partial=part))
json.dump(log, open(os.path.join(OUT, "log.json"), "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: log[k] for k in ("run", "n_samples", "chi2_best_eval", "chi2_best_point_reevaluated", "chi2_min_sample", "not_drawn")}, ensure_ascii=False))
