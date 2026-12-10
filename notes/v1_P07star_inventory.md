# Inventory: what in version 1 depends on the old presets, and what it becomes with P07* only

Made 2026-12-10 at the author's request (relayed by the strategy session):
"for version v1 of the paper; what would change if we limit all models to BH1s, BH4s, NS6sw/n, NS7sw/n.
If needed plan refits within the scope of v1 version (so no fast-wind-correction and no absorption checks)."

This is a read-only inventory. No paper file was changed.
- Scanned: v1 sources (main.tex with sections/), with versions/main_v1.pdf as the reference.
- Old presets: BH0, BH1a, BH2, BH3a, BH4a; NS1a, NS2, NS3a, NS4ar, NS5r, NS5ar, NS6r, NS7r.
- P07* presets: BH1s, BH4s, NS6sn/NS6sw, NS7sn/NS7sw.
- Section numbers are those of v1; line numbers refer to the current sections/.

Verdicts:
- **R**: replace from existing P07* fits. Steps 1 and 2 of section C and the C44 round exist for 14 sources (Notes 55–86).
- **F**: needs a refit or a new run.
- **X**: remove.
- **K**: keep. This covers model description and illustrations that do not depend on the preset family, or that can stay as a labelled reference.

The scope is v1. There is no moving-wind correction and no absorption check. The transfer table and the C44 code are those of the P07* runs.

## 1. Tables

| Item | Where | Depends on | Becomes |
|---|---|---|---|
| tab:fitpresets (13 old presets, scenario, R_sph rule, free parameters) | 10_results.tex:30–60 | all old presets | R: replace by the four P07* presets and their n/w split (v2 sections_v2/10_results.tex already adds the P07* rows). The old rows go, or move to a "reference" note. |
| tab:bestfit_params (Table 6: best fit per source, 15 rows, 2nd-best column) | 10_results.tex:120–185 | BH0, BH2, BH3a, BH4a, NS5r, NS6r, NS7r best fits; footnotes ‡ (wind-energy test), § (funnel edge), † (NS r_m) | R for most rows from the best P07* fit per source (step 1/2 or C44 round). F where P07* runs are not converged or are withheld: M51ULS NS6sw (rerun, decision 56), NGC300 NS6sw and the three NS7sw (capped, resumed), NGC55 BH1s (resume), NGC247SS NS6s/NS7s (released with the μ < 0.14 caveat), M101ULS BH4s (the χ² 42 mode is outside ω ≥ 0.20). Footnotes ‡ and § must be redone for the new fits. The "rms → MC" column needs an MC check of each new best fit (see App. D items). |
| tab:params (parameter ranges) | 02_model_overview.tex:225–245 | f_in row (free in old presets); ω range (0.1, 0.85) | K with edits: f_in becomes derived (from ε_w and ṁ₀*), not a fit parameter. The ω range becomes (0.20, 0.85). r_out is fixed at 10⁹ r_g. r_in ≥ 1 r_g. |
| tab:scenarios / tab:rsph (wind scenarios main / P07 / SS73; R_sph rules mdot0 / Ledd / P07fit) | 02_model_overview.tex:150–215 | main (set_mdot_in), SS73 and the Ledd/mdot0 rules serve only the old presets | K the P07 rows and add P07* (ṁ₀*, R_sph edge). X or shorten the main/SS73 and mdot0/Ledd rows, or keep them as background. |
| tab:mc_calib (runs in the transfer table: BH3a/BH0/BH1a/BH4a/NS best fits) | A3_monte_carlo.tex:200–225 | old best fits as calibration points | K: it describes how the table was built, which is independent of the fit presets. Update the run count to the C44 table if the P07* fits use it. |
| tab:mc_fits, tab:mc_ratio (green-surface MC test, BH3a fits) | A3_monte_carlo.tex:60–140 | BH3a best fits of HolmIX, NGC1313B, NGC5408 | K as a test of the ray cast (model test, not results). Optionally redo at P07* fits (F, low priority). |
| tab:mc_funnel, tab:ngc7793_sets (funnel collimation, NGC7793 BH2/BH3a/BH4a sets) | A3_monte_carlo.tex:440–600 | old parameter sets as test geometries | K as a model test. Label them as test parameter sets, not fits. |
| tab:masses (published masses) | A5_masses.tex | none | K. |

## 2. Figures

| Item | Where | Depends on | Becomes |
|---|---|---|---|
| fig:chi2_overview (best BH and best NS per source) | 10_results.tex:66–75 | old best fits | R: redraw from the P07* bests per source (the best of BH1s/BH4s against the best of NS6sn/sw, NS7sn/sw). F for the unfinished rows listed under Table 6. |
| fig:chi2_all (13 presets per source) | 10_results.tex:86–92 | all old presets | R: redraw with 6 P07* columns (BH1s, BH4s, NS6sn, NS6sw, NS7sn, NS7sw). F for the unfinished runs. |
| fig:best_fits_mc (best fits against the MC) | 10_results.tex:96–110 | Table 6 fits | F: new MC runs at the new best fits. Same code and table, 10⁵–10⁶ packets each, about 15 runs. |
| fig:fits_spectra, fig:fits_M, fig:fits_i, fig:fits_rin, … (App. G, all presets per source) | A6_fits_overview.tex | all old presets | R: redraw with the P07* presets (plot script exists, ULXspectra-mc docs/scripts/plot_fits_by_source.py). F for the unfinished runs. |
| fig:best_fits_components | A6_fits_overview.tex:83 | Table 6 fits | R: redraw at the new bests. |
| fig:masses | A5_masses.tex:46 | mass of the best BH fit per source | R from the P07* BH fits (BH1s/BH4s posterior). |
| fig:holmix_mcnomc (HolmIX BH3a with and without the correction) | A3_monte_carlo.tex:692–705 | BH3a | F (a BH1s/BH4s pair with mc_transfer on/off) or X with Sect. 7.3 (see text items). |
| fig:mdot_profiles, fig:torque, fig:streamline_speed (model illustrations at f_in = 0.3) | 02_model_overview.tex:107; A0_profiles.tex | main-model profile with set f_in | K if the main profile stays described; otherwise redraw for P07* (Ṁ(r) of P07 eqs. 21/23 at r_in with ṁ₀*). |
| fig:wind_geometry, fig:streamlines_linear, fig:temperatures, fig:visibility, fig:wind_ring_spectrum, fig:visibility_transfer (illustrations at NGC5408 BH3a and NGC7793 NS5r) | 06_wind, 07_wind_temperature, 08_spectrum; parameters in A0_profiles.tex:20–22 | BH3a and NS5r fits as example models | K as illustrations, relabelled as "example parameter sets", or redraw at P07* bests of the same sources (BH4s NGC5408, NS6s NGC7793; plot scripts exist). |
| MC illustration figs (fig:mc_spectra, fig:funnel_*, fig:corrected_B, Ahlberg comparison) | A3_monte_carlo.tex; 11_discussion.tex:42 | BH3a parameter sets | K (model tests). |
| fig:slim_disc, fig:slim_disc_columns | A3_monte_carlo.tex:645–660 | none | K. |

## 3. Text that names presets or quotes their parameters or rankings

| Item | Where | Becomes |
|---|---|---|
| Presets paragraph: "Except for BH0, BH2 and NS2 …", NS ε_w = 0.5, NS3a no wind, BH3a with free ε_w | parameters.tex:12–30 | R: replace by the P07* paragraph (v2 sections_v2/parameters.tex "Fewer presets, tied by the energy" already does this). |
| Results overview: which family fits each source (BH vs NS against tab:sources), AUTHOR interpretation | 10_results.tex:17–28 | R from the P07* rankings. The family verdicts may change. P07* is preparing the matching χ² analysis. |
| Table 6 caption and text (ε_w fixed at 0.5 in BH4a and NS presets; ṁ_in/ṁ₀ column) | 10_results.tex:115–135 | R: in P07*, ε_w is free in all four presets, and f_in is derived. The ṁ_in/ṁ₀ column becomes derived f_in or ṁ₀*. |
| Sect. 7.3 "with and without the correction" (BH3a and BH4a of all 14 sources, first round; M101ULS BH4a mass/r_in shifts; HolmIX BH3a) | 10_results.tex:187–210 | F (rerun the comparison with BH1s/BH4s, about 28 pairs) or X. The section is a methods point, made with old presets in the first round. It can stay as is, labelled as a test made with the earlier presets (K with a label). |
| NGC247SS band choice: "Above 1.7 keV … no preset reproduces …; the only fits that approached it … near edge-on" | 09_fitting.tex:48–51 | K in substance. Check against P07*: NGC247SS NS6s is edge-on and windless and carries the μ < 0.14 caveat. |
| Wind energy test: "Of the 182 fits … 91 allow the test …"; "free in BH0, BH2 and BH3a and fixed at 0.5 in BH1a, BH4a …" | 11_discussion.tex:54–59 (v1 numbering 37–59) | F: recompute for the P07* fits (no MCMC; the code diagnostic exists, docs/scripts/wind_energy_check.py). In P07*, ε_w is the toll and sets f_in, so the test means something different. Rewrite the paragraph. |
| "in the set_mdot_in presets nothing ties this energy to the wind" | 11_discussion.tex:37 / 57 | X or rewrite: in P07* the energy is tied by P07 (f_in from ε_w). This paragraph is the physical reason for P07*. |
| τ_* comparison in BH3a fits of HolmIX and NGC5408 with ω = 0.7, NGC1313B | 11_discussion.tex:94 / 138–139 | K as a model estimate at example parameters, or F at P07* bests (cheap, no MCMC). |
| Ahlberg comparison "model for NGC 7793 BH3a with ω = 0.85" | 11_discussion.tex:27 / 44 | K (model test). |
| Visibility/temperature captions naming "the BH3a fit of NGC5408" | 07_wind_temperature.tex:69; 08_spectrum.tex:35 | K with relabel, or R if the illustrations are redrawn. |
| f_cor flag: "of the 87 old full best fits recomputed with the presets …" | 08_spectrum.tex:94 | F (recount over P07* bests, no MCMC) or K as a statement about the old fits. |
| App. D "Monte Carlo check of the best fits" (rms within 0.055 dex; M101ULS, M51ULS, NGC247SS poorest; first-round NGC247S/M101ULS BH4a failures; NGC247SS NS near edge-on) | A3_monte_carlo.tex:664–690 | F: redo with the new best fits (same runs as fig:best_fits_mc). The first-round sentence goes: M101ULS BH4a is outside ω ≥ 0.20. |
| Summary and conclusions | 00_summary.tex, 12_conclusions.tex | 12_conclusions is empty. 00_summary has no preset names. Check it after the results change. |
| App. masses text: "mass of the best BH fit of each source" | A5_masses.tex:6 | R (follows fig:masses). |
| A0 profiles: parameters of NGC5408 BH3a and NGC7793 NS5r | A0_profiles.tex:20–22 | K or R with the illustrations. |
| ω text: range up to 0.85 motivated; θ_c ≥ 31.8° | 06_wind.tex:49, 148 | K. Add the lower bound ω ≥ 0.20 (θ_c ≤ 78.5°). |
| MCMC: priors uniform on Table params, 200 walkers, DE moves | A1_numerics.tex:27–33 | K with edits: P07* fits start from prior walkers (no ball); state the step cap and the convergence criterion n/τ ≥ 20; note any pooled restarts (decision 35/56). |

## 4. Model sections that define the old presets

| Item | Where | Becomes |
|---|---|---|
| Main model Ṁ(r) with set f_in (set_mdot_in), Eq. eq:mdot_setin, fig:mdot_profiles | 02_model_overview.tex:96–112 | Keep as the general profile, or reduce. With P07* only, f_in is not a free parameter. The P07* profile is P07 eqs. 21/23 at r_in. |
| P07 scenario (BH0): ṁ_in and R_sph from ε_w (eqs. mdot_in_P07, rsph_P07) | 02_model_overview.tex; parameters.tex:18 | Keep; it is the base of P07*. |
| SS73 scenario (BH2, NS2) | 02_model_overview.tex | X, or keep one sentence as an alternative not fitted. |
| R_sph rules mdot0 / Ledd / P07fit; Ledd quartic (eqs. rsph_Ledd) | 03_critical_radii.tex:35–60; tab:rsph | Shorten: P07* uses R_sph matched to P07 (and the R_sph edge fix below). Ledd and mdot0 serve only the old presets. |
| Wind toll ε_w (launch toll), "toll not proportional to mass" (\new lines) | 04_disc.tex:92–160; 07_wind_temperature.tex:132–141 | K (launch toll is the P07* rule). Rewrite 07:136–137: in P07*, ε_w is the toll itself and f_in follows from it. |
| Disc temperature and luminosity budget | 04_disc.tex | K. |
| NS central emitter, r_m, η_magn, dipole/sphere | 05_central_emitter.tex | K (NS6s = dipole, NS7s = sphere). |
| ω definition and range | 06_wind.tex:38–63 | K, plus the lower bound 0.20. |

## 5. Model-description text that P07* needs (new, or taken from v2)

1. **The ṁ₀* link:** ṁ₀* = ṁ₀ · 6 r_g / r_in. P07 eqs. 21/23 are evaluated at the actual r_in. f_in is tied to ε_w. No wind for ṁ₀* ≤ 2.5. R_sph is matched for 2.5 < ṁ₀* < 5. v2 has eq:mdot0star and the P07* row of tab:presets (sections_v2/02_model_overview.tex).
2. **The R_sph edge fix:** how R_sph is set near the wind onset (the matching for 2.5 < ṁ₀* < 5 and the edge correction of the code). Source: the P07* session's preset notes (p07-star docs/p07star/presets_for_ULX_conf.txt, e9fa1a9; to be confirmed with that session).
3. **The n/w split:** NS6sn/NS6sw, NS7sn/NS7sw are one model, split by a prior cut on the derived ṁ₀* (no wind below the onset; ε_w fixed in the no-wind branch, where it has no effect). It is a split of the sampling, not a new physics choice (Note 59 item 4, decision 40).
4. **ω ≥ 0.20** (θ_c ≤ 78.5°), "so the funnel is not too thick". This is the author's model-space choice, for every ω-free preset (Notes 88, 99).
5. **Fixed values:** R_out = 10⁹ r_g, r_in ≥ 1 r_g, launch toll. Why the presets were reduced (v2 sections_v2/parameters.tex "Fewer presets, tied by the energy").
6. **Transfer table:** the C44 interpolation (smooth h(μ) between bins and θ_c nodes), if the P07* fits use it. It also needs the μ < 0.14 caveat for the dipole central emitter (v2 App. D), and the decision-57 fill-cell line.

## 6. Refits within the v1 scope (summary; the matching χ² analysis and run plan come from the P07* session)

- **No new physics** (no moving-wind correction, no absorption check). Only P07* fits with the code and table already used for the C44 round.
- **Fits still to finish:**
  - M51ULS NS6sw (rerun with pooled walker, running);
  - NGC55 BH1s (resume, running);
  - NGC300 NS6sw, and NS7sw of NGC1313B, NGC1313H and NGC300 (capped, resumed at low priority);
  - M101ULS BH4s under ω ≥ 0.20 (rerun; the old χ² 42 mode is excluded);
  - any BH4s run whose best had ω < 0.20: HolmII, HolmIX, NGC6946, NGC247SS 0.3–1.7 keV. Their samples give the best inside the bound (Note 92), but a converged chain under the bound needs a rerun or a restriction of the old chain.
- **Not refits but new runs at the final bests:**
  - MC checks for fig:best_fits_mc and App. D "Monte Carlo check of the best fits";
  - the wind-energy test;
  - the f_cor count;
  - optionally the with/without-correction pairs of Sect. 7.3.
