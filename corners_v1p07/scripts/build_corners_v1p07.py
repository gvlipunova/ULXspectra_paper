"""Separate document: corner plots with chi2 of the v1p07 refits (author 2026-12-14, "remake for the version-1
refits figures with corners to show chi2 values"). Same structure as corners_v1 (build_corners_v1.py,
ULXspectra-mc 88dedfc).

Step 1 (run_all_v1p07.sh -> corners_chi2_v1p07.py): per fit, the four corners into REPLOT_DIR/RUN/.
Step 2 (this script): copies them to OUT_DIR/figures/, writes OUT_DIR/corners_v1p07.tex and compiles it.
The fits are those of the manifest: by default (manifest_v1p07.py without --all) the 15 row bests, the lowest
best_eval per source and band (author 2026-12-14 ~20:47: "I meant only the 15 best fits"); with a --all manifest,
the 15 row bests first, then the other fits by source.

    python3 build_corners_v1p07.py MANIFEST.json REPLOT_DIR OUT_DIR

The document builds from its own folder and from the repository root (Overleaf compiles from the project root):
the \\graphicspath has both folders. The date on the title page is the build date, written in as text (env CORNERS_DATE to set
it). Contents entries and the fit names of the summary table link to each fit's first page; PDF bookmarks.
"""
import os, sys, json, shutil, subprocess, datetime

MAN, REPLOT, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
M = json.load(open(MAN))
PRE = {"BH1s": 0, "BH4s": 1, "NS6sn": 2, "NS6sw": 3, "NS7sn": 4, "NS7sw": 5}
# source order: one list, chosen with env CORNERS_SOURCE_ORDER. "paper" (default): the order of the paper's source
# table (tab:sources, sections/09_fitting.tex), the code names; "numeric": catalogue order (Holmberg, then M and NGC
# by number). Within a source: 0.3-10 keV before 0.3-1.7 keV.
SOURCE_ORDERS = {
    "paper": ["HolmII", "HolmIX", "M101ULS", "M51ULS", "M81ULS", "NGC1313B", "NGC1313H", "NGC247S", "NGC247SS",
              "NGC300", "NGC5408", "NGC55", "NGC6946", "NGC7793"],
    "numeric": ["HolmII", "HolmIX", "M51ULS", "M81ULS", "M101ULS", "NGC55", "NGC247S", "NGC247SS", "NGC300",
                "NGC1313B", "NGC1313H", "NGC5408", "NGC6946", "NGC7793"],
}
ORDER = os.environ.get("CORNERS_SOURCE_ORDER", "paper")
SRC = SOURCE_ORDERS[ORDER]
assert {e["source"] for e in M} <= set(SRC), {e["source"] for e in M} - set(SRC)
key = lambda e: (SRC.index(e["source"]), e["band"] != "0.3-10 keV", PRE.get(e["preset"], 9), e["tag"])
rowbest = sorted([e for e in M if e["row_best"]], key=key)
others = sorted([e for e in M if not e["row_best"]], key=key)
KINDS = [
    ("sampled_free_params", "Sampled free parameters, as sampled (logarithms where the prior is flat in the logarithm)."),
    ("requested_2a", "Derived geometry, without the sampled parameters: spherization radius, inner and outer wind "
                     "photosphere and the fraction of the accretion rate lost to the wind (only quantities that vary "
                     "are shown)."),
    ("requested_2b", "Derived emission: the maximum disc, funnel-wall and wind temperatures (visible and global), "
                     "the wind temperature correction factor and the isotropic wind-to-disc luminosity ratio (only "
                     "quantities that vary are shown)."),
]


def tex(s):
    s = str(s).replace("_", r"\_").replace("%", r"\%").replace("&", r"\&")
    for a, b in (("→", r"$\to$"), ("−", "$-$"), ("μ", r"$\mu$"), ("τ", r"$\tau$"), ("<", r"$<$"), ("χ²", r"$\chi^2$")):
        s = s.replace(a, b)
    return s


# readable names (as on the axes) for the notes in the text and captions
READ = {"log_m_bh": r"$\log m$", "m": r"$m$", "log_mdot0": r"$\log\dot m_0$", "r_in_factor": r"$r_{\rm in}$",
        "Rin_disc": r"$R_{\rm in,disc}$", "log_magn_eta": r"$\log\eta_{\rm magn}$",
        "log_wind_inner_launch_x": r"$\log x_{\rm launch}$", "log_x_rsp": r"$\log x_{\rm sp}$",
        "log_x_wind_in": r"$\log x_{\rm wind,in}$", "log_x_wind_out": r"$\log x_{\rm wind,out}$",
        "omega_frac": r"$\omega$", "w_cosinus": r"$\cos\theta_{\rm w}$", "incl_deg": r"$i$", "incl": r"$i$",
        "eps_w": r"$\epsilon_{\rm w}$", "beta_w": r"$\beta_{\rm w}$", "kT_wall_keV": r"$kT_{\rm wall}$",
        "kTwind_thick_corr_max_visible_keV": r"$kT_{\rm wind,max}^{\rm visible}$",
        "kTwind_thick_corr_max_global_keV": r"$kT_{\rm wind,max}^{\rm global}$",
        "L_iso_wind2disc": r"$L_{\rm wind}/L_{\rm disc}$", "mdot_w_over_mdot0": r"$\dot m_{\rm w}/\dot m_0$"}


def rd(n):
    return READ.get(n, tex(n))


def repeats_txt(lg):
    # "m (= log_m_bh)" -> $m$ (= sampled $\log m$); "x (monotonic in y)" -> x (equal to a function of sampled y)
    out = []
    for k, v in lg.get("repeats_removed", {}).items():
        if not v:
            continue
        items = []
        for x in v:
            n, rest = x.split(" ", 1)
            q = rest.strip("()").split(" ")[-1]
            items.append(f"{rd(n)}" + (f" (in this fit a function of {rd(q)} alone)" if "monotonic" in rest else ""))
        out.append(("geometry" if "2a" in k else "emission") + " corner: " + ", ".join(items))
    return "; ".join(out)


def partial_txt(m):
    # "kT_wall_keV (52% undefined)" -> $kT_{\rm wall}$ (52\,\%)
    return ", ".join(f"{rd(x.split(' ')[0])} ({x.split('(')[1].split('%')[0]}\\,\\%)" for x in m.get("left_out_partial", []))


def lab(e):
    return f"{e['source']} {e['preset']}" + (" (0.3--1.7 keV)" if "1p7" in e["tag"] else "")


def toc(e):
    # contents entry and PDF bookmark: fit, band, best chi2, dof
    band = e["band"].replace("-", "--")
    return (f"{e['source']} {e['preset']} (\\texorpdfstring{{{band}}}{{{e['band'].replace('-', '–')}}}), best "
            f"\\texorpdfstring{{$\\chi^2$}}{{χ²}} {e['best_eval']:.3f}, dof {e['dof']}"
            + (" (row best)" if e["row_best"] and others else ""))


DATE = os.environ.get("CORNERS_DATE") or f"{datetime.date.today().day} {datetime.date.today():%B %Y}"
os.makedirs(os.path.join(OUT, "figures"), exist_ok=True)
rows, secs, notdrawn, nd_lab, nfig = [], [], [], [], 0
for part, L in (("Row bests", rowbest), ("Other fits", others)):
    if not L:
        continue
    secs.append(f"\\clearpage\n\\phantomsection\n\\addcontentsline{{toc}}{{part}}{{{part}}}\n\\part*{{{part}}}\n")
    rows.append(f"\\midrule\n\\multicolumn{{7}}{{l}}{{\\emph{{{part}}}}}\\\\")
    for e in L:
        r = e["run"]; lg = json.load(open(os.path.join(REPLOT, r, "log.json")))
        made = {m["file"]: m for m in lg["made"]}
        fl = "; ".join(e["flags"]) or "--"
        rep = repeats_txt(lg)
        rows.append(f"\\hyperref[sec:{r}]{{{tex(lab(e))}}} & {tex(e['tag'])} & {e['best_eval']:.3f} & {e['dof']} & {e['N_over_tau']:.1f} & "
                    f"{tex(fl)} & \\pageref{{fig:{r}:1}} \\\\")
        s = [f"\\clearpage\n\\phantomsection\\label{{sec:{r}}}\n\\addcontentsline{{toc}}{{section}}{{{toc(e)}}}\n"
             f"\\section*{{{tex(lab(e))}}}\n"
             f"\\noindent Run \\texttt{{{tex(e['tag'])}}} ({tex(e['group'])}), fitted {tex(e['band'])}"
             f"{'; row best for ' + tex(e['row']) if e['row_best'] else ''}. Best $\\chi^2$ (best\\_eval) = "
             f"{e['best_eval']:.3f}, dof = {e['dof']} ({e['n_E']} SED points $-$ {e['k']} free parameters); "
             f"N/$\\tau$ = {e['N_over_tau']:.1f} ({tex(e['N_tau_note'])}); samples: {tex(lg['burn'])}, {lg['n_samples']}."
             + (f" Flags: {tex(fl)}." if e["flags"] else "")
             + (f" Not repeated (sampled parameters, see the first corner): {rep}." if rep else "") + "\n"]
        mlabs = [("", "")] if not e.get("by_mode") else [(".modeB", "mode B (the best mode)"), (".modeA", "mode A")]
        k = 0
        for suf, mlab in mlabs:
            for kind, cap in KINDS:
                fn = f"corner_{kind}{suf}.pdf"
                if fn not in made:
                    why = [x for x in lg["not_drawn"] if x.startswith(kind + suf) or x.startswith(kind + (" " + mlab if mlab else ""))]
                    notdrawn.append(f"{r} {kind}{suf}: {why[0] if why else 'not made'}")
                    nd_lab.append(("geometry" if kind == "requested_2a" else "emission") + ": " + tex(lab(e)) + (f" ({tex(mlab)})" if mlab else ""))
                    s.append(f"\n\\noindent\\emph{{No {tex(kind.replace('requested_2a', 'geometry').replace('requested_2b', 'emission'))} "
                             f"corner{' for ' + tex(mlab) if mlab else ''}: fewer than two of its quantities are defined and vary"
                             + (" (no wind photosphere: the wind quantities are undefined in every sample)" if kind == "requested_2b" else
                                " (no wind photosphere; the other geometry quantities are sampled parameters or constant)")
                             + ".}\n")
                    continue
                k += 1; nfig += 1
                dst = f"figures/{r}.{kind}{suf}.pdf"
                shutil.copy2(os.path.join(REPLOT, r, fn), os.path.join(OUT, dst))
                brk = "\\clearpage" if k > 1 else ""
                pp = partial_txt(made[fn])
                pt = (f" Left out, undefined in part of the samples (no wind photosphere there): {pp}." if pp else "") + \
                     (f" {made[fn]['n_row_out']} samples with an undefined quantity left out." if made[fn].get("n_row_out") else "")
                s.append(f"""{brk}
\\begin{{figure}}[H]\\centering
\\includegraphics[width=\\textwidth,height=0.82\\textheight,keepaspectratio]{{{dst}}}
\\caption{{{tex(lab(e))}{', ' + tex(mlab) if mlab else ''}. {cap} Colour: $\\Delta\\chi^2$ relative to the best
$\\chi^2$ {e['best_eval']:.3f} (absolute $\\chi^2$ on the left of the bar); red star and lines: the best\\_eval point.{pt}}}
\\label{{fig:{r}:{k}}}
\\end{{figure}}
""")
        secs.append("".join(s))

ND = (f"{len(nd_lab)} corner{'s' if len(nd_lab) != 1 else ''}: " + ", ".join(nd_lab)) if nd_lab else "none"
doc = r"""\documentclass[a4paper,10pt]{article}
\usepackage[margin=1.5cm]{geometry}
\usepackage{graphicx,booktabs,longtable,float}
\usepackage[colorlinks=true,linkcolor=blue,urlcolor=blue,bookmarks=true,bookmarksopen=true,
  pdftitle={Corner plots with chi2 of the version-1 refits (v1p07)}]{hyperref}
\graphicspath{{./}{corners_v1p07/}}
\usepackage[T1]{fontenc}
\title{Corner plots with $\chi^2$ of the version-1 refits (v1p07)\\\large companion to the paper}
\date{""" + DATE + r"""\\[1ex]\small fits and best $\chi^2$: v1p07 results table (ULXspectra p07-star,
docs/v1p07/results.md, decisions 67--81)}
\begin{document}
\maketitle
\noindent
""" + (r"""All 90 fits of the v1p07 results table: the 71 v1p07 runs and the 19 C44-round NS runs it reuses. The 15 row bests
(the lowest best $\chi^2$ per source and band) come first, then the other fits by source.""" if others else
r"""The 15 row bests of the v1p07 results table: for each source and band, the fit with the lowest best $\chi^2$
(""" + str(sum(1 for e in M if "c44" in e["tag"])) + r""" of them are C44-round NS runs that the table reuses).""") + r""" Sources in the
order of """ + ("the paper's source table" if ORDER == "paper" else "catalogue number") + r""". Each fit starts on a new
page and has up to three corners, always in this sequence: the sampled free parameters, derived geometry, derived
emission (quantities of \texttt{psrcs/corner\_specs\_mcmc.py}).

\begin{itemize}
\item No repetitions: the derived corners leave out every quantity that is a sampled free parameter of the fit in
another form (mass, accretion rate, inner disc radius, launch radius, magnetospheric parameter, wind opening,
inclination), and any that is exactly a monotonic function of one sampled parameter (the spherization radius of the
windless NS fits, equal to the launch radius). What a fit leaves out is named under its heading.
\item One quantity order in every corner, for all presets (absent quantities skipped): mass, accretion rate; radii
from inside out (inner disc radius, magnetospheric parameter, spherization, launch, wind photosphere inner and
outer); wind ($\epsilon_{\rm w}$, fraction of the accretion rate lost to the wind, $\beta_{\rm w}$, opening
$\omega$); inclination. Emission: maximum temperatures from inside out (disc, funnel wall, wind visible, wind
global), then the wind temperature correction factor and the wind-to-disc luminosity ratio.
\end{itemize}

\begin{itemize}
\item Every corner shows $\chi^2$: each sample (a random subset of up to 3000 per corner) is coloured by
$\Delta\chi^2 = \chi^2 - \chi^2_{\rm best}$, in ten levels up to the 95th percentile of the samples; the colour bar
gives $\Delta\chi^2$ on its right and the absolute $\chi^2$ on its left. $\chi^2_{\rm best}$ is best\_eval of the
results table (decision 67: the lowest $\chi^2$ evaluated anywhere in the run), marked by the red star and lines.
For the derived corners its quantities come from one model evaluation at its parameters under the run's own settings
(code bc0e790), which reproduces best\_eval in every fit.
\item Black: contours and histograms of all the samples; dashed lines and titles: the 16th, 50th and 84th
percentiles.
\item Titles: best $\chi^2$, dof = fitted SED points $-$ free parameters, N/$\tau$ and the flags of the results table:
capped (15000 steps), non-stationary, $\mu < 0.14$ caveat (decision 76)""" + (", NGC5408 NS6sw by mode (decision 80)"
if any(e.get("by_mode") for e in M) else "") + r""".
\item Samples as in the results table: the production chain after the run's burn-in, thinned by $\tau_{\max}/2$
(the stored archive, or the full chain thinned the same way). Capped runs and HolmII BH1s: the decision 79 (a1)
half-chain burn, samples from step 7500 on; N/$\tau$ is then that of the second half.
""" + (r"""\item NGC5408 NS6sw (decision 80 a): two modes that do not mix; one set of corners per mode (mode B, the best:
$\log x_{\rm launch} > 2.2$; mode A: below).
""" if any(e.get("by_mode") for e in M) else "") + r"""\item Quantities undefined in every sample (the wind quantities of a fit without a wind photosphere) are left out,
as in corners\_v1. Quantities undefined in more than 5\% of the samples (e.g.\ the wind photosphere radii where part
of the posterior has none) are also left out and named in the title, with the share; the few samples in which a
shown quantity is still undefined are left out and counted in the title. A corner with fewer than two quantities
left that vary is not drawn (""" + ND + r""").
\item $\chi^2$ uses one $\sigma = 0.08$~dex for every SED point, so it measures the rms log deviation and is not by
itself a goodness of fit.
\end{itemize}

{\small
\begin{longtable}{lllrrp{6.2cm}r}
\toprule
Fit & run & best $\chi^2$ & dof & N/$\tau$ & flags & page\\
""" + "\n".join(rows) + r"""
\bottomrule
\end{longtable}}

\tableofcontents
""" + "\n".join(secs) + r"""
\end{document}
"""
open(os.path.join(OUT, "corners_v1p07.tex"), "w").write(doc)
for _ in range(3):
    p = subprocess.run(["pdflatex", "-interaction=nonstopmode", "corners_v1p07.tex"], cwd=OUT, capture_output=True, text=True)
print("pdflatex exit", p.returncode, os.path.join(OUT, "corners_v1p07.pdf"), "figures", nfig)
print("not drawn:", notdrawn or "none")
for x in ("aux", "log", "toc", "out"):
    if p.returncode == 0 and os.path.exists(os.path.join(OUT, f"corners_v1p07.{x}")):
        os.remove(os.path.join(OUT, f"corners_v1p07.{x}"))
