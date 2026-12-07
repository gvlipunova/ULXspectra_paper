# Questions from the paper session

Open questions that the paper session has found but nobody has answered yet.
New questions are added at the end of their section.
When a question is answered, it is moved to "Answered" with the date and the answer, or the place where the answer went.
The `file:line` references point to the comment in the text that carries the question.

Started 2026-11-30.

## A. For the author: physics and choices

- **A1. "17km-emitting-source"** (code repo Note 23, d3ac742): NGC247SS NS6r plus a central blackbody with R = 17 km. Should it go into the paper, and where? It is held until you decide.
- **A3. Main R_sph rule(s)** (`sections/03_critical_radii.tex:66`): the fits use three rules (mdot0, Ledd, P07fit). ULX.conf still says "TODO decide use_simple_rsp". Which rules belong to the main model?
- **A4. F_in = 0 in R_sph also for a NS** (`sections/03_critical_radii.tex:62`): the R_sph equation uses F_in = 0, but the disc torque uses F_in = β Ṁ_in h_in. Is this intended, and should the text say so?
- **A5. z/r = 0.5** (`sections/03_critical_radii.tex:92`): this is the code default. Is it fixed for the paper?
- **A6. Why 1/12** (`sections/02_model_overview.tex:52`): add one sentence of motivation (efficiency of a Newtonian disc with r_in = 6 r_g)?
- **A7. Linear f profile with f_in free** (`sections/02_model_overview.tex:110`): what is the motivation, compared with P07 eq. 23?
- **A8. Citations of P07 eq. 23 and SS73** (`sections/02_model_overview.tex:138`): are they cited as you want?
- **A9. β_t = 1** (`sections/04_disc.tex:33`): what is the physical justification (PLAN C10)?
- **A10. Old manuscript note "somehow wrong: see the figure"** (`sections/04_disc.tex:51`): is the statement now in the text unaffected?
- **A11. P07 profile clipped at 0** (`sections/04_disc.tex:56`, minor): with r_in,f < 6 the profile can be clipped at 0. Mention it or not?
- **A12. σT⁴ ∝ R⁻² inside R_trap** (`sections/04_disc.tex:88`): what is the physical argument, and is there a reference?
- **A13. Justification of the omission** (`sections/04_disc.tex:159`): is it worded as you want?
- **A14. x^(-1/2) law for dip = 0** (`sections/05_central_emitter.tex:38`): what is the physical motivation?
- **A15. "Energy constraints make ξ > 1.5–2 unlikely"** (`sections/06_wind.tex:60`): give the argument or a reference.
- **A16. Range of wind angles for the final fits** (`sections/06_wind.tex:157`): please confirm it.
- **A17. History of the streamline-angle change** (`sections/07_wind_temperature.tex:56–59`): keep it in the paper or drop it? If you keep it, which commit should be cited?
- **A18. Flagged models** (`sections/07_wind_temperature.tex:130`): is a flagged model rejected in the fits or kept?
- **A19. Lower bound on ε_w** (`sections/07_wind_temperature.tex:139`): should the bound from the energy the wind carries out be compared in the Discussion?
- **A20. One-sided observer and 4π** (`sections/08_spectrum.tex:44`): please check the wording of "isotropic-equivalent".
- **A21. No colour correction or Comptonisation** (`sections/08_spectrum.tex:75`, `sections/11_discussion.tex:204`): say so explicitly in Sect. 8? Discuss the disc rings (f_col ≈ 1.6–2) in the Discussion as well?
- **A22. Class description of the transfer table** (`sections/08_spectrum.tex:160`): the text describes the first table (117 runs). The revised table has a fourth class and four sub-classes. Should the text be updated?
- **A23. mc_transfer = 1 in all paper fits?** (`sections/08_spectrum.tex:171`).
- **A24. Origin of the hard component** (`sections/09_fitting.tex:84`): name the possible origins (accretion column, hot inner flow)?
- **A25. Interpretation in Results** (`sections/10_results.tex:26`): this text is still to be written by you.
- **A26. Distance from the starting value** (`sections/10_results.tex:80`): keep it, or replace it with the position within the prior or the posterior width relative to the prior?
- **A27. Table 6 columns** (`sections/10_results.tex:117`): medians ± 68% (as now) or the best-fit values?
- **A28. Statement of the NGC5408 funnel** (`sections/A3_monte_carlo.tex:490`): keep "not shown", add an NGC5408 curve to Fig. funnel_wind, or drop the sentence?
- **A29. Dotted (scaled) curves in the sirf matched figure** (`xspec_comparison/xspec_comparison.tex:184`): keep them, or drop them? Dropping them needs a redraw by the calculation session.
- **A31. How to refer to the XSPEC comparison document** (`sections/02_model_overview.tex`, after "The model is used to fit 15 observed spectra"): online material, arXiv, or the repository?
- **A32. Switch the paper to the scaled wind toll ε_w(1 − f_in)?** (code branch `toll-scaling`; status 2026-12-02 21:15, Note 39 to follow): 79 of 135 affected fits change; provisionally the best preset changes in 5 of 15 source sets (HolmII, NGC5408, M51ULS, NGC247S, M101ULS). Until the whole set is redone under one rule, the paper stays on tag `manuscript-v1` and the Sect. 7 text of Note 37.
- **A34. Adopt the C36 transfer table for the paper?** (code repo Notes 56 and 59, 15554ce … a51bc92): the C36 table (307 MC runs, τ bins split above 100) is installed in the code. Of the 15 Table 6 best fits, 13 are unchanged (≤ 0.001 dex); NGC5408 BH2, refitted, stays within 0.4σ; NGC247SS BH4a (0.3–10 keV), refitted, moves well beyond its errors (ω_frac 0.30 → 0.21, i 74° → 78°, β_w 0.65 → 0.07, f_in 0.27 → 0.50), because the old table was about 2× too faint at 1–4 keV at its inclination. At the stored parameters (not refits) χ² changes for 46 of 195 fits. Table 6 and the text are unchanged until you decide. Figures: code repo `docs/figures/c36_refits/spectra.png`, `params.png`.

## B. For the author: sources, names, data, authorship

- **B1. Identification of the sources** (`sections/09_fitting.tex:16`): the SED script labels some sources as spectral states ("NGC1313 BD/HUL", "NGC5408 SUL", "NGC247 SUL/SSUL"). Are NGC1313B and NGC1313H the same source, and are NGC247S and NGC247SS? Is "ULS" in M51ULS, M81ULS and M101ULS a source class? The identifications are marked "?" in the table.
- **B2. Full names of the sources** (`main.tex:53` NGC1313B; `sections/A3_monte_carlo.tex:252`, the other code names).
- **B3. Who made the SEDs, and from which observations** (`sections/09_fitting.tex:87`): instrument, ObsID. Should SPEX be cited?
- **B4. UV/optical and hard X-ray data** (outline, `sections/09_fitting.tex:91`): ask the coauthors whether such data exist, and why mbb rather than a disc component.
- **B5. Affiliations 3 and 4, and the author order** (`main.tex:68`).
- **B6. Code reviewers** (`sections/13_availability.tex:6`): their names.
- **B7. Release and data sentence** (`sections/13_availability.tex:20`): keep the placeholder until the release? Are the fitted spectra public, and may the reviewers see them now?
- **B8. Identity of M51ULS — ON HOLD until the coauthors reply (author 2026-12-02)** (code repo Note 36, a7e75ed; `sections/09_fitting.tex:39`, `sections/A5_masses.tex:26`): the SED is almost entirely one modified blackbody at kT ≈ 0.17 keV, like the eclipsing supersoft source M51-ULS-1, not the hard pulsar M51 ULX-7 named in tab:sources and tab:masses. Nothing from Note 36 goes into the paper until the coauthors answer. If it is M51-ULS-1: change both table rows (type, P_spin, P_orb, companion mass, RodriguezCastillo2020), redraw Fig. 24 with M51ULS grey, add the Note 36 text and the M51-ULS-1 references (Urquhart & Soria 2016 VERIFY, Wang et al. 2018). M81ULS ("M81 X-6?") has the same question (single cold modified blackbody, kT ≈ 0.09 keV).

## C. For the calculation session (or the author to check)

- **C1. Inclinations in App. D** (`sections/A3_monte_carlo.tex:640`): "Of the 182 best fits of the previous round, 13 have i > 63.4°" is a count from the first round. What is the count for the final round?
- **C2. Wind-geometry figure** (`sections/06_wind.tex:30`): the PDF still has the legend "r_0". It should be redrawn with "R_0" from the mc28 NGC7793 NS5r fit (Note 7).
- **C3. Schematic of the model** (`sections/02_model_overview.tex:19`): it has to be made by a script in the code repository.
- **C4. mc28b re-runs** (`sections/A1_numerics.tex:62`): did they replace the nine mc28 fits? Drop the last sentence of the paragraph if no later round is used. This may now be outdated by the final round.
- **C5. NS3a with ε_w = 0.5** (`sections/parameters.tex:17`): the clause about the old mc_0p3-10keV fits may now be outdated by the final round. Please confirm, then adjust it.
- **C6. GR-matched XSPEC comparison** (PLAN 8.5 X7): it is announced as a later note.

## D. References still marked VERIFY

- **D1. In `refs.bib`:**
  - Poutanen2007, Shakura1973, Lipunova1999 (title), Middleton2026 (incomplete), LipunovaAbolmasov2027;
  - Ahlberg2026 (journal), KaastraBarr1989 and ZeldovichShakura1969 (titles missing), Gill2021 (journal publication);
  - Earnshaw2017, DiStefano2021, LiuDiStefano2008 and Liu2015 (titles and author lists), Sathyaprakash2026;
  - entries you supplied, marked "VERIFY LATER": ForemanMackey2013, Goodman2010, terBraak2006, terBraak2008, Chandrasekhar1960 and RybickiLightman1979.
- **D2. Huang 2019 (NGC 1313 X-1)** (`sections/A5_masses.tex:50`): it is cited only through Majumder2023. Send the PDF to make it an entry of its own.
- **D3. P07 limit of the wind-temperature equation** (`sections/07_wind_temperature.tex:24`): which P07 equation it reduces to, and in which limit.
- **D4. xspec_comparison.bib:** all six entries were checked through Crossref, but the ADS bibcodes were not seen on ADS.

## Answered

- **C7. Temperature profiles behind Fig. agnslim** (`xspec_comparison/xspec_comparison.tex`, Fig. 3; asked 2026-11-30): T_eff(R) of our windless disc and of agnslim for ṁ₀ = 3, 10, 30 and 100. Also: agnslim's outer radius with log_rout = −1, and whether it explains the excess of agnslim below 0.01 keV. **Answered 2026-11-30 in Note 29 (cb260ba):** the profiles are Fig. agnslim_temps (f815ee8); agnslim's outer radius is the self-gravity radius, 1.1–5.2×10⁵ GM/c², which fully explains the excess below 0.01 keV. Both are now in Sect. agnslim of xspec_comparison.tex.
- **A30. Redo Fig. 2 (slimbh)?** (`xspec_comparison/xspec_comparison.tex`, Sect. slimbh; Note 31, item 3): slimbh's luminosity is in units of L_Edd with κ = 0.4, so its curves in Fig. 2 have about 15% too little luminosity. Redo the figure at the same physical L? The text now names this as the main cause of the 14–40% difference. **Answered 2026-11-30:** the author asked for it; redone in Note 32 (5129bae, figure 14693ef), Sect. slimbh rewritten.
- **C8. Variant of Fig. 10 (fig:best_fits_mc) with the disc and wind contributions** (asked 2026-11-30): the best fits of Table 6 with the spectrum split into its components. **Answered 2026-11-30 in Note 34 (5648cfd):** Fig. best_fits_components in App. fitsoverview, cited from the caption of Fig. best_fits_mc.
- **A2. Launching cost without a wind** (PLAN 8.5 X8): the model takes the wind-launching cost from a disc even when no wind is launched. Should this be fixed or mentioned? No paper fit is affected; the windless XSPEC comparison uses ε_w = 0. **Answered 2026-12-02 in Note 37 (a292fe4, c039e83):** kept as it is (option 1); stated in Sect. 7 (`sections/07_wind_temperature.tex`, after "free dimmer of the wind"); a toll scaled with the launched mass is left for future work.
- **A33. R_T in App. envelope** (`sections/A4_envelope.tex:30`; found 2026-12-03): L99 eq. 29 is R_T = 1.77e6 A_1 sqrt(A_2 A_3) m mdot^(3/2) cm = 4.5e11 cm (also from eqs. 26–28 directly), not 6.4e11 (that is sqrt(A_1 A_2 A_3)). Then R_* = 2.5e11 cm ≈ 0.56 R_T, tau_* ≈ 1.8, F_nu/(pi B_nu) = 0.30 instead of 3.3e11, 0.5 R_T, 2, 0.27. Conclusion unchanged. Correct the paper, and ask the calculation session to correct thermalization_in_wind.md sect. 4? **Answered 2026-12-03:** corrected in the paper (blue), App. envelope; calculation session asked to correct the doc.
