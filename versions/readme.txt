Paper versions
==============

v0  main_v0.pdf  First full model draft; fit results not final.
                 Built from commit 3659fd6; frozen 2026-11-25.

v1  main_v1.pdf  As v0, with the fit results made final.
                 Built from commit 8eecf56 (code tag manuscript-v1); frozen 2026-12-02.
                 Caveat: two rows of the best-fit table, NGC247SS 0.3-10 keV BH4a
                 and NGC5408 BH2, are fits made before the C36 transfer table;
                 under the current table their refits give chi2 302 and 2.23
                 (see the v2 footnote).

v2  (main_v2.tex, not yet frozen)
                 Limited number of model presets.
                 Correction to the fitting: only the P07* Mdot profile is kept:
                 f_in tied to eps_w at the actual inner radius
                 (mdot0* = 6 mdot0 r_g/r_in); presets BH1s, BH4s, NS6s, NS7s.
                 NS models separated into with-wind and without-wind versions.
                 Stage-2 transfer table with C1 interpolation (C44).
                 omega >= 0.20 for the presets with free omega.
                 Monte Carlo checks for a moving wind (appendix).
                 Status: fit tables and figures still carry the v1 fits until
                 the v2 refit round (see the footnote of tab:bestfit_params).
                 Changes since v1 are shown in blue.

v3  (planned, not started)
                 v2 plus the moving-wind (stage-1) correction of the wind
                 photosphere in the model; absorption in the wind reported as a
                 diagnostic class per fit (not in the fit likelihood).
                 Absorption as part of the model: a later version.

The PDFs in this folder are frozen and are not rebuilt.
